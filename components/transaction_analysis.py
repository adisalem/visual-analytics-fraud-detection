from dash import dcc, html,dash_table
import dash_bootstrap_components as dbc
import utils as getData

from dash.dependencies import Input, Output
import plotly.graph_objs as go
import pandas as pd

loyalty_data,creditcard_data = getData.get_cards_data()
loyids,ccids = getData.get_loyaty_and_creditcard_options()

cc,fjoin_cc = getData.getCCFjoinCC()
card_correspond_count_one2one = getData.card_correspond_count_one2one
card_correspond_count_others_plot = getData.card_correspond_count_others_plot

df = getData.getCCLoyalty()
df['date'] = df['date'].astype(str)

date_options = [{'label': date, 'value': date} for date in df['date'].unique()]
location_options = [{'label': location, 'value': location} for location in sorted(df['location'].unique())]


card_type_options = [
    {'label': 'Credit Card Only', 'value': 'credit only'},
    {'label': 'Loyalty Card Only', 'value': 'loyalty only'},
    {'label': 'Both Cards', 'value': 'both cards'}
]



transac_layout  = html.Div([
    dcc.Tabs([
    
        dcc.Tab(label="Tracking Transactions", children=[
            html.Div([
                html.P("Recording all transactions  happened at chosen dates and locations:"),
                html.Br(),
                html.Div([
                 
            html.Label('Select Date(s):'),
            dcc.Dropdown(
                id='date-dropdown',
                options=date_options,
                value=[df['date'].min()],
                multi=True
            ),
                html.Label('Select Location(s):'),
            dcc.Dropdown(
                id='location-dropdown',
                options=location_options,
                value=[df['location'].iloc[0]],
                multi=True
            ),
           
            dcc.Graph(id='scatter-plot')

        ])
                  
            ])
        ]),
        
         dcc.Tab(label='Matching Cards',
                children=[
                    html.Label('Mapping Credit Cards to Loyalty Cards'),
                    html.Br(),
        html.Div([
                    html.Div(className='five columns', children=[
                        html.P("One to One Matched Pairs"),
                        dash_table.DataTable(
                            id='one2one',
                            columns=[{'name': i, 'id': i} for i in card_correspond_count_one2one.columns],
                            data=card_correspond_count_one2one.to_dict('records'),
                            page_size=10,
                            style_table={'overflowX': 'auto'},
                            style_cell={'textAlign': 'left', 'padding': '8px'}
                        )
                    ],
                                        style={'width': '27%' }

                    ),
                    html.Div(className='six columns', children=[
                        html.P("Multiple Matched Pairs"
                               ,
                                 style={'align-text': 'center' }
                               ),
                        dcc.Graph(id='sanks')
                    ],
                    style={'width': '70%' }

                    )
                ],
                style={'width': '100%', 'display': 'flex','justify-content':'space-between' }


                ),
            ]),
    ])
    
])




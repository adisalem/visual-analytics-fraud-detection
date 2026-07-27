from dash import html, dcc, Output, Input,dash_table
import dash_bootstrap_components as dbc
import utils as utl

gps_analysis_layout = html.Div([
             html.H3("Map stops to locations to cross check with the transaction data "
                , style={'textAlign': 'center',
                         'display': 'flex',
                            'justify-content': 'center',
                            'align-items': 'center',
                            'align-self': 'center',
                            'margin-top': '0',
                         }),

        dbc.Row([
            dbc.Col([
                html.Label('Select Date(s):'),
                html.Br(),
                dcc.DatePickerRange(
                    id='date-picker-range',
                    start_date='2014-01-06',
                    end_date='2014-01-19',
                    min_date_allowed='2014-01-06',
                    max_date_allowed='2014-01-19',
                    display_format='YYYY-MM-DD',  
                    style={'margin-bottom': '10px', 'width': '100%','display': 'inline-block'}
                ),
                html.Br(),

                html.Label('Select Employee:'),
                html.Br(),

                dcc.Dropdown(
                    options=[{'label': name, 'value': i + 1} for i, name in enumerate(utl.getnames())],
                    id="route-id-input",
                    placeholder="Select Employee",
                    value=[1],
                ),
                
            ], width=2),
            dbc.Col([
                      html.Div([
                             html.Iframe(id='map-iframe', width='1100', height='500', n_clicks=0),

                      ],
                        style={'width': '100%' }
                      ),
                      html.Br(),
                      dash_table.DataTable(id='cctable',
                  columns=[{'name': i, 'id': i} for i in  ["timestamp", "location", "price", "last4ccnum", "loyaltynum"]],
                  page_size=10),
                    
                    ], width=10),
        ]),
])

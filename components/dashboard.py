from dash import html, dcc
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

import utils as ut


dash_layout = html.Div([
    html.Div([
     
            html.H2('Overview of Transactions'),
            html.H4('from Jan 01 2014 to Jan 19 2014')
        ], className='sub-header'
        ,style={
            'width': '100%',
            'display': 'inline-block',
            'text-align': 'center'

        }
        ),

    html.Hr(),
    html.Div([
    
     html.Div([
         
        dcc.Graph(
        id='bar-chart',
        figure= ut.location_bar()
    )
        ], className='location-bar',
        style={
            'width': '50%',
            'display': 'inline-block',
            'text-align': 'center'

        }
       
        ),
         html.Div([
        html.Div([
            dcc.Graph(
                id='time-series',
                figure= ut.timeScatter()
            )
        ], className='time-series')
    ], className='container'
    ,style={
            'width': '50%',
            'display': 'inline-block',
            'text-align': 'center'

        }
    )
    ], className='container',
    
    style={
        'display': 'flex',
        'flex-direction': 'row',
    }
    ),
    html.Div([
        html.Div([
            dcc.Graph(
                id='location-transactions',
                figure= ut.locationTransactions()
            )
        ], className='location-transactions'),
        html.Div([
            dcc.Graph(
                id='time-series-price',
                figure= ut.time_series_price()
            )
        ], className='time-series-price')
        

    ], className='container'
    )
   


])
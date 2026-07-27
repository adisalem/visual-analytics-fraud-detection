import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np


import pickle
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import geopandas as gpd



# transaction data
with open('data/prepared_data/cards_data_preprocessed.pickle', 'rb') as f:
    cards_data = pd.read_pickle(f)

cc = cards_data['cc']
cc_freq_day = cards_data['cc_freq_day']
cc_amount_day = cards_data['cc_amount_day']
cc_freq_hour = cards_data['cc_freq_hour']
cc_amount_hour = cards_data['cc_amount_hour']
loyalty_freq_day_ = cards_data['loyalty_freq_day']
loyalty_amount_day_ = cards_data['loyalty_amount_day']
location_count = cards_data['location_count']
card_correspond_count_one2one = cards_data['card_correspond_count_one2one']
card_correspond_count_others_plot = cards_data['card_correspond_count_others']
fjoin_cc = cards_data['fjoin_cc']
fjoin_cc['last4ccnum'] = fjoin_cc['last4ccnum'].astype(str)
card_correspond_count_others_plot['last4ccnum'] = card_correspond_count_others_plot['last4ccnum'].astype(str)

# loyalty data

with open ('data/prepared_data/ccloy_merged.pickle', 'rb') as f:
    cc_loyalty = pd.read_pickle(f)

loyalty_data = pd.read_csv('data/original_data/loyalty_data.csv', encoding="windows-1252")
creditcard_data = pd.read_csv('data/original_data/cc_data.csv', encoding="windows-1252")
creditcard_data['last4ccnum']  = creditcard_data['last4ccnum'].astype(str)


with open('data/prepared_data/car_assigns.pickle', 'rb') as f:
    car_assigns = pd.read_pickle(f)

with open('data/prepared_data/route_map.pickle', 'rb') as f:
    routeMapData = pd.read_pickle(f)
crs = 'EPSG:4326'

# Load Abila GeoJSON data
abila_geojson = gpd.read_file('data/geospatial/Abila.json')
abila_geojson = abila_geojson.dropna(subset=['geometry'])
abila_geojson.crs = crs

def get_route_map_data():
    return (routeMapData, abila_geojson)


# Define dropdown options for loyalty and credit card datasets
loyalty_options = [{'label': str(entry), 'value': str(entry)} for entry in loyalty_data['loyaltynum'].unique()]
creditcard_options = [{'label': str(entry), 'value': str(entry)} for entry in creditcard_data['last4ccnum'].unique()]

def get_loyaty_and_creditcard_options():
    return (loyalty_options, creditcard_options)
def get_cards_data():
    return (loyalty_data, creditcard_data)

# get cards data
def getCardsData():
    return (cc, cc_freq_day, cc_amount_day, cc_freq_hour, cc_amount_hour, loyalty_freq_day_, loyalty_amount_day_, location_count, card_correspond_count_one2one, card_correspond_count_others_plot, fjoin_cc)

def getCCFjoinCC():
    return (cc, fjoin_cc)
def getFreqData():
    return (cc_freq_day, cc_freq_hour, loyalty_freq_day_)
def getAmountData():
    return (cc_amount_day, cc_amount_hour, loyalty_amount_day_)

def getDates():
    return (cc['date'].unique())

def getnames():
    return car_assigns[car_assigns['CarID'].notnull()]['Name'].unique()

def getLocations():
    return sorted(cc['location'].unique())

def getCCLoyalty():
    return cc_loyalty
def getCcLoyGps():
    with open('data/prepared_data/ccloy_gps.pickle', 'rb') as f:
        ccloy_gps = pd.read_pickle(f)
    return ccloy_gps
card_type_color =  ["#57799E", "#4FBAA9", "#E2C179"]


# dash board  page


def location_bar():
    location_count = cards_data['location_count'].groupby(['location', 'cardtype'])['count'].sum().reset_index().sort_values(
        by = 'count', ascending = False)

    fig = go.Figure()

    for card_type, color in zip(location_count['cardtype'].unique(), card_type_color):
        filtered_df = location_count[location_count['cardtype'] == card_type]
        fig.add_trace(go.Bar(
            y=filtered_df['location'],
            x=filtered_df['count'],
            orientation='h',
            name=card_type,
            marker=dict(color=color)
        ))

    fig.update_layout(
        title='Frequency of Transactions',
        xaxis=dict(title='No. of Transactions', showgrid=False),
        yaxis=dict(title='', autorange='reversed'),
        font=dict(size=9),
        barmode='stack',
        legend=dict(title='Card Type', x=0.6, y=0.2),
        font_size=13,
        width=750,
        height=480,
        margin=dict(l=200, r=50, t=50, b=50),
    )

    return fig



def timeScatter():
    custom_hex_colors = {
        'early morning': 'green',
        'morning': 'orange',
        'noon': 'cyan',
        'afternoon': 'darkblue',
        'evening': 'purple',
        'night': 'indigo'
    }
    suspicious_transactions_summary = cc_loyalty.groupby(['time_period','date', 'day_name','week_status','location','hour','location_type', 'cardtype']).agg({
        'price': 'sum',
        'timestamp': 'count'
    }).reset_index()
    suspicious_transactions_summary.rename(columns={'timestamp': 'transaction_count'}, inplace=True)

    # Create a scatter plot
    fig = px.scatter(suspicious_transactions_summary, 
                     x='price', 
                     y='hour', 
                     color='time_period',
                     size='transaction_count',
                     hover_data=['cardtype','price','transaction_count','hour','date','day_name', 'week_status','location' 
                                    ,'location_type'
                                 ],
                     labels={'price': 'Total Price', 'transaction_count': 'Transaction Count',
                             'hour': 'Hour',
                             'time_period': 'Time Period',
                             'date': 'Date',
                             'day_name': 'Day',
                             'location': 'Location',
                             'cardtype': 'Card Type',
                                'week_status': 'Week Status',
                                'location_type': 'Location Type'
                             },
                     title='Suspicious Transactions Analysis'
                     , color_discrete_map=custom_hex_colors)

    fig.update_layout(
        font_size=13,
        width=750,
        height=480,
        margin=dict(l=0, r=220, t=50, b=50),
        yaxis=dict(
            tickmode='array',
            tickvals=list(range(0, 25)),
            ticktext=[f"{i:02d}:00" for i in range(0, 25)]  # Format tick labels as hours (00:00 to 24:00)
        )
    )
    return fig


def timeScatterDetails(selected_dates, selected_locations):
    custom_hex_colors = {
        'early morning': 'green',
        'morning': 'orange',
        'noon': 'cyan',
        'afternoon': 'darkblue',
        'evening': 'purple',
        'night': 'indigo'
    }

    cc_loyalty['last4ccnum'] = cc_loyalty['last4ccnum'].astype(str)

    filtered_df = cc_loyalty[(cc_loyalty['date'].isin(selected_dates)) & 
                     (cc_loyalty['location'].isin(selected_locations)) &
                     (cc_loyalty['cardtype'].str.contains('credit only'))|
                        (cc_loyalty['cardtype'].str.contains('both cards'))
                     ]
    fig = {}
    
    
    suspicious_transactions_summary = filtered_df.groupby(['time_period','date', 'day_name','week_status','location','hour','location_type','last4ccnum']).agg({
        'price': 'sum',
        'timestamp': 'count'
    }).reset_index()
    suspicious_transactions_summary.rename(columns={'timestamp': 'transaction_count'}, inplace=True)

        # Create a scatter plot
    fig = px.scatter(suspicious_transactions_summary, 
                        x='price', 
                        y='hour', 
                        color='last4ccnum',
                        size='transaction_count',
                        hover_data=['price','transaction_count','hour','time_period','date','day_name', 'week_status','location' 
                                        ,'location_type','last4ccnum'
                                    ],
                        labels={'price': 'Total Price', 'transaction_count': 'Transaction Count',
                                'hour': 'Hour',
                                'time_period': 'Time Period',
                                'date': 'Date',
                                'day_name': 'Day',
                                'location': 'Location',
                                'last4ccnum': 'Credit Card Number',
                                    'week_status': 'Week Status',
                                    'location_type': 'Location Type'
                                },
                        title='Suspicious Transactions Analysis'
                        , color_discrete_map=custom_hex_colors)

    fig.update_layout(
            font_size=13,
            margin=dict(l=0, r=0, t=50, b=50),

            yaxis=dict(
                tickmode='array',
                tickvals=list(range(0, 25)),
                ticktext=[f"{i:02d}:00" for i in range(0, 25)]  # Format tick labels as hours (00:00 to 24:00)
            )
        )
    
    return fig


def time_series_price():
    custom_hex_colors = {'both cards': '#57799E',  
                        'credit only': '#4FBAA9',  
                        'loyalty only': '#E2C179'}  
    transactions_over_time_by_cardtype = cc_loyalty.groupby(['date','cardtype'])['price'].sum().reset_index()
    fig = px.line(transactions_over_time_by_cardtype, x='date', y='price', color='cardtype',
                    labels={'date': 'Date', 'price': 'Sum of Prices',
                            'cardtype': 'Card Type'
                            }, height=500,
              title='Transactions Over Time by Card Type',
                color_discrete_map=custom_hex_colors
              )
    fig.update_layout(xaxis=dict(tickmode='linear'), showlegend=True)

    fig.update_layout(
        font_size=13,
        width=750,
        height=480,
        margin=dict(l=0, r=200, t=50, b=50),
    )

    return fig


def locationTransactions():
   hourly_transactions = cc_loyalty.groupby(['hour', 'time_period', 'cardtype']).size().reset_index(name='count')

   custom_hex_colors = {
        'early morning': 'green',
        'morning': 'orange',
        'noon': 'cyan',
        'afternoon': 'darkblue',
        'evening': 'purple',
        'night': 'indigo'
    }

   fig = px.bar(hourly_transactions[hourly_transactions['cardtype']=='both cards'], x='hour', y='count', color='time_period',
                hover_data=['time_period'],
                labels={'count': 'Hourly No. of Transactions', 'hour': 'Hour of Day', 'cardtype': 'Card Type',
                        'time_period': 'Time Period'},
                title='Hourly Transactions by Both Cards',
                color_discrete_map=custom_hex_colors)  
   fig.update_layout(
        legend=dict(x=0.6, y=1),

        font_size=13,
        width=700,
        height=480,
        margin=dict(l=230, r=0, t=50, b=50),
        xaxis=dict(
            tickmode='array',
            tickvals=list(range(0, 25)),
            ticktext=[f"{i:02d}:00" for i in range(0, 25)]  
        )


    )

   return fig

def assign_colors(data, column):
    unique_vals = data[column].unique()
    color_scale = px.colors.qualitative.Set1  # You can use any color scale
    colors = {val: color_scale[i % len(color_scale)] for i, val in enumerate(unique_vals)}
    return data[column].map(colors)


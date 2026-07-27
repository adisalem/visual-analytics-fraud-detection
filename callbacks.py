from dash import dcc, html, Output, Input, State
import plotly.graph_objs as go
import plotly.express as px
from  components import dashboard, transaction_analysis , gps_analysis
import pandas as pd
import plotly.express as px
from plotly.subplots import make_subplots
import datetime
import utils as ut
import folium


cc,fjoin_cc = ut.getCCFjoinCC()

loyalty_data,creditcard_data = ut.get_cards_data()

card_correspond_count_others_plot = ut.card_correspond_count_others_plot
cc_freq_day = ut.cc_freq_day
cc_amount_day = ut.cc_amount_day
cc_freq_hour = ut.cc_freq_hour
cc_amount_hour = ut.cc_amount_hour
loyalty_freq_day_ = ut.loyalty_freq_day_
loyalty_amount_day_ = ut.loyalty_amount_day_


def register_callbacks(app):
   @app.callback(Output('page-content', 'children'),
              [Input('url', 'pathname')],
            suppress_callback_exceptions=True             
 )
   
   def display_page(pathname):
        if pathname == '/':
            return dashboard.dash_layout
        elif pathname == '/dashboard':
            return dashboard.dash_layout
        elif pathname == '/transaction-analysis':
            return transaction_analysis.transac_layout
        elif pathname == '/gps-analysis':
            return gps_analysis.gps_analysis_layout
        elif pathname == '/card-owners':
            return html.Div([
                html.H3('Card Owners Content'),
                # Add your content for Page 4 here
            ])
        else:
            return html.Div([
                html.H3('404 - Page not found'),
            ])
   @app.callback(
    Output('parallel-sets-plot', 'figure'),
    Input('one2one', 'selected_rows')
)
   def update_parallel_sets_plot(selected_rows):
    if selected_rows is None or len(selected_rows) == 0:
        selected_rows = []
    else:
        selected_rows = card_correspond_count_others_plot['last4ccnum'].iloc[selected_rows]
    
    fig = make_subplots(rows=1, cols=1, subplot_titles=("Parallel Sets Plot",))
    
    if 'x' in card_correspond_count_others_plot.columns:  # Check if 'x' column exists
        fig.add_trace(
            px.parallel_categories(card_correspond_count_others_plot, dimensions=['x', 'y', 'split', 'value'],
                                   labels={'x': 'x', 'y': 'y', 'split': 'split', 'value': 'value'},
                                   category_orders={'x': sorted(card_correspond_count_others_plot['x'].unique()),
                                                    'y': sorted(card_correspond_count_others_plot['y'].unique())},
                                   color=card_correspond_count_others_plot['last4ccnum'].isin(selected_rows),
                                   color_continuous_scale='Blues').data[0],
            row=1, col=1
        )
    else:
        fig.add_trace(go.Scatter(x=[], y=[], mode='markers'))  # Placeholder if 'x' column does not exist
    
    fig.update_layout(
        height=500,
        showlegend=False,
        title_text='Parallel Sets Plot',
        title_x=0.5,
        margin=dict(l=0, r=0, t=40, b=0),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
    )
    
    return fig


   @app.callback(
        Output('time-series-plot', 'figure'),
        [Input('loyalty-dropdown', 'value'),
        Input('creditcard-dropdown', 'value')]
    )
   def update_time_series_plot(selected_loyaltynum, selected_last4ccnum):
        # Filter data for selected loyaltynum and last4ccnum
        loyalty_filtered = loyalty_data[loyalty_data['loyaltynum'] == selected_loyaltynum].copy()
        creditcard_filtered = creditcard_data[creditcard_data['last4ccnum'] == selected_last4ccnum].copy()
        loyalty_filtered['timestamp'] = pd.to_datetime(loyalty_filtered['timestamp'])
        creditcard_filtered['timestamp'] = pd.to_datetime(creditcard_filtered['timestamp'])
        loyalty_filtered.rename(columns={'timestamp': 'date'}, inplace=True)
        creditcard_filtered.rename(columns={'timestamp': 'date'}, inplace=True)
        creditcard_filtered['date'] = pd.to_datetime(creditcard_filtered['date'])

        # Group filtered data by date and count transactions
        loyalty_transaction_count = loyalty_filtered.groupby(pd.to_datetime(loyalty_filtered['date']).dt.date).size().reset_index(name='loyalty_count')
        creditcard_transaction_count = creditcard_filtered.groupby(pd.to_datetime(creditcard_filtered['date']).dt.date).size().reset_index(name='creditcard_count')

        # Merge datasets based on date
        merged_data = pd.merge(loyalty_transaction_count, creditcard_transaction_count, how='outer', left_on='date', right_on='date')
        merged_data = merged_data.fillna(0)
        merged_data['loyalty_count'] = merged_data['loyalty_count'].astype(int)
        merged_data['creditcard_count'] = merged_data['creditcard_count'].astype(int)


        merged_data = merged_data.sort_values(by='date')
        merged_data['day_of_transaction'] = pd.to_datetime(merged_data['date']).dt.day

        fig = px.line(merged_data, x='day_of_transaction', y=['loyalty_count', 'creditcard_count'],
                    labels={'day_of_transaction': 'Day', 'value': 'Transaction Count', 'variable': 'Card Type', 
                            'loyalty_count': 'Loyalty Card',
                            'creditcard_count': 'Credit Card'},
                    title='Time Series Transactions Comparison')

        fig.update_layout(
            yaxis=dict(
            dtick=1,
        ),
        width=750,

        )

        return fig

    # Define callback to update the heatmap plot
   @app.callback(
        Output('heatmap-plot', 'figure'),
        [Input('loyalty-dropdown', 'value'),
        Input('creditcard-dropdown', 'value')]
    )
   def update_heatmap_plot(selected_loyaltynum, selected_last4ccnum):
        loyalty_filtered = loyalty_data[loyalty_data['loyaltynum'] == selected_loyaltynum].copy()
        creditcard_filtered = creditcard_data[creditcard_data['last4ccnum'] == selected_last4ccnum].copy()
        loyalty_filtered['timestamp'] = pd.to_datetime(loyalty_filtered['timestamp'])
        creditcard_filtered['timestamp'] = pd.to_datetime(creditcard_filtered['timestamp'])
        loyalty_filtered.rename(columns={'timestamp': 'date'}, inplace=True)
        creditcard_filtered.rename(columns={'timestamp': 'date'}, inplace=True)
        creditcard_filtered['date'] = pd.to_datetime(creditcard_filtered['date'])

        # Group filtered data by date and count transactions
        loyalty_transaction_count = loyalty_filtered.groupby(pd.to_datetime(loyalty_filtered['date']).dt.date).size().reset_index(name='loyalty_count')
        creditcard_transaction_count = creditcard_filtered.groupby(pd.to_datetime(creditcard_filtered['date']).dt.date).size().reset_index(name='creditcard_count')

        # Merge datasets based on date
        merged_data = pd.merge(loyalty_transaction_count, creditcard_transaction_count, how='outer', left_on='date', right_on='date')
        merged_data = merged_data.fillna(0)
        merged_data['loyalty_count'] = merged_data['loyalty_count'].astype(int)
        merged_data['creditcard_count'] = merged_data['creditcard_count'].astype(int)

        merged_data = merged_data.sort_values(by='date')
        merged_data['day_of_transaction'] = pd.to_datetime(merged_data['date']).dt.day

        # Create heatmap using Plotly
        fig = go.Figure(data=go.Heatmap(
            z=merged_data[['loyalty_count', 'creditcard_count']].T.values,
            x=merged_data['day_of_transaction'],
            y=[selected_loyaltynum, selected_last4ccnum],
            colorscale='Viridis'))

        fig.update_layout(
            title='Transaction Counts Comparison - Heatmap',
            xaxis_title='Day of Transaction',
            yaxis_title='Card Type',
            width=700,
        )

        return fig
   
   @app.callback(
    Output('sanks', 'figure'),
    Input('one2one', 'data')
)
   def update_sanks(data):
    # Creating parallel sets plot using plotly.graph_objects
    colors =ut.assign_colors(card_correspond_count_others_plot, 'last4ccnum')
    fig = go.Figure(data=
        go.Parcats(
            dimensions=[
                {'label': 'LoyaltyCard', 'values': card_correspond_count_others_plot['loyaltynum']},
                {'label': 'CreditCard', 'values': card_correspond_count_others_plot['last4ccnum']}
            ],
            counts=card_correspond_count_others_plot['count'],
            line={'color': colors, 'colorscale': 'Viridis'}
        )
    )
    fig.update_layout(
        title_x=0.5,
        height=430,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=0, r=0, t=0, b=0),
    )
    return fig

   
   def render_card_graph(selected_card):
    filtered_data = fjoin_cc[fjoin_cc['last4ccnum'] == selected_card].sort_values(by=['location', 'hour'])
    if filtered_data.empty:
            return dcc.Graph(figure={})
    fig = px.bar(
        filtered_data, 
                 y='location', 
                 facet_col='hour',
                 custom_data=['hour', 'last4ccnum'],
                 title='Transaction for the Chosen Credit Card',
                 category_orders={'location': sorted(fjoin_cc['location'].unique())},
                 width=800, height=600)
    fig.update_xaxes( type='linear', showgrid=False)
   
    
    fig.update_traces(hovertemplate="Hour: %{customdata[0]}<br>Credit card: %{customdata[1]}<br>Location: %{y}")
    
    return dcc.Graph(figure=fig, style={'width': '100%'})
   
   def render_location_graph(selected_location):
        filtered_data = fjoin_cc[fjoin_cc['location'] == selected_location]
        if filtered_data.empty:
            return dcc.Graph(figure={})
        fig = px.histogram(filtered_data, x='day',  title='Transaction at the Chosen Location',
                        labels={'day': 'Day', 'location': 'Location'}, 
                        facet_row = 'last4ccnum',
                        histfunc='count', barmode='group', nbins=len(filtered_data['day'].unique()))
        fig.update_layout(
            xaxis=dict(title='X Jan 2014'),
            legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1),
            bargap=0.2,  # Gap between bars
            barmode='group',
            title=dict(x=1),
            height=600,

        )
        return dcc.Graph(figure=fig)
   
   @app.callback(
    Output('track_card', 'children'),
    [Input('track_c', 'value')]
)
   def update_card_graph(selected_card):
    return render_card_graph(selected_card)
   
   @app.callback(
        Output('scatter-plot', 'figure'),
        [Input('date-dropdown', 'value'),
        Input('location-dropdown', 'value')]
    )
   def update_figure(selected_dates, selected_locations):
        return ut.timeScatterDetails(selected_dates, selected_locations)
   
   @app.callback(
    Output('track_location', 'children'),
    [Input('track_loc', 'value')]
)
   def update_location_graph(selected_location):
     return render_location_graph(selected_location)
   


   @app.callback(
    Output('map-iframe', 'srcDoc'),
    [
        Input('date-picker-range', 'start_date'),
        Input('date-picker-range', 'end_date'),
        Input('route-id-input', 'value'),
        Input('map-iframe', 'n_clicks')
    ]  # Use n_clicks as the trigger
)
   def update_map(start_date, end_date, route_id, n_clicks):
        (filter_routes, abila_geojson) = ut.get_route_map_data()

        m = folium.Map(location=[abila_geojson.bounds.miny.mean(), abila_geojson.bounds.minx.mean()], zoom_start=12)

        folium.GeoJson(abila_geojson).add_to(m)

        for route in filter_routes:
            if route_id is not None:
                if route_id != route['id']:
                    continue
            route_id = route['id']
            coordinates = route['data']

            coordinates = coordinates[
                (coordinates['Timestamp'] >= start_date) & (coordinates['Timestamp'] <= end_date)
            ]

            # Draw route line
            folium.PolyLine(
                locations=[(coord_lat, coord_lon) for coord_lat, coord_lon in zip(coordinates['lat'], coordinates['long'])],
                # color=f'rgb({int(route_id * 30 % 255)}, {int(route_id * 50 % 255)}, {int(route_id * 70 % 255)})',
                color='green',
                weight=5,
                opacity=1,
            ).add_to(m)

            stops_data = route['stopArr']
            stops_data['id'] = stops_data['id'].astype(str)

            # Filter stops_data based on timestamp
            stops_data = stops_data[
                (stops_data['st'] >= start_date) & (stops_data['st'] <= end_date)
            ]

            # Add stops as markers
            for i, stop in stops_data.iterrows():
                # folium.Marker(
                #     location=[stop['lat'], stop['long']],
                #     popup=f"Stop {i + 1}",
                #     icon=folium.Icon(color=f'rgb({int(route_id * 30 % 255)}, {int(route_id * 50 % 255)}, {int(route_id * 70 % 255)})')
                # ).add_to(m)
               if stop['location'] is not None:
                # cnvert float to int
                stop['id'] = int(float(stop['id']))
                tooltip_content = f"<h5>{stop['location']}</h5>id: {stop['id']} <br>Start Time: {stop['st']} <br>End Time: {stop['et']} <br>Duration: {stop['gap']}"
                folium.CircleMarker(location=[stop['lat'],stop['long']], radius=4, color='red', fill=True, fill_color='red',
                                    weight=7,
                                fill_opacity=2, tooltip=folium.Tooltip(tooltip_content)).add_to(m)

        return m._repr_html_()
   
   @app.callback(
        Output('cctable', 'data'),
        [ 
        Input('route-id-input', 'value'),        
        Input('date-picker-range', 'start_date'),
        Input('date-picker-range', 'end_date')],
    )
   def update_table(route_id, start_date, end_date):
        df = ut.getCcLoyGps()

        if route_id is not None:
            filter_by_id = df.loc[df['id'] == route_id]
            filtered_df = filter_by_id.loc[
                (filter_by_id['date'] >= start_date) & (filter_by_id['date'] <= end_date),
                ["timestamp", "location", "price", "last4ccnum", "loyaltynum"]
            ]
        else:
            filtered_df = df.loc[
                (df['timestamp'] >= start_date) & (df['timestamp'] <= end_date),
                ["timestamp", "location", "price", "last4ccnum", "loyaltynum"]
            ]

        return filtered_df.to_dict('records')


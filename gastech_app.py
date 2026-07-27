from dash import Dash, html, dcc
from callbacks import register_callbacks 
import dash_bootstrap_components as dbc


external_stylesheets = [ 'assets/style.css']

app = Dash(__name__, external_stylesheets=[external_stylesheets], suppress_callback_exceptions=True)

# Define the app layout
app.layout = html.Div([
     html.Div([
            html.Div([
            html.Img(src='/assets/favicon-gastech.ico', height='54px'), 
            ], className='logo'),
            html.H1('Interactive Gastech Employees Visualization Analysis', className='header-title')
        ], className='header'),

    html.Div([
        # Side Menu
        html.Div([
            dcc.Link('Dashboard', href='/dashboard', className='side-menu-item'),
            html.Hr(style={'margin': '0', 'padding': '0', 'border': '1', 'border-top': '1px solid #e5e5e5',
                           'color': '#d2cce4'}),
            dcc.Link('Transaction Analysis', href='/transaction-analysis', className='side-menu-item'),
 html.Hr(style={'margin': '0', 'padding': '0', 'border': '1', 'border-top': '1px solid #d2cce4',
                           'color': '#E5E5E5'}),           
                             dcc.Link('Spatial Analysis', href='/gps-analysis', className='side-menu-item'),
                             html.Hr(style={'margin': '0', 'padding': '0', 'border': '1', 'border-top': '1px solid #d2cce4',
                           'color': '#E5E5E5'}),
        ], className='side-menu'),
        

        # Main Content
        html.Div([
            dcc.Location(id='url', refresh=False),
            html.Div(id='page-content')
        ], className='main-content')
    ], className='container')
])

# Register the callbacks
register_callbacks(app)

if __name__ == '__main__':
    app.run(host='localhost', port=8080, debug=True)


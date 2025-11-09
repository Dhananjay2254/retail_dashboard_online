import dash
from dash import html, dcc, dash_table
import plotly.express as px
import pandas as pd

# --- Sample Data ---
sales = pd.DataFrame({
    "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "total_sales": [12000, 15000, 13000, 17000, 16000, 19000]
})

products = pd.DataFrame({
    "product": ["Headphones", "Keyboard", "Mouse", "Monitor", "Speaker"],
    "total_sold": [250, 180, 220, 140, 100]
})

ratings = pd.DataFrame({
    "product": ["Headphones", "Keyboard", "Mouse", "Monitor", "Speaker"],
    "avg_rating": [4.6, 4.2, 4.5, 4.0, 4.3]
})

# --- Dash App ---
app = dash.Dash(__name__)
server = app.server  # Gunicorn uses this

app.layout = html.Div([
    html.H1("Retail Dashboard (Demo)", style={'textAlign': 'center'}),

    html.H2("Monthly Sales"),
    dcc.Graph(figure=px.bar(sales, x="month", y="total_sales", title="Monthly Sales")),

    html.H2("Top-Selling Products"),
    dcc.Graph(figure=px.pie(products, names="product", values="total_sold", title="Top Products")),

    html.H3("Average Product Ratings"),
    dash_table.DataTable(
        columns=[{"name": i, "id": i} for i in ratings.columns],
        data=ratings.to_dict("records"),
        style_table={'maxWidth': '600px'},
        style_cell={'textAlign': 'center'}
    )
])

if __name__ == "__main__":
    app.run(debug=False)


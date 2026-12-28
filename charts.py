import plotly.express as px
import pandas as pd




def plot_line(df: pd.DataFrame):
    data = df.groupby(["year", "month"], as_index=False).size()
    fig = px.line(data, x='month', y='size', color='year', title='Seasonal Trend Line since 2024',markers=True, labels={'year': 'Year', 'month': 'Month', 'size': 'Requests'})
    fig.update_xaxes(dtick=1)
    # fig.update_yaxes(rangemode="tozero")
    return fig

def plot_bar_1(df: pd.DataFrame):
    data = df.groupby("ACTI_NOM", as_index=False).size().sort_values('size', ascending=False).head(10)
    fig = px.bar(data, x='size', y='ACTI_NOM', title='Top 10 Requests Categories since 2024', orientation="h", labels={'ACTI_NOM': 'Request Type', 'size': 'Request Amount'})
    fig.update_yaxes(categoryorder="total ascending")
    return fig

def plot_bar_2(df: pd.DataFrame):
    data = df[df["ACTI_NOM"] == "Nid-de-poule"].groupby("ARRONDISSEMENT", as_index=False).size()
    fig = px.bar(data, x='size', y='ARRONDISSEMENT', title='Pothole Counts per Borough since 2024', orientation="h", labels={'ARRONDISSEMENT': 'Boroughs', 'size': 'Pothole Counts'})
    fig.update_yaxes(categoryorder="total ascending")
    return fig

def plot_scatmap(df: pd.DataFrame):
    data = df[(df["ACTI_NOM"] == "Nid-de-poule") & (df["DERNIER_STATUT"] != "Terminée")]
    data = data.sample(n=min(5000,len(data)), random_state=42)
    fig = px.scatter_map(
        data, 
        lat='LOC_LAT', 
        lon='LOC_LONG', 
        title='Montreal Map of Unresolved Potholes since 2024', 
        color="DERNIER_STATUT", hover_name="ACTI_NOM", 
        opacity=0.6, labels={'DERNIER_STATUT': 'Status', 'LOC_LAT': 'Latitude', 'LOC_LONG': 'Longitude'})
    # fig.update_layout(map_style="open-street-map")
    return fig
if __name__ == "__main__":
    df = pd.read_parquet("data/cleaned.parquet")
    #plot_line(df).show()
    #plot_bar_2(df).show()
    plot_scatmap(df).show(renderer="browser")

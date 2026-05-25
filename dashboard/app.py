import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os
import plotly.express as px

load_dotenv()

# DB connection
engine = create_engine(
    f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
    f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
)

st.title("🎵 Spotify Analytics Dashboard")

@st.cache_data
def load_data(query):
    return pd.read_sql(query, engine)


def get_query(file_path, query_name):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    blocks = content.split("-- QUERY:")

    for block in blocks:
        if query_name in block:
            return block.split("\n", 1)[1]

    return None

st.sidebar.title("📊 Analytics Options")

option = st.sidebar.selectbox(
    "Choose Analysis",
    [
        "Top Songs",
        "Top Artists",
        "Avg Popularity by Genre",
        "Top Energy Songs",
        "Avg Danceability by Genre",
        "Songs Per Year"
    ]
)

if option == "Top Songs":
    query = get_query("sql/spotify_analytics.sql", "top_songs")

elif option == "Top Artists":
    query = get_query("sql/spotify_analytics.sql", "songs_per_artist")

elif option == "Avg Popularity by Genre":
    query = get_query("sql/spotify_analytics.sql", "avg_popularity_by_genre")

elif option == "Top Energy Songs":
    query = get_query("sql/spotify_analytics.sql", "top_energy_songs")

elif option == "Avg Danceability by Genre":
    query = get_query("sql/spotify_analytics.sql", "avg_danceability_by_genre")

elif option == "Songs Per Year":
    query = get_query("sql/spotify_analytics.sql", "songs_per_year")

df = load_data(query)
st.dataframe(df)


if option == "Top Songs":
    fig = px.bar(
        df,
        x="song",
        y="popularity",
        color="popularity",
        title="Top Songs by Popularity"
    )
    st.plotly_chart(fig, use_container_width=True)

if option == "Top Artists":
    fig = px.bar(
        df,
        x="artist",
        y="songs_count",
        color="songs_count",
        title="Top Artists by Number of Songs"
    )
    st.plotly_chart(fig, use_container_width=True)

if option == "Avg Popularity by Genre":
    fig = px.pie(
        df,
        names="genre",
        values="avg_popularity",
        title="Popularity Distribution by Genre"
    )
    st.plotly_chart(fig, use_container_width=True)

if option == "Top Energy Songs":
    fig = px.bar(
        df,
        x="song",
        y="energy",
        color="energy",
        title="Most Energetic Songs"
    )
    st.plotly_chart(fig, use_container_width=True)

if option == "Avg Danceability by Genre":
    fig = px.bar(
        df,
        x="genre",
        y="avg_danceability",
        color="avg_danceability",
        title="Danceability by Genre"
    )
    st.plotly_chart(fig, use_container_width=True)

if option == "Songs Per Year":
    fig = px.line(
        df,
        x="year",
        y="total_songs",
        markers=True,
        title="Songs Released Over Years"
    )
    st.plotly_chart(fig, use_container_width=True)


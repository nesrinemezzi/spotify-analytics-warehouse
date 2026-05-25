from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Database credentials
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

# Database connection URL
DATABASE_URL = (
    f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# Create engine
engine = create_engine(DATABASE_URL)


def load_data(dim_artists, dim_tracks, fact_track_metrics):

    # Load dimension tables
    dim_artists.to_sql(
        "dim_artists",
        engine,
        if_exists="replace",
        index=False
    )

    dim_tracks.to_sql(
        "dim_tracks",
        engine,
        if_exists="replace",
        index=False
    )

    # Load fact table
    fact_track_metrics.to_sql(
        "fact_track_metrics",
        engine,
        if_exists="replace",
        index=False
    )

    print("Warehouse tables loaded successfully!")
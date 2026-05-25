import pandas as pd
from utils.logger import get_logger
from transform.transform_tracks import transform_data
from load.load_warehouse import load_data

logger = get_logger()
logger.info("Starting Spotify Data Warehouse Pipeline")

# Extract
logger.info("Reading dataset...")
df = pd.read_csv("data/spotify_tracks.csv")

# Transform
logger.info("Transforming data...")
dim_artists, dim_tracks, fact_track_metrics = transform_data(df)

# Load
logger.info("Loading data into PostgreSQL...")
load_data(dim_artists, dim_tracks, fact_track_metrics)

logger.info("Pipeline completed successfully!")
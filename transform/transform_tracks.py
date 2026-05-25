import pandas as pd

def transform_data(df):

    # Remove duplicates
    df = df.drop_duplicates()

    # Remove missing values
    df = df.dropna()

    # Standardize column names
    df.columns = df.columns.str.lower()

    # Create artist dimension table
    dim_artists = df[["artist"]].drop_duplicates().reset_index(drop=True)

    # Create artist_id
    dim_artists["artist_id"] = dim_artists.index + 1

    # Merge artist_id into original dataframe
    df = df.merge(dim_artists, on="artist")

    # Create tracks dimension table
    dim_tracks = df[
        ["song", "genre", "year", "artist_id"]
    ].drop_duplicates().reset_index(drop=True)

    # Create track_id
    dim_tracks["track_id"] = dim_tracks.index + 1

    # Merge track_id
    df = df.merge(
        dim_tracks,
        on=["song", "genre", "year", "artist_id"]
    )

    # Create fact table
    fact_track_metrics = df[
        [
            "track_id",
            "popularity",
            "danceability",
            "energy",
            "loudness",
            "speechiness",
            "acousticness",
            "instrumentalness",
            "liveness",
            "valence",
            "tempo"
        ]
    ]

    return dim_artists, dim_tracks, fact_track_metrics
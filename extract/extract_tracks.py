import pandas as pd

# Read CSV dataset
df = pd.read_csv("data/spotify_tracks.csv")

# Show first rows
print(df.head())

# Show dataset shape
print("\nDataset Shape:")
print(df.shape)

# Show columns
print("\nColumns:")
print(df.columns)
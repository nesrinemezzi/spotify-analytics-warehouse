# 🎵 Spotify Analytics Data Warehouse

A complete end-to-end Data Engineering project that builds a Spotify analytics platform using ETL pipelines, a PostgreSQL data warehouse, SQL analytics, and an interactive Streamlit dashboard.

---

# 🚀 Project Overview

This project simulates a real-world data engineering pipeline where raw music data is:

- Extracted from a CSV dataset
- Transformed into a star schema data warehouse
- Loaded into PostgreSQL
- Analyzed using SQL
- Visualized using a Streamlit dashboard

---

# 🧱 Architecture

CSV Dataset
↓
ETL Pipeline (Python)
↓
Data Transformation
↓
PostgreSQL Data Warehouse
↓
SQL Analytics Layer
↓
Streamlit Dashboard

---

# 🛠️ Tech Stack

- Python 🐍
- Pandas
- PostgreSQL 🐘
- SQLAlchemy
- Streamlit 📊
- Plotly
- dotenv

---

# 📂 Project Structure

spotify-analytics-warehouse/
│
├── data/ # CSV dataset
├── extract/ # Data extraction scripts
├── transform/ # Data transformation logic
├── load/ # Load data into PostgreSQL
├── sql/ # SQL analytics queries
├── dashboard/ # Streamlit app
├── utils/ # Logger utilities
├── main.py # ETL pipeline entry point
├── requirements.txt
├── .env
└── README.md

---

# 📊 Data Warehouse Design

The project uses a Star Schema:

## Dimension Tables

- dim_artists
- dim_tracks

## Fact Table

- fact_track_metrics

---

# ⚙️ ETL Pipeline

## 1. Extract

- Load CSV dataset using Pandas

## 2. Transform

- Remove duplicates
- Handle missing values
- Build dimension tables
- Generate surrogate keys
- Create fact table

## 3. Load

- Load structured data into PostgreSQL

---

# 📈 Analytics Features

SQL-based analytics include:

- Top 10 most popular songs
- Top artists by number of songs
- Average popularity by genre
- Most energetic songs
- Danceability trends
- Songs released per year

---

# 📊 Dashboard Features (Streamlit)

- Interactive sidebar navigation
- Dynamic SQL query execution
- Bar charts, pie charts, line charts
- Energy vs danceability analysis
- Top songs and artist insights

---

# ▶️ How to Run the Project

## 1. Clone repository

```bash
git clone https://github.com/your-username/spotify-analytics.git
```

---

# Author

Nesrine Mezzi, a beginner data engineer. trying to impove my skills by this project.

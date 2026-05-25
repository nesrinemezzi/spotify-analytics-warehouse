-- QUERY: top_songs
SELECT
    t.song,
    a.artist,
    f.popularity
FROM fact_track_metrics f
JOIN dim_tracks t
    ON f.track_id = t.track_id
JOIN dim_artists a
    ON t.artist_id = a.artist_id
ORDER BY f.popularity DESC
LIMIT 10;


-- QUERY: avg_popularity_by_genre
SELECT
    genre,
    ROUND(AVG(popularity), 2) AS avg_popularity
FROM dim_tracks t
JOIN fact_track_metrics f
    ON t.track_id = f.track_id
GROUP BY genre
ORDER BY avg_popularity DESC;


-- QUERY: top_energy_songs
SELECT t.song, f.energy
FROM dim_tracks t
JOIN fact_track_metrics f
ON t.track_id = f.track_id
ORDER BY f.energy DESC
LIMIT 10;


-- QUERY: avg_danceability_by_genre
SELECT
    t.genre,
    ROUND(CAST(AVG(f.danceability) AS numeric), 2) AS avg_danceability
FROM fact_track_metrics f
JOIN dim_tracks t
    ON f.track_id = t.track_id
GROUP BY t.genre
ORDER BY avg_danceability DESC;


-- QUERY: songs_per_year
SELECT
    year,
    COUNT(*) AS total_songs
FROM dim_tracks
GROUP BY year
ORDER BY year;


-- QUERY: songs_per_artist
SELECT
    a.artist,
    COUNT(t.song) AS songs_count
FROM dim_artists a
JOIN dim_tracks t
    ON a.artist_id = t.artist_id
GROUP BY a.artist
ORDER BY songs_count DESC;
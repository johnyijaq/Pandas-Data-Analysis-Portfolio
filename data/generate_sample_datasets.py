"""Generate the two synthetic practice datasets used in the notebooks.

Run from the repository root:  python data/generate_sample_datasets.py

Iris.csv is the classic public dataset and is NOT generated here.
"""
import numpy as np                      # numerical library used to draw random numbers
import pandas as pd                     # pandas is used to build and save the tables

rng = np.random.default_rng(42)         # fixed seed so every run creates identical data

# ----------------------------------------------------------------------------
# 1) movies_data.csv  -> used for filtering, value_counts, groupby and pivots
# ----------------------------------------------------------------------------
n_movies = 300                                                    # number of movies to create
genres = ["Drama", "Comedy", "Action", "Crime", "Adventure",
          "Biography", "Horror", "Animation", "Mystery"]          # possible genres
genre_probs = [0.28, 0.18, 0.14, 0.12, 0.08, 0.07, 0.05, 0.05, 0.03]  # how common each genre is
ratings = ["R", "PG-13", "PG", "G", "UNRATED", "NC-17"]           # possible content ratings
rating_probs = [0.40, 0.25, 0.15, 0.05, 0.12, 0.03]               # how common each rating is
mean_duration = {"Drama": 130, "Comedy": 105, "Action": 128, "Crime": 125, "Adventure": 135,
                 "Biography": 135, "Horror": 100, "Animation": 95, "Mystery": 115}  # typical length

movie_genre = rng.choice(genres, n_movies, p=genre_probs)         # draw a genre for each movie
movies = pd.DataFrame({
    "star_rating": np.clip(rng.normal(7.9, 0.35, n_movies), 7.4, 9.3).round(1),   # IMDb-style rating
    "title": [f"Sample Movie {i:03d}" for i in range(1, n_movies + 1)],           # fake titles
    "content_rating": rng.choice(ratings, n_movies, p=rating_probs),              # age rating
    "genre": movie_genre,                                                         # genre
    "duration": [int(np.clip(rng.normal(mean_duration[g], 18), 70, 230))          # length in minutes
                 for g in movie_genre],
})
movies.loc[[10, 77, 150], "star_rating"] = [9.3, 9.2, 9.1]        # guarantee a few ratings above 9
movies.loc[[10, 150], "duration"] = [175, 202]                    # and a couple of very long movies
movies.loc[[40, 120, 200], "content_rating"] = np.nan             # a few missing values to clean later
movies.to_csv("data/movies_data.csv", index=False)                # save without the row index

# ----------------------------------------------------------------------------
# 2) Generated_Dataset.csv -> used for the missing-value notebook
# ----------------------------------------------------------------------------
n_people = 1000                                                   # number of people
cities = ["Bengaluru", "Pune", "Hyderabad", "Chennai", "Mumbai", "Delhi", "Kolkata"]  # city list
people = pd.DataFrame({
    "Name": [f"Person {i:04d}" for i in range(1, n_people + 1)],          # fake names
    "City": rng.choice(cities, n_people),                                 # random city
    "Age in Yrs": rng.integers(22, 60, n_people).astype(float),           # age (float so NaN fits)
    "Weight in Kgs": rng.normal(68, 11, n_people).round(1),               # weight
    "Age in Company": rng.integers(0, 15, n_people).astype(float),        # tenure in years
    "Salary": rng.integers(300000, 2500000, n_people).astype(float),      # yearly salary
})
for col, frac in {"City": 0.04, "Age in Yrs": 0.05, "Weight in Kgs": 0.08,
                  "Age in Company": 0.05, "Salary": 0.03}.items():        # share of values to blank out
    people.loc[rng.random(n_people) < frac, col] = np.nan                 # randomly set values to missing
people.loc[[5, 25, 600], ["City", "Age in Yrs", "Weight in Kgs", "Age in Company", "Salary"]] = np.nan  # 3 almost-empty rows
people.to_csv("data/Generated_Dataset.csv", index=False)          # save to csv

print(movies.shape, people.shape)                                 # quick confirmation

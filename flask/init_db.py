import sqlite3
import pandas as pd
from pathlib import Path

filepath = Path.cwd().parent / "data" / "vgsales.csv"
df = pd.read_csv(filepath)

print('Loaded df')

df_clean = df.dropna(subset=["Year", "Publisher"]).copy()
df_clean["Year"] = df_clean["Year"].astype(int)


print('cleaned df')

connection = sqlite3.connect("game_metrics.db")

print('connected db')

df_clean.to_sql(
    "games",
    connection,
    if_exists="replace",
    index=False
)

print("Database created successfully!")

tables = connection.execute(
    "SELECT name FROM sqlite_master WHERE type='table'"
).fetchall()

print("Tables:", tables)
This folder will contain an experiment to display the SQL database in an interactive flask website
I am putting my virtual environment inside this folder, but not adding it to github
To create your own venv with the proper tools, run:

`python3 -m venv .venv` (skip when reopening project)

`source .venv/bin/activate`

`pip install Flask` (skip when reopening project)

File locations
* csv file in /data
* db file in /flask, created by running init_db.py

Rows:
Rank, Name, Platform, Year, Genre, Publisher, NA_Sales,
EU_Sales, JP_Sales, Other_Sales, Global_Sales
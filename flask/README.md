This folder will contain an experiment to display the SQL database in an interactive flask website.
Create a Virtual Environment for the project. To create your own venv in root with the proper tools, run:

`python3 -m venv .venv` (skip when reopening project)

`source .venv/bin/activate`

`pip install Flask` (skip when reopening project)

File dependency locations
* csv file in `./data`
* db file in `./flask`, created by running `init_db.py`

To launch the project,
* run `init_db.py` to initialize the database from the csv
* `cd` to project root
* `flask --app flask/app.py run`



Database Rows:
Rank, Name, Platform, Year, Genre, Publisher, NA_Sales,
EU_Sales, JP_Sales, Other_Sales, Global_Sales
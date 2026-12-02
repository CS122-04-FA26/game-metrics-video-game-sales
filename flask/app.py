import sqlite3
from pathlib import Path
from flask import (
    Flask,
    redirect,
    render_template,
    session,
    request,
    url_for
)

app = Flask(__name__)
app.secret_key = "your-secret-key"

#------------------------- dark mode -------------------------
@app.route("/toggle-theme", methods=["POST"])
def toggle_theme():
    if session.get("theme") == "dark":
        session["theme"] = "light"
    else:
        session["theme"] = "dark"

    return redirect(request.args.get("current_page"))
    #hardcoded to index: return redirect(request.referrer or url_for("index"))

#------------------------- database -------------------------
#may have to change db path depending on setup
db_path = Path.cwd() / "flask" / "game_metrics.db"
print(db_path)

def get_db_connection():
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

def query_db(query, one=False):
    print("received query: ", query)
    cur = get_db_connection().execute(query)
    rv = cur.fetchall()
    cur.close()
    return (rv[0] if rv else None) if one else rv

#------------------------- querying ------------------------
column_names = ["Rank", "Name", "Platform", "Year", "Genre", "Publisher", "NA_Sales",
                "EU_Sales", "JP_Sales", "Other_Sales", "Global_Sales"]

def get_filter():
    if not hasattr(get_filter, "filter"):
        get_filter.filter = "None"
    filter_dict = request.form.to_dict()
    print(filter_dict)
    if filter_dict:
        if 'clearFilter' in filter_dict:
            get_filter.filter="None"
        else:
            get_filter.filter = [filter_dict['columnName'], filter_dict['filterText']]
    return get_filter.filter

def write_query(filter="None", sort="Rank", order="asc"):
    if filter == "None":
        return f'''
            SELECT * FROM games 
            ORDER BY {sort} {order.upper()} 
            LIMIT 10'''
    else:
        return f'''
            SELECT * FROM games 
            WHERE {filter[0]} LIKE '{filter[1]}'
            ORDER BY {sort} {order.upper()} 
            LIMIT 10'''

#--------------------------- app ---------------------------
@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/", methods=['GET', 'POST']) #GET required by default
def index():
    sort = request.args.get("sort", "Name")
    order = request.args.get("order", "asc")
    filter = get_filter()
    query = query_db(write_query(filter=filter, sort=sort, order=order))
    return render_template(
        "index.html",
        rows=query,
        columns=column_names,
        sort=sort,
        order=order,
    )

if __name__ == "__main__":
    app.run(port=8000, debug=True)
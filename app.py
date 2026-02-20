from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import os
from datetime import date

app = Flask(__name__)
app.secret_key = "reisas-log-secret-key"
DATABASE = "trips.db"


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS trips (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            route TEXT NOT NULL,
            kilometers REAL NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


def normalize_route(route: str) -> str:
    """Standardize route: Title Case cities separated by ' - '."""
    import re
    # Replace underscores and arrow variants with a dash
    route = re.sub(r"[_→]", "-", route)
    # Split on dashes (with optional surrounding spaces)
    cities = re.split(r"\s*-\s*", route)
    # Strip, collapse internal spaces, and title-case each city
    cities = [" ".join(part.split()).title() for part in cities if part.strip()]
    return " - ".join(cities)


@app.route("/")
def index():
    conn = get_db()
    trips = conn.execute(
        "SELECT * FROM trips ORDER BY date DESC"
    ).fetchall()

    # Aggregate km per day for chart (chronological order)
    daily = {}
    for trip in trips:
        daily[trip["date"]] = daily.get(trip["date"], 0) + trip["kilometers"]
    chart_labels = sorted(daily.keys())
    chart_data = [daily[d] for d in chart_labels]

    conn.close()
    return render_template(
        "index.html",
        trips=trips,
        chart_labels=chart_labels,
        chart_data=chart_data,
    )


@app.route("/add", methods=["POST"])
def add_trip():
    trip_date_str = request.form["date"]
    route = request.form["route"]
    kilometers = request.form["kilometers"]

    if trip_date_str and route and kilometers:
        trip_date = date.fromisoformat(trip_date_str)
        if trip_date > date.today():
            flash(f"Date {trip_date_str} is in the future. Only today or past dates are allowed.", "error")
            return redirect(url_for("index"))

        route = normalize_route(route)
        conn = get_db()
        conn.execute(
            "INSERT INTO trips (date, route, kilometers) VALUES (?, ?, ?)",
            (trip_date_str, route, float(kilometers)),
        )
        conn.commit()
        conn.close()

    return redirect(url_for("index"))


@app.route("/delete/<int:trip_id>", methods=["POST"])
def delete_trip(trip_id):
    conn = get_db()
    conn.execute("DELETE FROM trips WHERE id = ?", (trip_id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))


if __name__ == "__main__":
    init_db()
    app.run(debug=True)

venvfrom flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)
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


@app.route("/")
def index():
    conn = get_db()
    trips = conn.execute(
        "SELECT * FROM trips ORDER BY date DESC"
    ).fetchall()
    conn.close()
    return render_template("index.html", trips=trips)


@app.route("/add", methods=["POST"])
def add_trip():
    date = request.form["date"]
    route = request.form["route"]
    kilometers = request.form["kilometers"]

    if date and route and kilometers:
        conn = get_db()
        conn.execute(
            "INSERT INTO trips (date, route, kilometers) VALUES (?, ?, ?)",
            (date, route, float(kilometers)),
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

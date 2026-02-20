# 🚛 Reisas Log – Truck Trip Logger

A simple Flask web app to log truck trips with date, route, and kilometers. Data is stored in a local SQLite database.

## Project Structure

```
Reisas-log/
├── app.py              # Flask application
├── requirements.txt    # Python dependencies
├── trips.db            # SQLite database (auto-created on first run)
└── templates/
    └── index.html      # Main page template
```

## How to Run Locally

### 1. Make sure Python is installed
Requires **Python 3.8+**. Check with:
```
python --version
```

### 2. (Optional) Create a virtual environment
```powershell
python -m venv venv
.\venv\Scripts\activate
```

### 3. Install dependencies
```powershell
pip install -r requirements.txt
```

### 4. Start the app
```powershell
python app.py
```

### 5. Open in your browser
Visit: **http://127.0.0.1:5000**

The SQLite database (`trips.db`) is created automatically on first run — no setup needed.

## Features
- Add a trip: date, route (free text), and kilometers
- View all trips in a table sorted by date (newest first)
- Running total of kilometers shown at the bottom
- Delete individual trips

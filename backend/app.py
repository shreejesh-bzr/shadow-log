from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
from datetime import datetime

app = Flask(__name__)
CORS(app)

def db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/logs", methods=["POST"])
def add_log():
    data = request.get_json()
    text = data["text"]
    tag = data["tag"]
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conn = db()
    conn.execute(
        "INSERT INTO logs (text, tag, time) VALUES (?, ?, ?)",
        (text, tag, time)
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "Log added"}), 201

@app.route("/logs", methods=["GET"])
def get_logs():
    conn = db()
    logs = conn.execute(
        "SELECT * FROM logs ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return jsonify([dict(log) for log in logs])

if __name__ == "__main__":
    conn = db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT,
            tag TEXT,
            time TEXT
        )
    """)
    conn.commit()
    conn.close()
    app.run(debug=True)

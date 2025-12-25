# ShadowLog 🌌

ShadowLog is a minimalist, cyberpunk-styled activity logger that visualizes your actions as a living timeline.

Instead of dashboards, charts, or productivity guilt, ShadowLog gives you a clean chronological feed of what you did, when you did it, and how you tagged it. It feels closer to a system log than a to-do list.

Built to be simple, fast, and atmospheric.

---

## ✨ Features

- Log activities with timestamps
- Tag entries (e.g. `#study`, `#code`, `#gym`)
- Live timeline updates without page refresh
- Persistent storage using SQLite
- Dark, terminal-inspired UI
- Clean REST API backend

---

## 🧩 Tech Stack

### Frontend
- HTML
- CSS
- Vanilla JavaScript (Fetch API)

### Backend
- Python
- Flask
- Flask
- SQLite

## 📁 Project Structure

shadowlog/
│
├── backend/
│ ├── app.py
│ ├── requirements.txt
│ └── database.db
│
├── frontend/
│ ├── index.html
│ ├── style.css
│ └── script.js
│
├── README.md
└── .gitignore

---

## 🚀 Getting Started

### 1. Clone the repository

git clone https://github.com/your-username/shadowlog.git
cd shadowlog

### 2. Run the backend

cd backend
python -m venv venv

#### Activate the virtual environment:

##### Windows

venv\Scripts\activate


##### Linux / macOS

source venv/bin/activate

#### Install dependencies:

pip install -r requirements.txt


#### Run Flask:

python app.py
The backend will start at:
http://localhost:5000

### 3. Open the frontend

Navigate to:
frontend/index.html
Open it in your browser or use a local server (Live Server recommended).

### 🧪 Example Use

Log entries like:

“Studied Flask routing” #backend
“Debugged JS fetch issue” #frontend
“Late-night refactor” #build

#### More extension ideas would be appreciated.
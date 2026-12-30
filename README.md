# Student Management System

A beginner-friendly student record management web application built with Python, Flask, SQLite, HTML and CSS.

## Features
- Add student records
- View all student records
- Search by student name, email or course
- Edit student details
- Delete student records
- SQLite database is created automatically on first run
- Responsive dashboard layout

## Requirements
- Python 3.9 or newer
- pip

## Run locally (macOS)

```bash
git clone YOUR_REPOSITORY_URL
cd Student-Management-System
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## Notes
- The SQLite database file (`database.db`) is generated automatically and is intentionally excluded from Git.
- This is an educational minor project. Before deploying publicly, replace the development secret key, turn off debug mode, and add stronger validation and authentication.

## Author
Add your name here.

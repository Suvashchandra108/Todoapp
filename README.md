# To-Do Flask App

A minimal Flask web app to create, edit, toggle, and delete tasks. Uses SQLite via Flask-SQLAlchemy.

## Features
- Add / edit / delete tasks
- Mark tasks done / undone
- Simple templates (Jinja2) and CSS
- `/greet` and `/greet/<name>` demo endpoint

## Requirements
- Python 3.8+  
- See `requirements.txt`

## Quick Start (Windows CMD)
```bat
cd backend\Flask
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
python app.py

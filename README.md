# All_Tatt Flask App

All_Tatt is a simple Flask web app for browsing tattooists and their designs, adding designs to a cart, and submitting a checkout request.

## Features

- Browse tattooists and their design portfolios
- Search designs by description
- View design details and availability
- Add designs to a cart
- Checkout form with basic validation

## Tech Stack

- Flask
- Flask-SQLAlchemy
- Flask-Bootstrap
- Flask-WTF / WTForms
- SQLite

## Project Structure

- run.py - entry point
- alltatt/ - Flask app package
  - **init**.py - app factory and configuration
  - models.py - SQLAlchemy models
  - views.py - routes and view logic
  - forms.py - WTForms for checkout
  - templates/ - Jinja templates
  - static/ - CSS and images

## Setup

1. Create and activate a virtual environment (recommended).
2. Install dependencies:

```bash
pip install flask flask-sqlalchemy flask-bootstrap flask-wtf email-validator
```

## Initialize the Database

This app uses SQLite. Create the database and tables once before running the app:

```bash
python -c "from alltatt import create_app, db; app=create_app(); app.app_context().push(); db.create_all(); print('DB initialized')"
```

## Run the App

```bash
python run.py
```

Then open http://127.0.0.1:5000 in your browser.

## Notes

- The app uses a session-based cart stored as an order in the database.
- Sample data is not included. You will need to add tattooists and designs manually (for example via a Flask shell or admin tooling if you add one).

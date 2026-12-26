# Gym Tracker Backend

This app stores and tracks added exercises for users.

## Setup

- Install Python 3.11+
- Create and activate a virtual environment
- Install dependencies with `pip install -r requirements.txt`
- Run the app with `flask run`

## Environment variables

This project uses a `.env` file for configuration.

1. Copy `.env.example` to `.env`
2. Fill in the values for:

- `DATABASE_URI` - connection string for the development database
- `SECRET_KEY` - secret key used by Flask for security features

## Migrations

This project does not use a migration workflow yet.

The development database is created fresh for now. A migration process will be added and documented in a future version.

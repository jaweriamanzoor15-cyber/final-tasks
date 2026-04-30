# Smart Idea Generator - Run Configuration

## Development
python app.py

## Production (with Gunicorn)
gunicorn -w 4 -b 0.0.0.0:5000 app:app

## With environment variables
set FLASK_ENV=development
set FLASK_DEBUG=1
python app.py

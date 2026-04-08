
# Flask API Project

## Project Structure

```
flask-api/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models/
│   │   └── __init__.py
│   ├── routes/
│   │   ├── __init__.py
│   │   └── api.py
│   └── utils/
│       └── __init__.py
├── tests/
│   ├── __init__.py
│   └── test_api.py
├── venv/
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

1. Create virtual environment:
```bash
python -m venv venv
source venv/Scripts/activate  # Windows
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

```bash
python app/main.py
```

## API Documentation

Document your endpoints here.

## Testing

```bash
pytest tests/
```

## Dependencies

- Flask
- python-dotenv

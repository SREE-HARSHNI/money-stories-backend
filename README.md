# Money Stories Backend (FastAPI)

This is a simple backend application built using FastAPI.

## Features
- Health check API
- Stories API to return money stories

## Tech Stack
- Python
- FastAPI
- Uvicorn

## How to Run

1. Install dependencies:
pip install -r requirements.txt

2. Run the server:
python -m uvicorn main:app --reload

3. Open browser:
http://127.0.0.1:8000/docs
Note: The API runs locally. Start the server before opening the docs URL.


## APIs

GET /
Returns a welcome message

GET /stories
Returns sample money stories


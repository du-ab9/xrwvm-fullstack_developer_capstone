import os
from urllib.parse import quote

import requests
from dotenv import load_dotenv

load_dotenv()

backend_url = os.getenv(
    'backend_url', default="http://localhost:3030").rstrip('/')
sentiment_analyzer_url = os.getenv(
    'sentiment_analyzer_url', default="http://localhost:5050/").rstrip('/')


def get_request(endpoint, **kwargs):
    """Send a GET request to the Express backend."""
    try:
        response = requests.get(backend_url + endpoint, params=kwargs, timeout=20)
        return response.json()
    except (requests.RequestException, ValueError) as err:
        print(f"Backend request failed: {err}")
        return None


def analyze_review_sentiments(text):
    """Ask the Flask microservice for the sentiment of a review."""
    url = f"{sentiment_analyzer_url}/analyze/{quote(text, safe='')}"
    try:
        return requests.get(url, timeout=20).json()
    except (requests.RequestException, ValueError) as err:
        print(f"Sentiment request failed: {err}")
        return {"sentiment": "neutral"}


def post_review(data_dict):
    """Send a new review to the Express backend."""
    response = requests.post(
        backend_url + "/insert_review", json=data_dict, timeout=20)
    response.raise_for_status()
    return response.json()

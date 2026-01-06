from http.server import BaseHTTPRequestHandler
import json
import os
import requests
from urllib.parse import urlparse, parse_qs

# --- FRED Series IDs ---
# You can change these to other FRED series codes if you wish.
FRED_SERIES = {
    "GDP": "GDP",
    "CPI": "CPIAUCSL",
    "InterestRate": "FEDFUNDS",
    "Unemployment": "UNRATE"
}

def fetch_fred_data(api_key):
    """Fetches the most recent observation for each series from FRED."""
    data = {}
    base_url = "https://api.stlouisfed.org/fred/series/observations"
    
    for name, series_id in FRED_SERIES.items():
        params = {
            "series_id": series_id,
            "api_key": api_key,
            "file_type": "json",
            "sort_order": "desc",
            "limit": 1
        }
        try:
            response = requests.get(base_url, params=params)
            response.raise_for_status()
            observation = response.json()["observations"]
            if observation:
                data[name] = {
                    "value": observation[0]["value"],
                    "date": observation[0]["date"]
                }
        except requests.exceptions.RequestException as e:
            print(f"Error fetching FRED data for {name}: {e}")
            data[name] = {"value": "Error", "date": ""}
    return data

def fetch_news_data(api_key):
    """Fetches the top news headlines related to mutual funds."""
    try:
        url = (
            "https://newsapi.org/v2/everything?"
            "q=mutual+fund&"
            "language=en&"
            "sortBy=publishedAt&"
            "pageSize=10&"
            f"apiKey={api_key}"
        )
        response = requests.get(url)
        response.raise_for_status()
        return response.json().get("articles", [])
    except requests.exceptions.RequestException as e:
        print(f"Error fetching NewsAPI data: {e}")
        return [{"title": "Could not fetch news", "url": "#", "source": {"name": "Error"}}]

class handler(BaseHTTPRequestHandler):

    def do_GET(self):
        # --- Get API keys from environment variables ---
        news_api_key = os.environ.get('NEWS_API_KEY')
        fred_api_key = os.environ.get('FRED_API_KEY')

        if not news_api_key or not fred_api_key:
            self.send_response(500)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"error": "API keys are not configured on the server."}).encode())
            return
            
        # --- Fetch data from both sources ---
        fred_data = fetch_fred_data(fred_api_key)
        news_articles = fetch_news_data(news_api_key)
        
        # --- Combine data into a single payload ---
        combined_data = {
            "news": news_articles,
            "fred": fred_data
        }

        # --- Send response ---
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*') # Allow requests from any origin
        self.end_headers()
        self.wfile.write(json.dumps(combined_data).encode())
        return

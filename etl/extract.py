import requests
import time
import logging
from .config import CONFIG

def extract():
    for attempt in range(CONFIG["max_retries"]):
        try:
            logging.info("Fetching data from API...")
            response = requests.get(CONFIG["api_url"], timeout=10)
            response.raise_for_status()
            return response.json().get("items", [])
        except Exception as e:
            logging.warning(f"Attempt {attempt + 1} failed: {e}")
            time.sleep(CONFIG["retry_delay"])

    raise Exception("Failed to fetch data after retries")
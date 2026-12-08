
import os
import requests


API_URL = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"


def fetch_data():
    """Fetch country data from the REST Countries API."""
    api_key = os.getenv("RESTCOUNTRIES_API_KEY")

    if not api_key:
        print("Error: API key not found.")
        return None

    headers = {
        "Authorization": f"Bearer {api_key}"
    }

    try:
        response = requests.get(API_URL, headers=headers, timeout=10)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as error:
        print(f"Error fetching country data: {error}")
        return None


if __name__ == "__main__":
    data = fetch_data()

    if data:
        print("Successfully connected to the API!")

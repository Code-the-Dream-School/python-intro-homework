
import os
import requests


BASE_URL = "https://api.restcountries.com/countries/v5"


def fetch_countries():
    """Connect to the API and retrieve raw country records."""

    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")

    if not api_key:
        print("Error: RESTCOUNTRIES_API_KEY is not set.")
        return []

    headers = {"Authorization": f"Bearer {api_key}"}
    countries = []
    offset = 0
    limit = 100

    try:
        while True:
            params = {"limit": limit, "offset": offset}

            response = requests.get(
                BASE_URL,
                headers=headers,
                params=params,
                timeout=30
            )

            response.raise_for_status()
            result = response.json()

            country_data = result.get("data", {})
            country_list = country_data.get("objects", [])
            meta = country_data.get("meta", {})

            if not country_list:
                break

            countries.extend(country_list)
            offset += len(country_list)

            if not meta.get("more", False):
                break

        return countries

    except requests.exceptions.RequestException as error:
        print(f"API request error: {error}")
    except ValueError:
        print("Error: Could not read the API response.")

    return []


if __name__ == "__main__":
    print("Connecting to REST Countries API...")

    countries = fetch_countries()

    if countries:
        print(f"Successfully retrieved {len(countries)} country records.")
    else:
        print("Could not retrieve country data.")

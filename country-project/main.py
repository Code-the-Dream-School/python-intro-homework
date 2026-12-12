
import os
import requests


BASE_URL = "https://api.restcountries.com/countries/v5"


def fetch_countries():
    """Connect to the API and retrieve country records."""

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

            countries.extend(parse_countries(country_list))
            offset += len(country_list)

            if not meta.get("more", False):
                break

        return countries

    except requests.exceptions.RequestException as error:
        print(f"API request error: {error}")
    except ValueError:
        print("Error: Could not read the API response.")

    return []


def parse_countries(country_list):
    """Extract relevant information into dictionaries."""

    countries = []

    for country in country_list:
        names = country.get("names") or {}
        common_name = names.get("common", "Unknown")

        capitals = country.get("capitals") or []

        capital = "N/A"
        if capitals and isinstance(capitals[0], dict):
            capital = capitals[0].get("name", "N/A")

        area_data = country.get("area") or {}

        if not isinstance(area_data, dict):
            area_data = {}

        countries.append({
            "name": common_name,
            "capital": capital,
            "region": country.get("region") or "Unknown",
            "population": country.get("population") or 0,
            "area": area_data.get("kilometers") or 0
        })

    return countries


if __name__ == "__main__":
    print("Connecting to REST Countries API...")

    countries = fetch_countries()

    if countries:
        print(f"Successfully loaded {len(countries)} country records.")
        print("\nFirst country record:")
        print(countries[0])
    else:
        print("Could not load country data.")

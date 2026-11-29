"""
Part 2: Mini-Project — Country Explorer CLI

Use the REST Countries API to build an interactive command-line tool. This is the same API recommended for the final project, so treat this as a practice run.
Fetch URL:

https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population

Sample Response:

{
    "data": {
        "objects": [
            {
                "names": {
                    "official": "Republic of Albania"
                },
                "capitals": [
                    {
                        "attributes": {
                            "administrative": false,
                            "constitutional": false,
                            "executive": false,
                            "judicial": false,
                            "legislative": false,
                            "primary": true
                        },
                        "coordinates": {
                            "lat": 41.32,
                            "lng": 19.82
                        },
                        "name": "Tirana"
                    }
                ],
                "region": "Europe",
                "population": 2335930,
                "_match": [
                    {
                        "path": "region",
                        "value": "Europe"
                    }
                ],
                "_meta": {
                    "lastUpdatedTimestamp": 1783787495
                }
            },
            {
                "names": {
                    "official": "Principality of Andorra"
                },
                "capitals": [
                    {
                        "attributes": {
                            "administrative": false,
                            "constitutional": false,
                            "executive": false,
                            "judicial": false,
                            "legislative": false,
                            "primary": true
                        },
                        "coordinates": {
                            "lat": 42.5,
                            "lng": 1.52
                        },
                        "name": "Andorra la Vella"
                    }
                ],
                "region": "Europe",
                "population": 89752,
                "_match": [
                    {
                        "path": "region",
                        "value": "Europe"
                    }
                ],
                "_meta": {
                    "lastUpdatedTimestamp": 1786028454
                }
            },...

Your program should:

    Fetch all countries from the API when the script starts. Parse the JSON into a list of dictionaries, each with these keys: name, capital, region, population.
    Display a menu in a while loop:

=== Country Explorer ===
1. Search by name
2. Filter by region
3. Quit
Choose an option (1-3):

    Search by name (option 1): Ask for a search term and do a case-insensitive partial match against country names. Print all matches with their capital, region, and population.

Search: land
Finland — Capital: Helsinki | Region: Europe | Population: 5,530,719
Iceland — Capital: Reykjavik | Region: Europe | Population: 366,425
...

    Filter by region (option 2): Ask for a region name (e.g., "Africa", "Asia", "Europe"). Print all countries in that region sorted by population (largest first).
    Handle missing data: Some countries in the API response don't have a capital. Use .get() or a conditional to display "N/A" instead of crashing.
    Handle errors: Wrap the initial API request in try/except and check the status code. If the request fails, print a useful message and exit.

A sample JSON excerpt for reference is available in week-9/data/sample_countries.json — you can open it to understand the response structure before writing your parser.
Save as: mini_project.py
"""

import os
import sys
import requests


URL = "https://api.restcountries.com/countries/v5"
FIELDS = "names.common,capitals,region,population"


def fetch_all_countries():
    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")
    if not api_key:
        sys.exit("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")

    headers = {"Authorization": f"Bearer {api_key}"}
    all_objects = []
    offset = 0

    while True:
        try:
            response = requests.get(
                URL,
                headers=headers,
                params={"response_fields": FIELDS, "limit": 100, "offset": offset},
                timeout=10,
            )
        except requests.exceptions.RequestException as e:
            sys.exit(f"Error fetching countries: {e}")

        if response.status_code != 200:
            sys.exit(f"API returned status {response.status_code}: {response.text[:200]}")

        try:
            data = response.json()["data"]
            objects = data["objects"]
            meta = data["meta"]
        except (ValueError, KeyError, TypeError):
            sys.exit("Unexpected response format from the API.")

        all_objects.extend(objects)

        if not meta.get("more") or not objects:
            break
        offset += len(objects)

    return all_objects


def parse_countries(raw):
    """Turn the raw API objects into flat dicts: name, capital, region, population."""
    countries = []
    for item in raw:
        names = item.get("names", {})
        capitals = item.get("capitals") or []

        # Prefer the capital marked primary; otherwise use the first one
        capital = None
        for cap in capitals:
            if cap.get("attributes", {}).get("primary"):
                capital = cap.get("name")
                break
        if capital is None and capitals:
            capital = capitals[0].get("name")

        countries.append({
            "name": names.get("common") or names.get("official") or "Unknown",
            "capital": capital,
            "region": item.get("region"),
            "population": item.get("population"),
        })
    return countries


def format_country(c):
    capital = c["capital"] or "N/A"
    region = c["region"] or "N/A"
    pop = f"{c['population']:,}" if c["population"] is not None else "N/A"
    return f"{c['name']} — Capital: {capital} | Region: {region} | Population: {pop}"


def search_by_name(countries):
    term = input("Search: ").strip().lower()
    matches = [c for c in countries if term in c["name"].lower()]
    if not matches:
        print("No countries found.")
        return
    for c in matches:
        print(format_country(c))


def filter_by_region(countries):
    region = input("Region (e.g. Africa, Asia, Europe): ").strip().lower()
    matches = [c for c in countries if (c["region"] or "").lower() == region]
    if not matches:
        print("No countries found in that region.")
        return
    matches.sort(key=lambda c: c["population"] or 0, reverse=True)
    for c in matches:
        print(format_country(c))


def main():
    countries = parse_countries(fetch_all_countries())
    

    while True:
        print("\n=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Quit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            search_by_name(countries)
        elif choice == "2":
            filter_by_region(countries)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
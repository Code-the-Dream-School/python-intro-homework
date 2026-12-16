# Mini-Project -- Country Explorer CLI

import os
import requests

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")
url = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"

def load_countries():
    print("Checking key...")
    if not API_KEY:
        print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
        exit()

    print("Sending request...")
    headers = {"Authorization": f"Bearer {API_KEY}"}

    try:
        response = requests.get(url, headers=headers)
    except requests.exceptions.RequestException:
        print("Error: Could not reach the server. Check your connection and try again.")
        exit()

    if response.status_code != 200:
        print("Error: Request failed with status code", response.status_code)
        exit()

    data = response.json()
    countries = []

    for item in data["data"]["objects"]:
        capitals = item.get("capitals", [])
        if capitals:
            capital = capitals[0].get("name", "N/A")
        else:
            capital = "N/A"

        country = {
            "name": item["names"].get("common", "N/A"),
            "capital": capital,
            "region": item.get("region", "N/A"),
            "population": item.get("population", 0),
        }
        countries.append(country)
    return countries

def print_country(country):
    print(
        f"{country['name']} - Capital: {country['capital']} | "
        f"Region: {country['region']} | Population: {country['population']:,}"
    )

def search_by_name(countries):
    term = input("Search: ").strip().lower()
    found = False

    for country in countries:
        if term in country["name"].lower():
            print_country(country)
            found = True

    if not found:
        print("No countries found.")

def filter_by_region(countries):
    region = input("Region: ").strip().lower()

    matches = []
    for country in countries:
        if country["region"].lower() == region:
            matches.append(country)

    if not matches:
        print("No countries found in that region.")
        return

    matches.sort(key=lambda c: c["population"], reverse=True)

    for country in matches:
        print_country(country)

def main():
    print("Starting...")
    countries = load_countries()
    print("Loaded", len(countries), "countries")

    print("Welcome Explorer")
    while True:
        print()
        print("=== Country Explorer ===")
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
            print("Invalid choice. Please enter 1, 2, or 3.")

main()

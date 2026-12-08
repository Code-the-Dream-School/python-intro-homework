import os
import requests


API_URL = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"



def fetch_data():
    """Fetch all country data from the REST Countries API."""
    api_key = os.getenv("RESTCOUNTRIES_API_KEY")

    if not api_key:
        print("Error: API key not found.")
        return None

    headers = {
        "Authorization": f"Bearer {api_key}"
    }

    all_countries = []
    offset = 0

    try:
        while True:
            response = requests.get(
                API_URL,
                headers=headers,
                params={"limit": 100, "offset": offset},
                timeout=10
            )
            response.raise_for_status()
            page = response.json()

            page_data = page.get("data", {})
            countries = page_data.get("objects", [])
            all_countries.extend(countries)

            meta = page_data.get("meta", {})

            if not meta.get("more", False):
                break

            offset += meta.get("count", len(countries))

        return {"data": {"objects": all_countries}}

    except requests.exceptions.RequestException as error:
        print(f"Error fetching country data: {error}")
        return None

def parse_data(data):
    """Extract useful country information from the API response."""
    countries = []

    for country in data["data"]["objects"]:
        capitals = country.get("capitals", [])
        capital = capitals[0].get("name", "N/A") if capitals else "N/A"

        country_info = {
            "name": country["names"]["common"],
            "capital": capital,
            "region": country.get("region", "N/A"),
            "population": country.get("population", 0)
        }

        countries.append(country_info)

    return countries

def display_countries(countries):
    """Display country information in a readable format."""
    for country in countries:
        print(
            f"{country['name']} | "
            f"Capital: {country['capital']} | "
            f"Region: {country['region']} | "
            f"Population: {country['population']:,}"
        )

def search_country(countries, search_term):
    """Find countries by name."""
    results = []

    for country in countries:
        if search_term.lower() in country["name"].lower():
            results.append(country)

    return results

def filter_by_region(countries, region):
    """Find countries by region."""
    results = []

    for country in countries:
        if country["region"].lower() == region.lower():
            results.append(country)

    return results

def main():
    data = fetch_data()

    if not data:
        return

    countries = parse_data(data)
    print(f"Successfully connected! {len(countries)} countries loaded.")

    while True:
        print("\n=== Country Explorer ===")
        print("1. View all countries")
        print("2. Search by name")
        print("3. Filter by region")
        print("4. Quit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            display_countries(countries)

        elif choice == "2":
            search_term = input("Enter a country name: ")
            results = search_country(countries, search_term)

            if results:
                display_countries(results)
            else:
                print("No matching countries found.")

        elif choice == "3":
            region = input("Enter a region (e.g., Africa, Asia, Europe): ")
            results = filter_by_region(countries, region)

            if results:
                display_countries(results)
            else:
                print("No countries found in that region.")

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()



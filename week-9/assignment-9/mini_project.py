
import os
import requests


url = "https://api.restcountries.com/countries/v5"

api_key = os.getenv("RESTCOUNTRIES_API_KEY")

headers = {
    "Authorization": f"Bearer {api_key}"
}

country_data = []
offset = 0

try:
    while True:
        params = {
            "response_fields": "names.common,capitals,region,population",
            "limit": 100,
            "offset": offset
        }

        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()

        data = response.json()
        batch = data["data"]["objects"]

        country_data.extend(batch)

        if not data["data"]["meta"]["more"]:
            break

        offset += len(batch)

    countries = country_data

except requests.exceptions.RequestException:
    print("Error: Could not connect to the server.")
    exit()

country_list = []

for country in countries:
    capitals = country.get("capitals") or ["N/A"]

    country_info = {
        "name": country["names"]["common"],
        "capital": capitals[0].get("name", "N/A") if isinstance(capitals[0], dict) else capitals[0],
        "region": country.get("region", "N/A"),
        "population": country.get("population", 0)
    }

    country_list.append(country_info)


def search_by_name():
    search_term = input("Search: ").lower()

    matches = [
        country for country in country_list
        if search_term in country["name"].lower()
    ]

    if matches:
        for country in matches:
            print(
                f'{country["name"]} - Capital: {country["capital"]} | '
                f'Region: {country["region"]} | '
                f'Population: {country["population"]:,}'
            )
    else:
        print("No matching countries found.")

def filter_by_region():
    region_name = input("Enter a region (e.g., Africa, Asia, Europe): ").strip().lower()

    matches = [
        country for country in country_list
        if country["region"].lower() == region_name
    ]

    if matches:
        matches.sort(key=lambda country: country["population"], reverse=True)

        for country in matches:
            print(
                f'{country["name"]} - Capital: {country["capital"]} | '
                f'Region: {country["region"]} | '
                f'Population: {country["population"]:,}'
            )
    else:
        print("No countries found in that region.")

def main():
    while True:
        print("\n=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Quit")

        choice = input("Choose an option (1-3): ")

        if choice == "1":
            search_by_name()
        elif choice == "2":
    	    filter_by_region()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


main()



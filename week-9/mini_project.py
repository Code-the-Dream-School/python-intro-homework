import os
import requests

api_key = os.environ.get("REST_COUNTRIES_API_KEY")

try:
    response = requests.get(
    'https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population',
    headers={'Authorization': f"Bearer {api_key}"},
    )
    data = response.json()
    countries = data["data"]["objects"]

except requests.exceptions.RequestException as e:
    print(f"Error fetching data: {e}")

parsed_countries = []

for country in countries:
    new_entry = {}
    new_entry["name"] = country["names"]["common"]
    new_entry["population"] = country["population"]
    if country ["capitals"]:
        new_entry["capital"] = country["capitals"][0]["name"]
    new_entry["region"] = country["region"]
    print(new_entry)

    parsed_countries.append(new_entry)

 
# Returns "N/A" if "capitals" is missing
capital_list = country.get("capitals")
capital = capital_list[0]["name"] if capital_list else "N/A"

while True:
    print("=== Country Explorer ===")
    print("1. Search by name")
    print("2. Filter by region")
    print("3. Quit")
    option = input("Choose an option (1-3):")

    # Search by name
    if option == "1":
        input_name = input("Please enter a name ")
        name_of_country = []
        for country in parsed_countries:
            if country["name"] == input_name:
                name_of_country.append(country)
        name_of_country.sort(key=lambda x: x["population"])
        for country in name_of_country:
            print(f"{country['name']} - Capital: {country['capital']} | Region: {country['region']} | Population: {country['population']}")

    # Filter by region
    if option == "2":
        input_region = input("Please enter a region ")
        countries_in_region = []
        for country in parsed_countries:
            if country["region"] == input_region:
                countries_in_region.append(country)
        countries_in_region.sort(key=lambda x: x["population"])
        for country in countries_in_region:
            print(f"{country['name']} - Capital: {country['capital']} | Region: {country['region']} | Population: {country['population']}")

    # Quit menu
    elif option == "3":
        print("Goodbye! Thanks for using Country Explorer.")
        break   

else:
    print("Invalid option. Please choose between 1 and 3.")


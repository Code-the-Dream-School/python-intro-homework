import requests
import os

#1.
API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit()

headers = {"Authorization": f"Bearer {API_KEY}"}

url = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"

country_details = []
offset = 0

while True:
    params = {"limit": 100, "offset": offset}

    try:
        response = requests.get(url, headers=headers, params=params)
        if response.status_code != 200:
            print(f"Request failed: status {response.status_code}")
            exit()
        data = response.json()["data"]
    except requests.exceptions.RequestException as e:
        print(f"Network error: {e}")
        exit()
 

    for country in data["objects"]:
        country_details.append(country)

    if not data["meta"]["more"]:
        break

    offset += 100

  
all_countries = []

for country in country_details:
    all_countries.append ({
    "name": country['names']['common'],
    "capital": country['capitals'][0]['name'] if country.get("capitals") else "N/A",
    "region": country['region'],
    "population": country['population']
    })


#2.
while True:
    print("=== Country Explorer ===")
    print( "1. Search by name")
    print("2. Filter by region")
    print("3. Quit")
    choice = input("Choose an option (1-3): ")

    if choice =='1':
        search_by_name = (input("Type the country's name: "))
        for country in all_countries:
            if search_by_name.lower() in country["name"].lower():
                print(f'{country["name"]} — Capital: {country["capital"]} | Region: {country["region"]} | Population: {country["population"]:,}')

    elif choice =='2':
        filter_by_region = (input("Type a region to filter by: "))
        regional_matches = []
        for country in all_countries:
            if filter_by_region.lower() == country["region"].lower():
                regional_matches.append(country)

        sorted_countries = sorted(regional_matches, key=lambda c: c["population"], reverse=True)

        for country in sorted_countries:
            print(f'{country["name"]} — Capital: {country["capital"]} | Region: {country["region"]} | Population: {country["population"]:,}')
            
    
    elif choice == '3':
        print("Goodbye.")
        break

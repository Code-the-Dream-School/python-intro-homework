import os
import requests 
API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")
print (API_KEY)

if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit()

url = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"
headers = {"Authorization": f"Bearer {API_KEY}"}  

try:
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print(f"Error: API returned status code {response.status_code}")
        exit()

except requests.exceptions.RequestException as e:
    print(f"Error: Could not reach the server. {e}")
    exit()

data = response.json()

countries = data["data"]["objects"]

# print(countries)
clean_data = []

for row in countries:
    clean_row = {
    "name": row["names"]["common"],
    "capital":row["capitals"][0]["name"] if row["capitals"] else "N/A",
    "population": row["population"],
    "region": row["region"]} 


    clean_data.append(clean_row)

# print(clean_data)

def search_by_name(name, clean_data):
    name1  = name.lower()
    for i in clean_data:
        if name1 in i["name"].lower():
            print(f'{i['name']} — Capital: {i['capital']} | Region: {i['region']}  | Population: {i["population"]}')


def filter_by_region (region, clean_data):
    result_of_count = []
    for i in clean_data:
            if region.lower() in i["region"].lower():
                result_of_count.append(i)

    sorted_data = sorted(result_of_count, key=lambda x: x["population"], reverse=True)
    
    for i in sorted_data:
        print(f'{i['name']} — Capital: {i['capital']} | Region: {i['region']}  | Population: {i["population"]}')
                          

# search_by_name ('be',clean_data)            
while True:
    try:
        user_input = int(input("""
              === Country Explorer ===
              1. Search by name
              2. Filter by region
              3. Quit
              Choose an option (1-3): """))

    except ValueError:
        print("Please enter a number from 1 to 3.")
        continue

    if user_input not in (1, 2, 3):
        print("Please select from 1-3")

    # Find country
    elif user_input == 1:
        name_input = input("Please enter country: ")
        search_by_name(name_input, clean_data)

    elif user_input == 2:
        region_input = input("Please enter region: ")
        filter_by_region(region_input, clean_data)

    elif user_input == 3:
        print("Thanks for using Country Explorer! See you next time!")
        break
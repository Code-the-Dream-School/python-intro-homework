import os
import requests
import sys
#Retrieve the API key from environment variables and exit if missing
API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")
if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    sys.exit(1)
#Define the API endpoint url and Bearer token authentication header
url = "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"
headers = {"Authorization": f"Bearer {API_KEY}"}
#Make the .get request and handle any errors
try:
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    data = response.json()
except requests.exceptions.RequestException as e:
    print(f"Error: {e}")
    sys.exit(1)
#Get the list of country objects and limit it to the first 10 results
countries = data.get("data", {}).get("objects", [])[:10]
#Loop through the countries and print each common name
for country in countries:
    print(country.get("names", {}).get("common", "Unknown"))
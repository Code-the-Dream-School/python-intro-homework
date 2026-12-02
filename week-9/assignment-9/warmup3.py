import requests
import os

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit()

headers = {"Authorization": f"Bearer {API_KEY}"}

response = requests.get("https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population",headers=headers)

countries = response.json()
country_list = countries["data"]["objects"]

for country in country_list[0:10]:
   print(country["names"]["common"])




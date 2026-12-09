import requests
import os

# API endpoint

url = "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"
API_KEY = os.environ.get("REST_COUNTRIES_API_KEY")
headers = {'Authorization': f"Bearer {API_KEY}"}
response = requests.get(url, headers=headers)

response.raise_for_status()

data = response.json()

countries = data["data"]["objects"]

for item in countries[:10]:
    print(item["names"]["common"])




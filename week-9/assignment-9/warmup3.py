import os
import requests

api_key = os.getenv("RESTCOUNTRIES_API_KEY")

url = "https://api.restcountries.com/countries/v5?region=Europe&response_fields=names.common,population"

headers = {
    "Authorization": f"Bearer {api_key}"
}

response = requests.get(url, headers=headers)
response.raise_for_status()

countries = response.json()["data"]["objects"]

for country in countries[:10]:
    print(country["names"]["common"])

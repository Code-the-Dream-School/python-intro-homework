import requests

# API endpoint

url = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"

response = requests.get(url)

response.raise_for_status()

data = response.json()

countries = data["data"]["objects"]

for item in countries[:10]:
    print(item["names"]["common"])




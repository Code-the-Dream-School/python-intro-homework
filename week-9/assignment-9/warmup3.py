"""
Warmup 3: Loop Through a JSON List

Fetch from this endpoint, which returns a list of countries in Europe:

https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population

Loop through the response list and print the common name of each country on its own line. Print only the first 10 results. The example below shows the format — it is truncated, and your results come from a live API, so they might differ:

Albania
Andorra
Austria
...

    Hint: The countries come back inside the response, at response.json()["data"]["objects"]. Each item in that list is a dict, and the country name is nested: item["names"]["common"].

Save as: warmup3.py
"""
import os
import requests

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit()


url = "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"

headers = {"Authorization": f"Bearer {API_KEY}"}
response = requests.get(url, headers=headers)

countries = response.json()["data"]["objects"]

for country in countries[:10]:
    print(country["names"]["common"])



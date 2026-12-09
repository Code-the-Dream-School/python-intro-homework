#Warmup 3: Loop Through a JSON List
import os
import requests

# Get API key from environment variable
API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("API key not found!")
    exit()

url = "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"
headers={"Authorization": f"Bearer {API_KEY}"}

response = requests.get(url, headers=headers)
# Check the response
print("Status code:", response.status_code)
response.raise_for_status()  # Raise an exception for HTTP errors

# Get the JSON data from the response
data = response.json()

data["data"]["objects"] # the country list
countries = data["data"]["objects"]
#print("Total countries returned:", len(countries))
print("First 10 countries in Europe:")

for item in countries[:10]:
    print(item["names"]["common"])
    


import os
import requests

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("API key not found!")
    exit()

response = requests.get(
    "https://api.restcountries.com/countries/v5?q=canada",
    headers={"Authorization": f"Bearer {API_KEY}"}
)

print("Status code:", response.status_code)

response.raise_for_status()

result = response.json()["data"]

print("==============================")
print("Data type:", type(result))
print("Data:", result)

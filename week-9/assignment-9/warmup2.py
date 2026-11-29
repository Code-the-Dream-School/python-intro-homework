"""
Warmup 2: Access Specific JSON Fields
Using the same API from Warmup 1, access and print just the name and age fields from the response. Then try accessing a key that doesn't exist (e.g., "birthday") — use .get() to avoid a KeyError and print a fallback message instead. The example below shows the format — the predicted age comes from a live API and will differ, and your fallback wording is your own:

Name: michael
Predicted age: 40
Birthday: Not available

Save as: warmup2.py
"""

import requests

response = requests.get("https://api.agify.io/?name=michael")
data = response.json()

# debug lines
#print("Status code:", response.status_code)
#print("Raw data:", data)

if "name" in data:
    print("Name:", data["name"])
    print("Predicted age:", data["age"])
else:
    print("API error:", data.get("error", "unexpected response"))

print("Birthday:", data.get("birthday", "Not available"))

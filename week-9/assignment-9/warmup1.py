"""
Warmup 1: Make Your First API Request
Use requests.get() to fetch from this endpoint:

https://api.agify.io/?name=michael

Print the HTTP status code and the full JSON response. The example below shows the format — this is a live API whose data changes, so your age and count will differ:

Status code: 200
Response: {'name': 'michael', 'age': 40, 'count': 112758}

Save as: warmup1.py
"""
import requests

response = requests.get("https://api.agify.io/?name=michael")

print("Status code:", response.status_code)
print("Response:", response.json())



import requests

response = requests.get("https://api.agify.io/?name=sarai")
print("Status code:", response.status_code)

data = response.json()
print(data)

import requests

url = "https://api.agify.io/?name=melanie"
response = requests.get(url)

data = response.json()

print("Name:", data.get("name"))
print("Predicted age:", data.get("age"))

birthday = data.get("birthday", "Not available")
print("Birthday:", birthday)

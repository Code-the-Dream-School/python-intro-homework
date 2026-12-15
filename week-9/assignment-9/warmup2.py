import requests
#Fetch from this endpoint.
url = "https://api.agify.io/?name=michael"
response = requests.get(url)

#Display full JSON response.
data = response.json()
#Display name.
print("Name:", data.get("name", "Not available"))
#Display age.
print("Predicted age:", data.get("age", "Not available"))
#Display fallback message for a key that doesn't exist.
print("Birthday:", data.get("birthday", "Not available"))

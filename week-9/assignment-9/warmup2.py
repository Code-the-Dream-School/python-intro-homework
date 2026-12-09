#Warmup 2: Access Specific JSON Fields
import requests
response = requests.get("https://api.agify.io/?name=michael")

data = response.json()

#acess specific fields in the JSON response
print("Name:", data["name"])
print("Predicted age:", data["age"])

#try accessing a field that doesn't exist
birthday = data.get("birthday", "Not available")
print("Birthday:", birthday)
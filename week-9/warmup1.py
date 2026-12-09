import requests

url = "https://api.agify.io/?name=melanie"
response = requests.get(url)

print("Status code:", response.status_code)
# Output: Status code

data = response.json()
print("Response:", data)
# Output: count, name, age 

print("Predicted age:", data["age"])
# Output: Predicted age


import requests
#Fetch from this endpoint.
url = "https://api.agify.io/?name=michael"
response = requests.get(url)
#Display status code.
print("Status code:", response.status_code)
#Display full JSON response.
data = response.json()
print("Response:", data)

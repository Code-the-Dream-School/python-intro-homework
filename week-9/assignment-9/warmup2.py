#Warmup 2: Access Specific JSON Fields

import requests

url = "https://api.agify.io/?name=michael"
response = requests.get(url)
print("Status code:", response.status_code)
data = response.json()
#birthday = data["birthday"] if data.get("birthday") else "N/A"
print (data)
#print(f'Name: {data["name"]}')
#print(f'Predicted age: {data["age"]}')
#print(f'Birthday: {birthday}')
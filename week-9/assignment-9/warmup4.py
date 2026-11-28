# Warmup 4: Handle Request Errors

import requests

url = "https://thisurldoesnotexist.example.com"
try:
    response = requests.get(url)
    
    if response.status_code != 200:
        print(f"Error: Status code {response.status_code}")

except requests.exceptions.RequestException as e:
    print(f"Error: Could not reach the server. Check your connection and try again.")

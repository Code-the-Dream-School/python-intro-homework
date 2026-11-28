# Warmup 4: Handle Request Errors

import requests

url = "https://thisurldoesnotexist.example.com"
try:
    response = requests.get(url)

except requests.exceptions.RequestException as e:
    print(f"Error: Could not reach the server. Check your connection and try again.")

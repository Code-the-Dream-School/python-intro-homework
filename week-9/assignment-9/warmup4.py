"""
Warmup 4: Handle Request Errors
Write a script that wraps a requests.get() call in try/except requests.exceptions.RequestException to handle network errors. Also check the response status code — if it's not 200, print an error message instead of trying to parse the response.
Test it by using a URL you know will fail (e.g., https://thisurldoesnotexist.example.com). The example below shows the format — your message wording might differ:

Error: Could not reach the server. Check your connection and try again.

Save as: warmup4.py
"""

import requests

try:
    response = requests.get("https://thisurldoesnotexist.example.com")
    #response = requests.get("https://httpbin.org/status/404")
except requests.exceptions.RequestException:
    print("Error: Could not reach the server. Check your connection and try again.")
else:
    if response.status_code != 200:
        print(f"Error: Request failed with status code {response.status_code}")
    else:
        print(response.json())



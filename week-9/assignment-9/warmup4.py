#Warmup 4: Handle Request Errors
import requests

try:
    response = requests.get("https://thisurldoesnotexist.example.com")
    if response.status_code == 200:
        print("Success! The server responded with status code 200.") 
    else:
        print(f"Error: Could not reach the server. Check your connection and try again.")
    


except requests.exceptions.RequestException:
    print("Error: Could not reach the server. Check your connection and try again.") 



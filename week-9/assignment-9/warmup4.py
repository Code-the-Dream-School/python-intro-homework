import requests


def fetch_data(url):
    try:
        # Send the .get request
        response = requests.get(url)
        # Check if the status code is 200
        if response.status_code != 200:
            print(f"Error: Server returned status code {response.status_code} instead of 200.")
            return

    except requests.exceptions.RequestException:
        print("Error: Could not reach the server. Check your connection and try again.")

# Test: A URL that will fail (triggers RequestException)
fetch_data("https://thisurldoesnotexist.example.com")
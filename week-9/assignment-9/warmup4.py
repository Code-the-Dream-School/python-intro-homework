import requests

# Removed spelunking.py import and wrote out try except block.


def main() -> None:
    url = "https://thisurldoesnotexist.example.com"

    try:
        response: requests.Response = requests.get(url=url)
        if response.status_code != 200:
            print(
                f"Error: Request failed with HTTP status code {response.status_code}."
            )
        else:
            data = response.json()
            print(data)
    except requests.exceptions.RequestException:
        print("Error: Could not reach the server. Check your connection and try again.")


if __name__ == "__main__":
    main()

import os
import sys

from importables.spelunking import try_get

# region prompt
# Warmup 2: Access Specific JSON Fields
# Using the same API from Warmup 1,
# access and print just the name and age fields from the response.
# Then try accessing a key that doesn't exist (e.g., "birthday") — use .get() to avoid a KeyError and print a fallback message instead. The example below shows the format — the predicted age comes from a live API and will differ, and your fallback wording is your own:

# Name: michael
# Predicted age: 40
# Birthday: Not available
# Save as: warmup2.py
# endregion prompt

# region API
API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    sys.exit()
else:
    print("API key found.")
# endregion API

# region vars
url: str = "https://api.agify.io/?name=michael"
# endregion vars

# region task
# if response.status_code != 200:
#     print(f"Something went wrong: Status Code {response.status_code}")
#     print(response.text)
# else:
#     data: dict[str, int] = response.json()

#     print(data)

#     print(f"Name:    {data['name']}")
#     print(f"Predicted age: [{data['age']}]")
#     # print(f"Birthday: {data['birthday']}")

response_try = try_get(url=url, params=None)
if response_try is not None:
    data: dict[str, int] = response_try.json()
    print(f"Name: {data.get('name', 'Not available')}")
    print(f"Predicted age: {data.get('age', 'Not available')}")
    print(f"Birthday: {data.get('birthday', 'Not available')}")

# endregion task

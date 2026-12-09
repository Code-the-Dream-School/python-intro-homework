#Part 1: Warmup Exercises
import requests

name = "michael"
response = requests.get(f"https://api.agify.io/?name={name}")

print("Status code:", response.status_code)
print("Response:", response.json())
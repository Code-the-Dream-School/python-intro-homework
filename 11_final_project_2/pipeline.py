import csv
from datetime import datetime
import requests


def fetch_countries(url="https://restcountries.com/v3.1/all", fields="name,region,population,area"):
  params = {"fields": fields}
  try:
    response = requests.get(url, params=params, timeout=10)
    if response.status_code != 200:
      print(f"Failed with code {response.status_code}")
      return []
    data = response.json()
    if not isinstance(data, list):
      print("Unexpected response format.")
      return []
    return data
  except requests.exceptions.RequestException:
    print("There is a network error.")
    return []
  except ValueError:
    print("Could not read JSON response.")
    return []


def clean_countries(raw_data):
  cleaned = []
  for item in raw_data:
    if not isinstance(item, dict):
      continue

    name_info = item.get("name") or {}
    name = str(name_info.get("common") or "").strip()
    region = str(item.get("region") or "").strip()

    if not name or not region:
      continue

    pop = item.get("population")
    area = item.get("area")

    if not isinstance(pop, (int, float)) or pop < 0:
      pop = 0
    if not isinstance(area, (int, float)) or area < 0:
      area = 0.0

    cleaned.append({
        "name": name,
        "region": region,
        "population": int(pop),
        "area": float(area),
    })

  return cleaned


def export_csv(rows, filename="countries.csv"):
  if not rows:
    print("No data to export.")
    return

  fieldnames = ["name", "region", "population", "area"]
  timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
  try:
    with open(filename, "w", newline="", encoding="utf-8") as f:
      writer = csv.DictWriter(f, fieldnames=fieldnames)
      writer.writeheader()
      writer.writerows(rows)
    print(f"Saved {len(rows)} rows to {filename} ({timestamp})")
  except OSError:
    print("Could not write CSV file.")

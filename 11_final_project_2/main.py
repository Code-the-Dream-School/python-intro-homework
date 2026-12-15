from pipeline import clean_countries, export_csv, fetch_countries


def find_country(countries, query):
  query = query.strip().lower()
  if not query:
    return []
  matches = []
  for c in countries:
    if query in c["name"].lower():
      matches.append(c)
  return matches


def filter_region(countries, region):
  region = region.strip().lower()
  if not region:
    return []
  matches = []
  for c in countries:
    if c["region"].lower() == region:
      matches.append(c)
  return matches


def show_countries(countries, limit=15):
  for c in countries[:limit]:
    print(f"{c['name']} | {c['region']} | Pop: {c['population']} | Area: {c['area']}")
  if len(countries) > limit:
    print(f"...showing {limit} of {len(countries)} results.")


def main():
  raw_data = fetch_countries()
  if not raw_data:
    print("Exiting because no data was loaded.")
    exit()

  countries = clean_countries(raw_data)

  while True:
    print("\n1. Look up a country")
    print("2. Filter by region")
    print("3. Export cleaned data to CSV")
    print("4. Quit")

    choice = input("Choose an option (1-4): ").strip()

    if choice == "1":
      name = input("Enter country name: ")
      results = find_country(countries, name)
      if results:
        show_countries(results)
      else:
        print("No matching country found.")

    elif choice == "2":
      region = input("Enter region (e.g., Africa, Europe, Americas, Asia, Oceania): ")
      results = filter_region(countries, region)
      if results:
        show_countries(results)
      else:
        print("No matching region found.")

    elif choice == "3":
      filename = input("Enter CSV filename (default: countries.csv): ").strip()
      if not filename:
        filename = "countries.csv"
      export_csv(countries, filename)

    elif choice == "4":
      print("Done.")
      break

    else:
      print("Invalid option. Enter 1, 2, 3, or 4.")


if __name__ == "__main__":
  main()

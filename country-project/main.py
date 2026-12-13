
import os
import requests
import matplotlib.pyplot as plt


BASE_URL = "https://api.restcountries.com/countries/v5"


def fetch_countries():
    """Connect to the API and retrieve country records."""

    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")

    if not api_key:
        print("Error: RESTCOUNTRIES_API_KEY is not set.")
        return []

    headers = {"Authorization": f"Bearer {api_key}"}
    countries = []
    offset = 0
    limit = 100

    try:
        while True:
            params = {
                "limit": limit,
                "offset": offset
            }

            response = requests.get(
                BASE_URL,
                headers=headers,
                params=params,
                timeout=30
            )

            response.raise_for_status()
            result = response.json()

            if not isinstance(result, dict):
                print("Error: Unexpected API response.")
                return []

            country_data = result.get("data")

            if not isinstance(country_data, dict):
                print("Error: API did not return country data.")
                print("Response:", result.get("errors", result))
                return []

            country_list = country_data.get("objects", [])
            meta = country_data.get("meta", {})

            if not isinstance(country_list, list):
                print("Error: Invalid country list.")
                return []

            if not country_list:
                break

            countries.extend(parse_countries(country_list))

            offset += len(country_list)

            if not meta.get("more", False):
                break

        return countries

    except requests.exceptions.Timeout:
        print("Error: The API request timed out.")
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to the API.")
    except requests.exceptions.HTTPError as error:
        print(f"HTTP error: {error}")
    except requests.exceptions.RequestException as error:
        print(f"Request error: {error}")
    except ValueError:
        print("Error: Could not read the API response.")

    return []


def parse_countries(country_list):
    """Extract relevant information into dictionaries."""

    countries = []

    for country in country_list:
        names = country.get("names") or {}
        common_name = names.get("common", "Unknown")

        capitals = country.get("capitals") or []

        capital = "N/A"
        if capitals and isinstance(capitals[0], dict):
            capital = capitals[0].get("name", "N/A")

        area_data = country.get("area") or {}

        if not isinstance(area_data, dict):
            area_data = {}

        countries.append({
            "name": common_name,
            "capital": capital,
            "region": country.get("region") or "Unknown",
            "population": country.get("population") or 0,
            "area": area_data.get("kilometers") or 0
        })

    return countries


def display_countries(countries):
    """Display country information."""

    if not countries:
        print("No countries to display.")
        return

    print("\n" + "=" * 75)
    print(f"{'COUNTRY':<25} {'CAPITAL':<20} {'REGION':<15} {'POPULATION':>13}")
    print("=" * 75)

    for country in countries:
        print(
            f"{country['name'][:24]:<25}"
            f"{str(country['capital'])[:19]:<20}"
            f"{country['region'][:14]:<15}"
            f"{country['population']:>13,}"
        )

    print("=" * 75)


def filter_by_region(countries):
    """Find countries belonging to a selected region."""

    region = input(
        "\nEnter a region (Africa, Americas, Asia, Europe, Oceania): "
    ).strip().lower()

    if not region:
        print("Please enter a region.")
        return

    matches = [
        country for country in countries
        if country["region"].lower() == region
    ]

    if matches:
        print(f"\nFound {len(matches)} countries in {region.title()}.")
        display_countries(matches)
    else:
        print("No countries found for that region.")


def show_most_populated(countries):
    """Display the country with the largest population."""

    if not countries:
        print("No country data available.")
        return

    largest = max(countries, key=lambda country: country["population"])

    print("\nMost populated country:")
    print(f"Country: {largest['name']}")
    print(f"Population: {largest['population']:,}")
    print(f"Capital: {largest['capital']}")

def create_population_chart(countries):
    """Create a chart showing the 10 most populated countries."""

    if not countries:
        print("No country data available for visualization.")
        return

    # Sort countries by population, largest first
    top_countries = sorted(
        countries,
        key=lambda country: country["population"],
        reverse=True
    )[:10]

    # Reverse the lists so the largest appears at the top
    top_countries.reverse()

    names = [country["name"] for country in top_countries]
    populations = [
        country["population"] for country in top_countries
    ]

    # Create the horizontal bar chart
    plt.figure(figsize=(10, 6))

    plt.barh(names, populations)

    plt.xlabel("Population (people)")
    plt.ylabel("Country")
    plt.title("Top 10 Most Populated Countries")

    # Make population tick labels easier to read
    plt.gca().xaxis.set_major_formatter(
        plt.FuncFormatter(lambda value, position: f"{value / 1_000_000:.0f}M")
    )

    plt.tight_layout()

    # Save the chart as a PNG file
    plt.savefig(
        "top_10_populated_countries.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print("Population chart saved successfully.")

def compare_countries(countries):
    """Compare two countries by name."""

    first_name = input("\nEnter the first country: ").strip().lower()
    second_name = input("Enter the second country: ").strip().lower()

    if not first_name or not second_name:
        print("Both country names are required.")
        return

    first = next(
        (c for c in countries if c["name"].lower() == first_name),
        None
    )

    second = next(
        (c for c in countries if c["name"].lower() == second_name),
        None
    )

    if first is None or second is None:
        print("One or both countries could not be found.")
        return

    print("\nCOUNTRY COMPARISON")
    print("-" * 50)

    for field in ["name", "capital", "region", "population", "area"]:
        print(f"\n{field.title()}:")

        for country in [first, second]:
            value = country[field]

            if isinstance(value, (int, float)):
                value = f"{value:,}"

            print(f"  {country['name']}: {value}")


def show_menu():
    """Display the program menu."""

    print("\n========== COUNTRY EXPLORER ==========")
    print("1. Display countries")
    print("2. Filter countries by region")
    print("3. Find the most populated country")
    print("4. Compare two countries")
    print("5. Exit")
    print("======================================")


def main():
    """Run the Country Explorer application."""

    print("Welcome to Country Explorer!")
    print("Connecting to REST Countries API...")

    countries = fetch_countries()

    if not countries:
        print("Could not load country data.")
        return

    print(f"Successfully loaded {len(countries)} country records.")

    create_population_chart(countries)

    while True:
        show_menu()
        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            display_countries(countries[:20])
            print("Showing the first 20 countries.")

        elif choice == "2":
            filter_by_region(countries)

        elif choice == "3":
            show_most_populated(countries)

        elif choice == "4":
            compare_countries(countries)

        elif choice == "5":
            print("Thank you for using Country Explorer. Goodbye!")
            break

        else:
            print("Invalid selection. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()

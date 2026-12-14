import sys
from typing import TypedDict

from pydantic import BaseModel

from importables.spelunking import api_rc, try_get


class CountrySummary(BaseModel):
    name: str
    capital: str
    region: str
    population: int


class QueryParams(TypedDict):
    response_fields: str
    offset: int
    limit: int


# region prompt
"""
## Part 2: Mini-Project — Country Explorer CLI

Use the REST Countries API to build an interactive command-line tool. This is the same API recommended for the final project, so treat this as a practice run.

**Fetch URL:**
```
https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population&limit=100
```

**Sample Response:**
```
{
    "data": {
        "objects": [
            {
                "names": {
                    "common": "Albania"
                },
                "capitals": [
                    {
                        "attributes": {
                            "administrative": false,
                            "constitutional": false,
                            "executive": false,
                            "judicial": false,
                            "legislative": false,
                            "primary": true
                        },
                        "coordinates": {
                            "lat": 41.32,
                            "lng": 19.82
                        },
                        "name": "Tirana"
                    }
                ],
                "region": "Europe",
                "population": 2335930,
                "_match": [
                    {
                        "path": "region",
                        "value": "Europe"
                    }
                ],
                "_meta": {
                    "lastUpdatedTimestamp": 1783787495
                }
            },
            {
                "names": {
                    "common": "Andorra"
                },
                "capitals": [
                    {
                        "attributes": {
                            "administrative": false,
                            "constitutional": false,
                            "executive": false,
                            "judicial": false,
                            "legislative": false,
                            "primary": true
                        },
                        "coordinates": {
                            "lat": 42.5,
                            "lng": 1.52
                        },
                        "name": "Andorra la Vella"
                    }
                ],
                "region": "Europe",
                "population": 89752,
                "_match": [
                    {
                        "path": "region",
                        "value": "Europe"
                    }
                ],
                "_meta": {
                    "lastUpdatedTimestamp": 1786028454
                }
            },...
```

Your program should:

1. Fetch all countries from the API when the script starts. Parse the JSON into a list of dictionaries, each with these keys: `name`, `capital`, `region`, `population`.

> **Getting every country takes more than one request.** The API sends back at most 100 countries per request (25 if you leave out `limit`), and there are about 250 countries. Next to `"objects"`, each response has a `"meta"` dict like `{"total": 249, "count": 100, "limit": 100, "offset": 0, "more": true}`. Add an `offset` parameter to skip the countries you already have, and keep requesting in a `while` loop until `"more"` is `false`:
>
> ```python
> all_countries = []
> offset = 0
> more = True
> while more:
>     # request the URL above, adding offset to the query string
>     # add this page's ["data"]["objects"] to all_countries
>     # read ["data"]["meta"]["more"], and add 100 to offset
> ```
>
> This uses 3 requests each time your script starts, so fetch only once, before the menu loop.
2. Display a menu in a `while` loop:

```
=== Country Explorer ===
1. Search by name
2. Filter by region
3. Quit
Choose an option (1-3):
```

3. **Search by name (option 1):** Ask for a search term and do a case-insensitive partial match against country names. Print all matches with their capital, region, and population.

```
Search: land
Finland — Capital: Helsinki | Region: Europe | Population: 5,530,719
Iceland — Capital: Reykjavik | Region: Europe | Population: 366,425
...
```

4. **Filter by region (option 2):** Ask for a region name (e.g., "Africa", "Asia", "Europe"). Print all countries in that region sorted by population (largest first).

5. **Handle missing data:** Some countries in the API response don't have a capital. Use `.get()` or a conditional to display `"N/A"` instead of crashing.

6. **Handle errors:** Wrap the initial API request in `try`/`except` and check the status code. If the request fails, print a useful message and exit.

A sample JSON excerpt for reference is available in `week-9/data/sample_countries.json` — you can open it to understand the response structure before writing your parser.

**Save as:** `mini_project.py`
"""

# endregion prompt


def router(arg: str, a_list_of_dicts: list):
    match arg:
        case "1":
            print("Search by name selected")
            search_by_name(countries=a_list_of_dicts)
        case "2":
            print("Filter by region selected")
            filter_by_region(countries=a_list_of_dicts)
        case "3":
            print("Quitting")
            quit()
        case _:
            pass


def menu():
    choice: int = 0
    display = (
        "=== Country Explorer === \n1. Search by name\n2. Filter by region\n3. Quit"
    )

    while choice not in (range(1, 4)):
        try:
            print(display)
            choice = int(input("Choose an option (1-3): ").strip())
        except ValueError:
            print(f"\nSelection: {choice} is not valid.\n")
        except KeyboardInterrupt:
            print("\nexiting")
            quit()
    return str(choice)


def search_by_name(countries: list[CountrySummary]):
    query = input("Enter country name: ").strip().lower()
    matches: list[CountrySummary] = [c for c in countries if query in c.name.lower()]
    if not matches:
        print(f"No countries found matching '{query}'.")
        return
    for c in matches:
        print(
            f"{c.name} - Capital: {c.capital}, Pop: {c.population:,} Region: {c.region}"
        )


def test_string_search():
    country: str = "albany"
    # ok so I can search for a pattern in an iterable
    # So how do
    if "al" in country:
        print(True)
        return country


def filter_by_region(countries: list[CountrySummary]):
    region = input("Enter region (e.g. Europe): ").strip().lower()
    matches: list[CountrySummary] = [c for c in countries if c.region.lower() == region]
    matches.sort(key=lambda c: c.population, reverse=True)
    if not matches:
        print(f"No regions found matching '{region}'.")
        return
    for c in matches:
        print(f"Name: {c.name}, Pop: {c.population:,}")


def quit():
    sys.exit()


def main():
    # region vars

    api_key: str = api_rc()
    headers: dict[str, str] = {"Authorization": f"Bearer {api_key}"}
    all_countries = []
    offset: int = 0
    url = "https://api.restcountries.com/countries/v5"
    params: QueryParams = {
        "response_fields": "names.common,names.official,capitals,region,population",
        "offset": offset,  # offset=0 (countries 1–100) offset=100 (countries 101–200) offset=200 (countries 201–249)
        "limit": 100,  # Max of 100 of the 250 needed.
    }
    more = True

    # endregion vars
    # region fetch

    while more:
        # request the URL above, adding offset to the query string
        # add this page's ["data"]["objects"] to all_countries
        # read ["data"]["meta"]["more"], and add 100 to offset
        response = try_get(url=url, params=params, headers=headers)
        if response is None:
            sys.exit(1)  # raises HTTPError for 4xx or 5xx
        data = response.json()
        countries = data["data"]["objects"]  # countries is a list of dicts
        more = data["data"]["meta"]["more"]

        for country in countries:
            capital_list: list[dict[str, str]] = country.get("capitals")
            all_countries.append(
                CountrySummary(
                    name=country["names"]["common"],
                    capital=capital_list[0]["name"] if capital_list else "N/A",
                    region=country["region"],
                    population=country["population"],
                )
            )

        params["offset"] += 100
    # endregion fetch

    # region menu
    while True:
        choice: str = menu()
        router(arg=choice, a_list_of_dicts=all_countries)
    # menu()
    # endregion menu

    # region op1

    # search_by_name()
    # endregion op1

    # region op2
    # filter_by_region()
    # endregion op2

    # region op3
    # quit()
    # endregion op3


# region debug
# while True:
#     choice: str = menu()
#     router(arg=choice)
# endregion debug

if __name__ == "__main__":
    main()

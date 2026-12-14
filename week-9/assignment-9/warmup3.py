# import json

from importables.spelunking import api_rc, try_get

# "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"


def main():
    # region vars
    api_key: str = api_rc()
    url = "https://api.restcountries.com/countries/v5/region/Europe"
    params: dict[str, str | int] = {
        "response_fields": "names.common,names.official,capitals,region,population"
    }
    # endregion vars
    response = try_get(
        url=url, params=params, headers={"Authorization": f"Bearer {api_key}"}
    )
    response.raise_for_status()  # raises HTTPError for 4xx or 5xx
    countries = response.json()["data"]["objects"]  # countries is a list of dicts
    #
    # print(type(countries))  # <class 'list'>
    # print(len(countries))  # the number of countries returned
    # print(countries[0])  # the first country dict, raw from the API

    # print(json.dumps(obj=countries, indent=2)) # Nice output formatting

    cleaned: list = []

    for country in countries[:10]:
        capital_list = country.get("capitals")
        cleaned.append({
            "name": country["names"]["common"],
            "capital": capital_list[0]["name"] if capital_list else "N/A",
            "region": country["region"],
            "population": country["population"],
        })
        print(f"{country['names']['common']}")

    # print(cleaned[0])
    # Output (the population number will be the current value from the API):
    # {'name': 'Albania', 'capital': 'Tirana', 'region': 'Europe', 'population': ...}


if __name__ == "__main__":
    main()

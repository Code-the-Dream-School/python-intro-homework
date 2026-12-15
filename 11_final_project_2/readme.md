# Countries CLI & CSV Pipeline

A Python CLI tool that fetches country records from the REST Countries API (`https://restcountries.com/v3.1/all`), cleans missing or invalid values, supports interactive country lookup and region filtering, and exports cleaned records to CSV.

## API Used
- **REST Countries API (v3.1):** Free public endpoint (`https://restcountries.com/v3.1/all`) queried with `fields=name,region,population,area` (no API key required).

## How to Run
1. Install dependencies:
   `pip install -r requirements.txt`
2. Run the CLI tool:
   `python main.py`

## CLI Interactions
- **Option 1 — Look up a country:** Prompts for a country name (partial or full, case-insensitive) and prints matching records (`name`, `region`, `population`, and `area`).
- **Option 2 — Filter by region:** Prompts for a region (such as `Africa`, `Europe`, `Americas`, `Asia`, or `Oceania`) and displays matching countries.
- **Option 3 — Export cleaned data to CSV:** Prompts for an output filename (defaulting to `countries.csv`) and writes the cleaned dataset using `csv.DictWriter`.
- **Option 4 — Quit:** Exits the program loop cleanly.

## Extension Track
- **Option B — Data Pipeline:** Cleans raw API records and exports a structured CSV file (`countries.csv`) using `csv.DictWriter`, alongside `datetime` from the Python standard library.

## Data Cleaning Decisions
- **Fields included:** `name`, `region`, `population`, and `area`—chosen to keep the CSV flat, readable, and focused on core country identity and scale metrics.
- **Invalid/missing records:** Skipped records that are not dictionaries or lack a non-empty `name.common` or `region`, since records without a name or region cannot be reliably identified or filtered.
- **Missing or invalid numeric values:** Checked that `population` and `area` are numeric (`int`/`float`) and non-negative; fell back to `0` or `0.0` when missing, non-numeric, or negative.
- **Type coercion:** Coerced `name` and `region` to stripped strings (`str`), `population` to `int`, and `area` to `float` prior to writing rows with `csv.DictWriter`.

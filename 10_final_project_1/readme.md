# Countries CLI & CSV Pipeline

A simple Python CLI tool that fetches country data from the REST Countries API, cleans missing or invalid fields, lets you search or filter countries, and exports cleaned records to CSV.

## How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Run the program: `python main.py`

## Cleaning Decisions (Option B)
- **Missing names or regions:** Skipped records without a valid `name.common` or `region` because those fields are needed to identify and group countries cleanly.
- **Invalid numbers:** Replaced missing, non-numeric, or negative `population` values with `0` and `area` values with `0.0` so formatting and CSV export never crash.
- **Flat schema for CSV:** Extracted just `name`, `region`, `population`, and `area` into flat dictionaries so `csv.DictWriter` writes clean columns without nested JSON structur
es.

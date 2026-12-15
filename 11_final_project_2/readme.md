# Countries CLI & CSV Pipeline

A Python CLI tool that fetches country records from the REST Countries API (`https://restcountries.com/v3.1/all`), cleans missing or invalid values, supports interactive search and region filtering, and exports cleaned records to CSV.

## API Used
- **REST Countries API (v3.1):** Free public endpoint (`https://restcountries.com/v3.1/all`) queried with `fields=name,region,population,area` 

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.
   txt

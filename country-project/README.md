# Country Explorer

## Description

Country Explorer is a Python command-line application that retrieves country information from the REST Countries API.

The application allows users to explore country data through an interactive menu.

## API Used

- REST Countries API
- Endpoint: `https://api.restcountries.com/countries/v5`

## Features

Users can:

1. Display the first 20 countries, including their capitals, regions, and populations.
2. Filter countries by region (Africa, Americas, Asia, Europe, and Oceania).
3. Find the most populated country.
4. Compare two countries by name, including their capital, region, population, and area.
5. Exit the application.

## Requirements

- Python 3
- Requests library
- REST Countries API key

## Installation

1. Clone the repository.
2. Navigate to the `country-project` directory.
3. Install the required packages:

```bash
pip install -r requirements.txt
```

## API Configuration

Set the `RESTCOUNTRIES_API_KEY` environment variable using your API key.

For Windows PowerShell:

```powershell
$env:RESTCOUNTRIES_API_KEY="your_api_key"
```

## Running the Program

Run the following command:

```bash
python main.py
```

Follow the interactive menu to explore country information.
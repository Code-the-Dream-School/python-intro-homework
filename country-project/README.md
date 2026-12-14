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

## Visualization

### Top 10 Most Populated Countries

**Question:** Which 10 countries have the largest populations, and how do their populations compare?

The project uses Matplotlib to create a horizontal bar chart displaying the 10 most populated countries based on data retrieved from the REST Countries API.

**Main takeaway:** India and China have the largest populations by a substantial margin, each exceeding 1.4 billion people. The United States ranks third, with a population considerably smaller than either country. The chart makes these differences easy to compare visually.

**Why a horizontal bar chart?**

A horizontal bar chart is appropriate for this comparison because it makes differences in population easy to identify. Country names are also easier to read along the vertical axis, particularly when displaying multiple countries.

The chart includes descriptive axis labels, a title, and population values expressed in millions for readability.

The visualization is automatically generated when Country Explorer successfully retrieves country data and is saved as:

`top_10_populated_countries.png`

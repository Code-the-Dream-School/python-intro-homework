

\# Country Explorer CLI



\## Project Description

Country Explorer is a command-line application that retrieves country information from the REST Countries API.



\## API Used

\[REST Countries API](https://restcountries.com/)



The application retrieves country names, capitals, regions, and populations.



\## Installation



1\. Clone the repository.

2\. Navigate to the `week-10/final-project` directory.

3\. Install the required packages:



```bash

pip install -r requirements.txt

```



4\. Set your REST Countries API key as an environment variable named `RESTCOUNTRIES\_API\_KEY`.



\## Running the Program



Run the following command:



```bash

python main.py

```



\## CLI Features



\- View all loaded countries.

\- Search for a country by name.

\- Filter countries by region.

\- Handle invalid menu choices with helpful messages.



\## Requirements

\- Python 3

\- requests

\- A REST Countries API key

export RESTCOUNTRIES\_API\_KEY="rc\_live\_bf050dfda73e4db9b8b5fc198514c475"




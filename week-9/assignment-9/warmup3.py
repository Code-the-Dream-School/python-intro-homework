# rc_live_d85617b1cccc4d7580e6e948e328e352

import os
import requests 
API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit()

url = "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"
headers = {"Authorization": f"Bearer {API_KEY}"}  
response = requests.get(url, headers=headers)  
#print(response.status_code)
data = response.json()
countries = data["data"]["objects"]
#print(countries[0]["names"]["common"])

country_list=[]

for country in countries[:10]:
    country_list.append(country["names"]["common"])

for i in country_list: 
    print (i)
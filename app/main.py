import requests
from api import api_url
import pandas as pd
import json

country_name = str(input('Name of country: '))
url = api_url + country_name

response = requests.get(url)

#extract data from API

if response.status_code == 200:
    data = response.json()

    filename = f'{country_name}_data.json'
    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)

    print('saved well')
else:
    print('failed to retrieve data')













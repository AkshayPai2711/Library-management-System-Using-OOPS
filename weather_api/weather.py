from config import API_KEY

import requests

def get_weather(city):
    url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city}"

    response=requests.get(url)

    if response.status_code==200:
        return response.json()
    
    return None
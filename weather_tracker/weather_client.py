import requests

class WeatherClient:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://api.openweathermap.org/data/2.5/weather"

    def get_weather(self, city):
        params = {
            "q": city,
            "units": "metric",   # FIXED spelling
            "appid": self.api_key
        }
        response = requests.get(self.base_url, params=params)
        if response.status_code == 200:
            return response.json()
        else:
            print(f"Error fetching weather for {city}: {response.status_code} {response.text}")
            return None



# import requests
# import json

# class WeatherClient:
#     def __init__(self, api_key):
#         self.api_key = api_key
#         self.base_url = f"https://api.openweathermap.org/data/3.0/onecall"

#     def get_weather(self, lat, lon):
#         params = {
#             "lat" : lat, 
#             "lon":lon, 
#             "units":"matrics", 
#             "appid" : self.api_key
#         }
#         response = requests.get(self.base_url, params=params)
#         if response.status_code ==200:
#             return response.json()
#         else:
#             print(f"Error fetching weather for {response.text}: {response.status_code}")
#             return None
            
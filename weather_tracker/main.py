import json
from weather_client import WeatherClient

def save_to_file(data, filename="data.json"):
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)

def main():
    api_key = "71509f748d8e652c85287f65c0fa0cd3"
    client = WeatherClient(api_key)
    print("\n")
    citieNames = input("Weather of city : ")
    cities = citieNames.split(" ")
    results = {}

    for city in cities:
        weather = client.get_weather(city)
        if weather:
            results[city] = {
                "temperature": weather["main"]["temp"],
                "humidity": weather["main"]["humidity"],
                "description": weather["weather"][0]["description"]
            }

    save_to_file(results)
    #print("Weather data saved to data.json")
    with open("data.json", "r") as f:
        data = json.load(f)
    for city, info in data.items():
        print(f"{city}: {info['description']} | Temp: {info['temperature']} °C | Humidity: {info['humidity']}%")
    print("\n")
if __name__ == "__main__":
    main()


# def main():
#     api_key = "71509f748d8e652c85287f65c0fa0cd3"  # replace with your actual key
#     client = WeatherClient(api_key)

#     cities = {
#         "Bangalore": (12.9716, 77.5946),
#         "Chennai": (13.0827, 80.2707),
#         "Delhi": (28.7041, 77.1025)
#     }

#     results = {}

#     for city, coords in cities.items():
#         weather = client.get_weather(*coords)
#         if weather and "current" in weather:
#             current = weather["current"]
#             results[city] = {
#                 "temperature": current["temp"],
#                 "humidity": current["humidity"],
#                 "description": current["weather"][0]["description"]
#             }

#     save_to_file(results)
#     print("Weather data saved to data.json")

# if __name__ == "__main__":
#     main()
#https://api.openweathermap.org/data/2.5/weather?q=Bangalore&appid=YOUR_API_KEY&units=metric

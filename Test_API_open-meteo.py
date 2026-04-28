import requests

# Coordinates (Vincennes)
latitude = 48.84
longitude = 2.44

# API endpoint
url = "https://api.open-meteo.com/v1/forecast"

# Parameters
params = {
    "latitude": latitude,
    "longitude": longitude,
    # "elevation": 400, 
    "current_weather": True
}

# Request
response = requests.get(url, params=params)
data = response.json() #Converti le .json en dictionnaire python

# Extract values
current = data["current_weather"]
temperature = current["temperature"]
windspeed = current["windspeed"]

# print(data)

# Output
print(f"Temperature: {temperature} °C")
print(f"Wind speed: {windspeed} km/h")
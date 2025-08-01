from dotenv import load_dotenv
import requests
import os

load_dotenv()

api_key = os.getenv("OPENWEATHER_API_KEY")

if not api_key:
    print("API key not found. Set it in your .env file.")
    exit()

city = input("Enter the name of a city: ")
weather_url = requests.get(
    f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
)

if weather_url.status_code != 200:
    print("Error fetching weather data.")
    print("Status code:", weather_url.status_code)
    print("Details:", weather_url.json())
else:
    data = weather_url.json()
    weather = data['weather'][0]['main']
    temp = round(data['main']['temp'])
    print(f"The weather in {city} is {weather} with a temperature of {temp}°C.")

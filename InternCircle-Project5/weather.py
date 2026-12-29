import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")

url = "https://api.openweathermap.org/data/2.5/weather"

while True:

    city = input("\nEnter city name (or exit to quit): ").strip()

    if city.lower() == "exit":
        print("Thank you for using Weather App!")
        break

    if not city:
        print("Please enter a city name.")
        continue

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

    except requests.exceptions.Timeout:
        print("Request timed out. Please try again.")
        continue

    except requests.exceptions.ConnectionError:
        print("No internet connection. Please check your network.")
        continue

    except requests.exceptions.RequestException as error:
        print("Request failed:", error)
        continue

    print("Status Code:", response.status_code)

    if response.status_code == 200:

        data = response.json()

        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        weather = data["weather"][0]["description"]
        wind_speed = data["wind"]["speed"]

        print("\n===== WEATHER REPORT =====")
        print("City:", data["name"])
        print("Temperature:", temperature, "°C")
        print("Feels Like:", feels_like, "°C")
        print("Humidity:", humidity, "%")
        print("Weather:", weather)
        print("Wind Speed:", wind_speed, "m/s")

    elif response.status_code == 404:
        print("City not found! Please enter a valid city name.")

    elif response.status_code == 401:
        print("Invalid API key or API key not activated yet.")

    else:
        print("Something went wrong. Status Code:", response.status_code)

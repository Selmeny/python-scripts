import requests
from datetime import datetime


def main():
    city = "Brisbane"  # Change this
    print(f"Weather for {city}")
    print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    weather = get_weather(city)
    if weather:
        print(f"Temp: {weather['temp_c']}°C")
        print(f"Feels like: {weather['feels_like']}°C")
        print(f"Condition: {weather['desc']}")
        print(f"Humidity: {weather['humidity']}%")
        print(f"\nFinished: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


def get_weather(city):
    """Fetch weather data from a city and return Dict or None"""
    url = f"https://wttr.in/{city}/?format=j1"

    try:
        request = requests.get(url, timeout=10)
        request.raise_for_status()

        current = request.json()["current_condition"][0]
        return {
            "temp_c": current["temp_C"],
            "feels_like": current["FeelsLikeC"],
            "desc": current["weatherDesc"][0]["value"],
            "humidity": current["humidity"],
        }
    except Exception as e:
        print(f"Error: {e}")
        return None


if __name__ == "__main__":
    main()

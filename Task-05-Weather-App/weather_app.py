"""CLI weather app using OpenWeather current weather and 5-day forecast APIs."""
import os
import sys
import requests

BASE_URL = "https://api.openweathermap.org/data/2.5"


def fetch_json(endpoint, params):
    try:
        response = requests.get(f"{BASE_URL}/{endpoint}", params=params, timeout=15)
        if response.status_code == 401:
            print("API key is invalid or not active yet.")
            return None
        if response.status_code == 404:
            print("City not found. Check the spelling and try again.")
            return None
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print(f"Weather service request failed: {error}")
        return None
    except ValueError:
        print("The service returned an invalid JSON response.")
        return None


def main():
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        print("Set the OPENWEATHER_API_KEY environment variable first.")
        print("Windows PowerShell: $env:OPENWEATHER_API_KEY='YOUR_API_KEY'")
        print("macOS/Linux: export OPENWEATHER_API_KEY='YOUR_API_KEY'")
        sys.exit(1)

    city = input("Enter city name: ").strip()
    if not city:
        print("City name cannot be empty.")
        return

    params = {"q": city, "appid": api_key, "units": "metric"}
    current = fetch_json("weather", params)
    if not current:
        return

    details = current["main"]
    description = current["weather"][0]["description"].capitalize()
    print(f"\nWeather in {current['name']}, {current['sys']['country']}")
    print(f"Condition: {description}")
    print(f"Temperature: {details['temp']:.1f}°C (feels like {details['feels_like']:.1f}°C)")
    print(f"Humidity: {details['humidity']}%")
    print(f"Wind speed: {current.get('wind', {}).get('speed', 'N/A')} m/s")

    forecast = fetch_json("forecast", params)
    if forecast:
        print("\nUpcoming forecast (3-hour intervals):")
        for item in forecast.get("list", [])[:5]:
            desc = item["weather"][0]["description"]
            print(f"{item['dt_txt']}: {item['main']['temp']:.1f}°C, {desc}")


if __name__ == "__main__":
    main()

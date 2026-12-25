# Task 05 – Weather App with OpenWeather API

Fetches current temperature, feels-like temperature, humidity, wind speed, and upcoming 3-hour forecast entries for a city.

## 1. Get an API key
Create an account at [OpenWeather](https://openweathermap.org/api) and obtain an API key. API activation may take some time.

## 2. Install dependency
```bash
python -m pip install -r requirements.txt
```

## 3. Set the API key (do not hard-code or commit it)

Windows PowerShell:
```powershell
$env:OPENWEATHER_API_KEY="YOUR_API_KEY"
```

macOS/Linux:
```bash
export OPENWEATHER_API_KEY="YOUR_API_KEY"
```

## 4. Run
```bash
python weather_app.py
```

The app uses OpenWeather's current weather and 5-day/3-hour forecast endpoints, metric units, request timeouts, and basic HTTP/API error handling. Never publish your API key.

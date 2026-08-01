import os
from pathlib import Path

import requests
from flask import Flask, render_template, request

app = Flask(__name__)

CITY_OPTIONS = [
    "London",
    "Paris",
    "Tokyo",
    "New York",
    "Sydney",
    "Dubai",
]


def load_api_key():
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if api_key:
        return api_key

    env_file = Path(__file__).resolve().parent / ".env"
    if env_file.exists():
        for line in env_file.read_text().splitlines():
            if line.startswith("OPENWEATHER_API_KEY="):
                return line.split("=", 1)[1].strip().strip('"\'')

    return None


def get_weather(city: str):
    api_key = load_api_key()
    if not api_key:
        raise RuntimeError("OPENWEATHER_API_KEY is not set")

    url = (
        "https://api.openweathermap.org/data/2.5/weather"
        "?q=" + city + "&appid=" + api_key + "&units=metric"
    )

    response = requests.get(url, timeout=10)
    if response.status_code != 200:
        try:
            payload = response.json()
        except ValueError:
            payload = {}
        detail = payload.get("message") or f"Weather API error ({response.status_code})"
        raise RuntimeError(detail)

    response.raise_for_status()
    return response.json()


def get_forecast(city: str):
    api_key = load_api_key()
    if not api_key:
        raise RuntimeError("OPENWEATHER_API_KEY is not set")

    url = (
        "https://api.openweathermap.org/data/2.5/forecast"
        "?q=" + city + "&appid=" + api_key + "&units=metric"
    )

    response = requests.get(url, timeout=10)
    if response.status_code != 200:
        try:
            payload = response.json()
        except ValueError:
            payload = {}
        detail = payload.get("message") or f"Weather API error ({response.status_code})"
        raise RuntimeError(detail)

    response.raise_for_status()
    payload = response.json()
    forecast_items = []
    for item in payload.get("list", [])[:8]:
        forecast_items.append(
            {
                "date": item.get("dt_txt", "").split(" ")[0],
                "temp": round(item.get("main", {}).get("temp", 0)),
                "description": item.get("weather", [{}])[0].get("description", ""),
                "icon": item.get("weather", [{}])[0].get("icon", ""),
            }
        )
    return forecast_items


@app.route("/", methods=["GET", "POST"])
def index():
    weather_data = None
    forecast_data = None
    error_message = None

    if request.method == "POST":
        city = request.form.get("city", "").strip()
        if not city:
            error_message = "Please enter a city name"
        else:
            try:
                weather_data = get_weather(city)
                forecast_data = get_forecast(city)
            except RuntimeError as exc:
                error_message = str(exc)
            except Exception as exc:
                error_message = str(exc) or "Unable to fetch weather for that city"

    return render_template(
        "index.html",
        weather_data=weather_data,
        forecast_data=forecast_data,
        error_message=error_message,
        city_options=CITY_OPTIONS,
    )


if __name__ == "__main__":
    app.run(debug=True)

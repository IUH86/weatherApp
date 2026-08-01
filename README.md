# Weather App

A simple Flask web application that lets users select a city from a dropdown and view the current weather with a weather icon.

## Features

- Select a city from a dropdown list
- Fetch current weather data from OpenWeatherMap
- Display temperature, description, humidity, and wind speed
- Show a weather icon from the API response
- Handle invalid input and API errors gracefully

## Project Structure

- `app.py` - Flask application and weather request logic
- `templates/index.html` - Main page UI
- `static/style.css` - Page styling
- `tests/test_app.py` - Basic automated tests

## Requirements

- Python 3.9+
- Flask
- requests

## Setup

1. Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Create a local environment file for your API key:

   ```bash
   cp .env.example .env
   ```

4. Edit `.env` and replace the placeholder with your real OpenWeather API key:

   ```bash
   OPENWEATHER_API_KEY=your_api_key_here
   ```

5. Start the app:

   ```bash
   python app.py
   ```

## Run the App

```bash
python app.py
```

Then open:

```text
http://127.0.0.1:5000
```

## Testing

Run the test suite with:

```bash
python -m unittest discover -s tests -v
```

## Notes

The app uses the OpenWeatherMap API. You will need a valid API key to fetch weather data successfully.

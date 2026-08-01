import unittest
from unittest.mock import patch

from app import app


class WeatherAppTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
        self.client.testing = True

    def test_home_page_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("Weather Forecast", response.get_data(as_text=True))

    def test_city_dropdown_is_rendered(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn('<select name="city"', response.get_data(as_text=True))
        self.assertIn('>London<', response.get_data(as_text=True))

    def test_empty_city_shows_error(self):
        response = self.client.post("/", data={"city": "   "})
        self.assertEqual(response.status_code, 200)
        self.assertIn("Please enter a city name", response.get_data(as_text=True))

    @patch("app.get_forecast")
    @patch("app.get_weather")
    def test_weather_data_is_rendered(self, mock_get_weather, mock_get_forecast):
        mock_get_weather.return_value = {
            "name": "London",
            "sys": {"country": "GB"},
            "weather": [{"description": "clear sky", "icon": "01d"}],
            "main": {"temp": 21, "humidity": 54},
            "wind": {"speed": 5.2},
        }
        mock_get_forecast.return_value = [
            {"date": "Mon", "temp": 22, "description": "clear sky", "icon": "01d"},
            {"date": "Tue", "temp": 20, "description": "rain", "icon": "10d"},
        ]

        response = self.client.post("/", data={"city": "London"})
        self.assertEqual(response.status_code, 200)
        self.assertIn("London", response.get_data(as_text=True))
        self.assertIn("21°C", response.get_data(as_text=True))
        self.assertIn("Mon", response.get_data(as_text=True))

    @patch("app.get_weather")
    def test_api_error_message_is_rendered(self, mock_get_weather):
        mock_get_weather.side_effect = RuntimeError("Invalid API key. Please see https://openweathermap.org/faq#error401")

        response = self.client.post("/", data={"city": "London"})
        self.assertEqual(response.status_code, 200)
        self.assertIn("Invalid API key", response.get_data(as_text=True))

    @patch("app.os.getenv")
    def test_get_weather_requires_api_key_when_missing(self, mock_getenv):
        mock_getenv.return_value = None

        with self.assertRaises(RuntimeError):
            from app import get_weather

            get_weather("London")


if __name__ == "__main__":
    unittest.main()

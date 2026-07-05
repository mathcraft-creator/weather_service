import unittest
from unittest.mock import patch

import app as app_module
from app import create_app


class WeatherWebAppTest(unittest.TestCase):
    def setUp(self):
        app = create_app()
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_index_page_loads_search_form(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn("날씨 검색", response.get_data(as_text=True))
        self.assertIn("location", response.get_data(as_text=True))

    def test_vercel_entrypoint_exposes_flask_app(self):
        self.assertIs(app_module.app.__class__, create_app().__class__)

    def test_weather_api_requires_location(self):
        response = self.client.get("/api/weather")

        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.get_json()["error"], "위치를 입력해주세요.")

    @patch("app.plot_temperature_png", return_value=b"\x89PNG image data")
    @patch(
        "app.parse_hourly_temperatures",
        return_value=[("00:00", 21.1), ("01:00", 20.8)],
    )
    @patch("app.fetch_weather", return_value={"hourly": {}})
    @patch(
        "app.fetch_location",
        return_value={
            "name": "서울",
            "admin1": "서울특별시",
            "country": "대한민국",
            "latitude": 37.5665,
            "longitude": 126.978,
            "timezone": "Asia/Seoul",
        },
    )
    def test_weather_api_returns_graph_for_location(
        self,
        fetch_location_mock,
        fetch_weather_mock,
        parse_hourly_temperatures_mock,
        plot_temperature_png_mock,
    ):
        response = self.client.get("/api/weather?location=Seoul")

        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        self.assertEqual(payload["location"], "서울, 서울특별시, 대한민국")
        self.assertEqual(payload["temperatures"][0], {"time": "00:00", "temperature": 21.1})
        self.assertTrue(payload["image"].startswith("data:image/png;base64,"))
        fetch_location_mock.assert_called_once_with("Seoul")
        fetch_weather_mock.assert_called_once_with(37.5665, 126.978, "Asia/Seoul")
        plot_temperature_png_mock.assert_called_once()


if __name__ == "__main__":
    unittest.main()

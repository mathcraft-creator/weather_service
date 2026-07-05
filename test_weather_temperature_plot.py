import unittest

from weather_temperature_plot import (
    build_forecast_url,
    build_geocoding_url,
    format_location_label,
    parse_hourly_temperatures,
    parse_location_result,
    plot_temperature_png,
)


class WeatherTemperaturePlotTest(unittest.TestCase):
    def test_build_forecast_url_requests_today_hourly_temperature(self):
        url = build_forecast_url(37.5665, 126.9780, "Asia/Seoul")

        self.assertIn("https://api.open-meteo.com/v1/forecast?", url)
        self.assertIn("latitude=37.5665", url)
        self.assertIn("longitude=126.978", url)
        self.assertIn("hourly=temperature_2m", url)
        self.assertIn("forecast_days=1", url)
        self.assertIn("timezone=Asia%2FSeoul", url)

    def test_parse_hourly_temperatures_returns_time_temperature_pairs(self):
        payload = {
            "hourly": {
                "time": ["2026-07-05T00:00", "2026-07-05T01:00"],
                "temperature_2m": [24.1, 23.8],
            }
        }

        rows = parse_hourly_temperatures(payload)

        self.assertEqual(
            rows,
            [
                ("00:00", 24.1),
                ("01:00", 23.8),
            ],
        )

    def test_build_geocoding_url_requests_one_korean_language_result(self):
        url = build_geocoding_url("Seoul")

        self.assertIn("https://geocoding-api.open-meteo.com/v1/search?", url)
        self.assertIn("name=Seoul", url)
        self.assertIn("count=1", url)
        self.assertIn("language=ko", url)

    def test_parse_location_result_returns_first_location(self):
        payload = {
            "results": [
                {
                    "name": "서울",
                    "country": "대한민국",
                    "admin1": "서울특별시",
                    "latitude": 37.5665,
                    "longitude": 126.978,
                    "timezone": "Asia/Seoul",
                }
            ]
        }

        location = parse_location_result(payload)

        self.assertEqual(location["name"], "서울")
        self.assertEqual(location["country"], "대한민국")
        self.assertEqual(location["latitude"], 37.5665)
        self.assertEqual(location["longitude"], 126.978)
        self.assertEqual(location["timezone"], "Asia/Seoul")

    def test_parse_location_result_raises_for_empty_results(self):
        with self.assertRaises(ValueError):
            parse_location_result({})

    def test_format_location_label_joins_available_location_parts(self):
        label = format_location_label(
            {
                "name": "서울",
                "admin1": "서울특별시",
                "country": "대한민국",
            }
        )

        self.assertEqual(label, "서울, 서울특별시, 대한민국")

    def test_plot_temperature_png_returns_png_bytes(self):
        png_bytes = plot_temperature_png(
            [
                ("00:00", 24.1),
                ("01:00", 23.8),
            ],
            "Seoul",
        )

        self.assertTrue(png_bytes.startswith(b"\x89PNG"))
        self.assertGreater(len(png_bytes), 1000)


if __name__ == "__main__":
    unittest.main()

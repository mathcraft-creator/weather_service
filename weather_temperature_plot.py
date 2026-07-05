import json
from io import BytesIO
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


LATITUDE = 37.5665
LONGITUDE = 126.9780
TIMEZONE = "Asia/Seoul"
OUTPUT_FILE = Path("today_temperature.png")

API_URL = "https://api.open-meteo.com/v1/forecast"
GEOCODING_API_URL = "https://geocoding-api.open-meteo.com/v1/search"


def build_forecast_url(latitude, longitude, timezone):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": "temperature_2m",
        "forecast_days": 1,
        "timezone": timezone,
    }
    return f"{API_URL}?{urllib.parse.urlencode(params)}"


def build_geocoding_url(location_name):
    params = {
        "name": location_name,
        "count": 1,
        "language": "ko",
    }
    return f"{GEOCODING_API_URL}?{urllib.parse.urlencode(params)}"


def fetch_weather(latitude=LATITUDE, longitude=LONGITUDE, timezone=TIMEZONE):
    request_url = build_forecast_url(latitude, longitude, timezone)
    with urllib.request.urlopen(request_url, timeout=10) as response:
        return json.loads(response.read().decode("utf-8"))


def fetch_location(location_name):
    request_url = build_geocoding_url(location_name)
    with urllib.request.urlopen(request_url, timeout=10) as response:
        return parse_location_result(json.loads(response.read().decode("utf-8")))


def parse_location_result(payload):
    results = payload.get("results") or []
    if not results:
        raise ValueError("검색한 위치를 찾을 수 없습니다.")

    location = results[0]
    return {
        "name": location["name"],
        "country": location.get("country", ""),
        "admin1": location.get("admin1", ""),
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        "timezone": location["timezone"],
    }


def format_location_label(location):
    parts = [
        location.get("name"),
        location.get("admin1"),
        location.get("country"),
    ]
    return ", ".join(part for part in parts if part)


def parse_hourly_temperatures(payload):
    times = payload["hourly"]["time"]
    temperatures = payload["hourly"]["temperature_2m"]

    rows = []
    for time_text, temperature in zip(times, temperatures):
        hour = datetime.fromisoformat(time_text).strftime("%H:%M")
        rows.append((hour, temperature))
    return rows


def draw_temperature_plot(rows, title):
    hours = [hour for hour, _ in rows]
    temperatures = [temperature for _, temperature in rows]

    plt.figure(figsize=(12, 6))
    plt.plot(hours, temperatures, marker="o", linewidth=2)
    plt.title(title)
    plt.xlabel("Time")
    plt.ylabel("Temperature (C)")
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()


def save_temperature_plot(rows, output_file=OUTPUT_FILE):
    draw_temperature_plot(rows, "Today's Hourly Temperature")
    plt.savefig(output_file, dpi=150)
    plt.close()


def plot_temperature_png(rows, location_label):
    image = BytesIO()
    draw_temperature_plot(rows, f"Today's Hourly Temperature - {location_label}")
    plt.savefig(image, format="png", dpi=150)
    plt.close()
    image.seek(0)
    return image.getvalue()


def main():
    weather = fetch_weather()
    rows = parse_hourly_temperatures(weather)
    save_temperature_plot(rows)
    print(f"Saved graph: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()

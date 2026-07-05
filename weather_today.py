import json
import urllib.parse
import urllib.request
from datetime import datetime


LATITUDE = 37.5665
LONGITUDE = 126.9780
TIMEZONE = "Asia/Seoul"

API_URL = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": LATITUDE,
    "longitude": LONGITUDE,
    "hourly": ",".join(
        [
            "temperature_2m",
            "relative_humidity_2m",
            "precipitation",
            "weather_code",
            "wind_speed_10m",
        ]
    ),
    "forecast_days": 1,
    "timezone": TIMEZONE,
}

request_url = f"{API_URL}?{urllib.parse.urlencode(params)}"

with urllib.request.urlopen(request_url, timeout=10) as response:
    weather = json.loads(response.read().decode("utf-8"))

hourly = weather["hourly"]

print("오늘 1시간 간격 날씨")
print("-" * 60)

for i, time_text in enumerate(hourly["time"]):
    dt = datetime.fromisoformat(time_text)

    print(
        f"{dt.strftime('%Y-%m-%d %H:%M')} | "
        f"기온: {hourly['temperature_2m'][i]} C | "
        f"습도: {hourly['relative_humidity_2m'][i]}% | "
        f"강수량: {hourly['precipitation'][i]}mm | "
        f"풍속: {hourly['wind_speed_10m'][i]}km/h | "
        f"날씨코드: {hourly['weather_code'][i]}"
    )

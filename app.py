import base64

from flask import Flask, jsonify, render_template, request

from weather_temperature_plot import (
    fetch_location,
    fetch_weather,
    format_location_label,
    parse_hourly_temperatures,
    plot_temperature_png,
)


def create_app():
    app = Flask(__name__)

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.get("/api/weather")
    def weather():
        location_name = request.args.get("location", "").strip()
        if not location_name:
            return jsonify({"error": "위치를 입력해주세요."}), 400

        try:
            location = fetch_location(location_name)
            weather_payload = fetch_weather(
                location["latitude"],
                location["longitude"],
                location["timezone"],
            )
            rows = parse_hourly_temperatures(weather_payload)
            location_label = format_location_label(location)
            image_bytes = plot_temperature_png(rows, "Today")
        except ValueError as error:
            return jsonify({"error": str(error)}), 404
        except Exception:
            return jsonify({"error": "날씨 정보를 불러오지 못했습니다."}), 502

        image_base64 = base64.b64encode(image_bytes).decode("ascii")
        return jsonify(
            {
                "location": location_label,
                "temperatures": [
                    {"time": hour, "temperature": temperature}
                    for hour, temperature in rows
                ],
                "image": f"data:image/png;base64,{image_base64}",
            }
        )

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)

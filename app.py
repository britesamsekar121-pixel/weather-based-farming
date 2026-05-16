from flask import Flask, render_template, request
import requests
import matplotlib.pyplot as plt
import os

from weather_api import get_weather, get_api_key
from advisor import get_advice

app = Flask(__name__)

def generate_graph(temp):
    temps = [temp - 2, temp - 1, temp, temp + 1, temp + 2]

    plt.figure(figsize=(5, 3))
    plt.plot(temps, marker='o')
    plt.title("Temperature Trend")
    plt.xlabel("Time")
    plt.ylabel("Temperature (°C)")
    plt.grid(True)
    plt.savefig("static/graph.png")
    plt.close()

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    error = None

    if request.method == "POST":
        city = request.form["city"]
        crop = request.form["crop"]

        weather, weather_error = get_weather(city)
        print(weather, weather_error)
        if weather:
            generate_graph(weather["temp"])

            advice = get_advice(crop, weather["temp"], weather["humidity"])

            if weather["rain"] > 0:
                rain_alert = "🌧 Rain expected! Avoid irrigation"
            else:
                rain_alert = "☀️ No rain expected"

            result = {
                "city": city,
                "temp": weather["temp"],
                "humidity": weather["humidity"],
                "desc": weather["description"],
                "advice": advice,
                "rain_alert": rain_alert
            }
        else:
            error = weather_error or "Could not retrieve weather data. Please check the city name and API key."

    return render_template("index.html", result=result, error=error)

@app.route("/get_city")
def get_city():
    lat = request.args.get("lat")
    lon = request.args.get("lon")

    if not lat or not lon:
        return {"error": "Missing latitude or longitude"}, 400

    API_KEY = get_api_key()
    if not API_KEY:
        return {"error": "API key not configured. Please set OPENWEATHER_API_KEY environment variable or create a .env file."}, 500

    try:
        url = f"https://api.openweathermap.org/geo/1.0/reverse?lat={lat}&lon={lon}&appid={API_KEY}"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        if data and isinstance(data, list) and len(data) > 0:
            return {"city": data[0]["name"]}
        else:
            return {"error": "Could not determine city"}, 404
    except requests.RequestException as e:
        return {"error": f"API request failed: {str(e)}"}, 500
    except (KeyError, IndexError):
        return {"error": "Invalid API response"}, 500

if __name__ == "__main__":
    app.run(debug=True)
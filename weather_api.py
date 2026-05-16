import requests
import os


def get_api_key():
    api_key = os.environ.get("OPENWEATHER_API_KEY")
    if api_key:
        return api_key.strip().strip('"').strip("'")

    env_path = os.path.join(os.path.dirname(__file__), ".env")
    if os.path.exists(env_path):
        with open(env_path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                if "=" not in line:
                    continue
                key, value = line.split("=", 1)
                if key.strip() == "OPENWEATHER_API_KEY":
                    return value.strip().strip('"').strip("'")

    return None


def get_weather(city):
    api_key = get_api_key()
    if not api_key:
        return None, "API key not configured. Please set OPENWEATHER_API_KEY environment variable or create a .env file."

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        if data.get("cod") != 200:
            error_msg = data.get("message", f"API error: {data.get('cod')}")
            return None, f"Weather API error: {error_msg}"

        weather = {
            "temp": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "description": data["weather"][0]["description"],
            "rain": data.get("rain", {}).get("1h", 0)
        }
        return weather, None
    except requests.RequestException as e:
        return None, f"Network error: {str(e)}"
    except (KeyError, IndexError) as e:
        return None, f"Invalid API response: {str(e)}"
# Weather Farming Advisor

A Flask web application that provides farming advice based on current weather conditions.

## Setup

1. Install dependencies:
   ```
   pip install flask requests matplotlib
   ```

2. Get an API key from [OpenWeatherMap](https://openweathermap.org/api)

3. Set the environment variable:
   ```bash
   export OPENWEATHER_API_KEY=your_actual_api_key_here
   ```
   On Windows Command Prompt:
   ```cmd
   setx OPENWEATHER_API_KEY "your_actual_api_key_here"
   ```
   On Windows PowerShell:
   ```powershell
   $env:OPENWEATHER_API_KEY = "your_actual_api_key_here"
   ```
   Or create a `.env` file in the project root with:
   ```text
   OPENWEATHER_API_KEY=your_actual_api_key_here
   ```

4. Restart the application after configuring the key:
   ```
   python app.py
   ```
   ```
   python app.py
   ```

5. Open your browser to `http://localhost:5000`

## Features

- Enter a city to get weather-based farming advice
- Supports rice, wheat, and corn crops
- Displays temperature, humidity, weather description
- Shows rain alerts
- Generates a simple temperature trend graph
- Option to use current location (requires geolocation permission and API key)

## Troubleshooting

- If "Use My Location" doesn't work: Ensure geolocation is enabled in your browser and you've allowed location access.
- If "Get Advice" shows an error: Check that your API key is set correctly and the city name is valid.
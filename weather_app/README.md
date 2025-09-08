# ⛅ Real-Time Weather App (Streamlit + OpenWeatherMap)

A simple Streamlit app that shows **current weather** and a **5‑day forecast** for any city, with unit toggle (°C/°F), dynamic icons, and a temperature chart.

## Features
- Search any city (uses OpenWeatherMap Geocoding)
- Current temperature, feels like, humidity, wind, pressure
- Sunrise / Sunset (localized)
- 5‑day forecast (3‑hour steps) with a Matplotlib chart
- Dynamic weather icons & simple emoji indicators
- Toggle units: Celsius / Fahrenheit

## Setup

1) **Clone / Download** this folder.
2) Create a virtual environment (optional but recommended):
```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
# or
source .venv/bin/activate  # macOS/Linux
```
3) Install dependencies:
```bash
pip install -r requirements.txt
```
4) Add your OpenWeatherMap API key:
- Copy `.env.example` to `.env`
- Put your key in `OPENWEATHER_API_KEY=...`

## Run
```bash
streamlit run app.py
```
Open the URL that appears in your console (usually http://localhost:8501).

## Sample Queries
- `Bhubaneswar`
- `London`
- `New York, US`
- `Paris, FR`
- `Tokyo`

## Notes
- Free tier of OpenWeatherMap enforces rate limits. Use the sidebar to paste your API key if you don't want to commit `.env`.
- Forecast is 5 days in 3‑hour increments (40 points) per the OpenWeatherMap /forecast endpoint.
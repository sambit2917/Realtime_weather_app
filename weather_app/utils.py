import requests
from datetime import datetime, timedelta
from typing import Optional, Dict, Any

DEFAULT_TIMEOUT = 12  # seconds

class WeatherAPIError(Exception):
    pass

def geocode_city(city: str, api_key: str, limit: int = 1) -> Optional[dict]:
    """Use OpenWeatherMap Geocoding API to convert city name to lat/lon."""
    url = "http://api.openweathermap.org/geo/1.0/direct"
    params = {"q": city, "limit": limit, "appid": api_key}
    r = requests.get(url, params=params, timeout=DEFAULT_TIMEOUT)
    if r.status_code != 200:
        raise WeatherAPIError(f"Geocoding failed: {r.status_code} - {r.text}")
    data = r.json()
    return data[0] if data else None

def get_current_weather(lat: float, lon: float, api_key: str, units: str = "metric") -> Dict[str, Any]:
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"lat": lat, "lon": lon, "appid": api_key, "units": units}
    r = requests.get(url, params=params, timeout=DEFAULT_TIMEOUT)
    if r.status_code != 200:
        raise WeatherAPIError(f"Current weather failed: {r.status_code} - {r.text}")
    return r.json()

def get_forecast(lat: float, lon: float, api_key: str, units: str = "metric") -> Dict[str, Any]:
    """5-day / 3-hour forecast"""
    url = "https://api.openweathermap.org/data/2.5/forecast"
    params = {"lat": lat, "lon": lon, "appid": api_key, "units": units}
    r = requests.get(url, params=params, timeout=DEFAULT_TIMEOUT)
    if r.status_code != 200:
        raise WeatherAPIError(f"Forecast failed: {r.status_code} - {r.text}")
    return r.json()

def local_dt_from_unix(ts_utc: int, tz_offset_seconds: int) -> datetime:
    """Convert UNIX UTC timestamp + tz offset seconds -> local datetime (naive)."""
    # API returns UNIX UTC seconds for sunrise/sunset, and timezone offset (seconds)
    return datetime.utcfromtimestamp(ts_utc) + timedelta(seconds=tz_offset_seconds)

def icon_url(icon_code: str, size: str = "@2x") -> str:
    return f"http://openweathermap.org/img/wn/{icon_code}{size}.png"

def pick_condition_emoji(main: str) -> str:
    main = (main or "").lower()
    if "rain" in main: return "🌧️"
    if "drizzle" in main: return "🌦️"
    if "snow" in main: return "❄️"
    if "thunder" in main: return "⛈️"
    if "cloud" in main: return "☁️"
    if "clear" in main: return "☀️"
    if "mist" in main or "fog" in main or "haze" in main: return "🌫️"
    return "🌍"
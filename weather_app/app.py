import streamlit as st
import requests
from datetime import datetime
import pandas as pd
import os
from dotenv import load_dotenv

# --- Configuration ---
load_dotenv("my_API.env")
API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "http://api.openweathermap.org/data/2.5/"

# --- Helper Functions ---
def get_weather_data(city, unit="metric"):
    current_weather_url = f"{BASE_URL}weather?q={city}&appid={API_KEY}&units={unit}"
    forecast_url = f"{BASE_URL}forecast?q={city}&appid={API_KEY}&units={unit}"

    current_response = requests.get(current_weather_url)
    forecast_response = requests.get(forecast_url)

    current_data = current_response.json()
    forecast_data = forecast_response.json()

    return current_data, forecast_data

def get_icon_url(icon_code):
    return f"http://openweathermap.org/img/wn/{icon_code}@2x.png"

# --- Streamlit App ---
st.set_page_config(page_title="Real-Time Weather App", layout="centered")

st.title("🌎 Real-Time Weather App")

# 1. Create input for city names.
city = st.text_input("Enter a city name:", "")

# Allow unit toggle (C/F)
unit_toggle = st.radio("Select Units:", ("Celsius", "Fahrenheit"))
unit = "metric" if unit_toggle == "Celsius" else "imperial"
unit_symbol = "°C" if unit == "metric" else "°F"
speed_unit = "m/s" if unit == "metric" else "mph"

if st.button("Get Weather"):
    if not API_KEY or API_KEY == "YOUR_OPENWEATHERMAP_API_KEY":
        st.error("Please replace 'YOUR_OPENWEATHERMAP_API_KEY' with your actual OpenWeatherMap API key in the script.")
    elif city:
        current_data, forecast_data = get_weather_data(city, unit)

        if current_data["cod"] == 200:
            st.subheader(f"Current Weather in {current_data['name']}, {current_data['sys']['country']}")

            # 3. Show temp, humidity, sunrise/sunset.
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Temperature", f"{current_data['main']['temp']}{unit_symbol}")
                st.metric("Feels Like", f"{current_data['main']['feels_like']}{unit_symbol}")
            with col2:
                st.metric("Humidity", f"{current_data['main']['humidity']}%")
                st.metric("Wind Speed", f"{current_data['wind']['speed']} {speed_unit}")
            with col3:
                sunrise = datetime.fromtimestamp(current_data['sys']['sunrise']).strftime('%H:%M %p')
                sunset = datetime.fromtimestamp(current_data['sys']['sunset']).strftime('%H:%M %p')
                st.metric("Sunrise", sunrise)
                st.metric("Sunset", sunset)

            st.write(f"Description: **{current_data['weather'][0]['description'].capitalize()}**")

            # 5. Add dynamic icons (rainy, cloudy).
            icon_code = current_data['weather'][0]['icon']
            st.image(get_icon_url(icon_code), width=100)

            st.markdown("---")
            st.subheader("5-Day Weather Forecast")

            # 4. Add 5-day forecast chart.
            if forecast_data["cod"] == "200":
                forecast_list = []
                seen_dates = set()
                # Collect one forecast per day (first occurrence)
                for entry in forecast_data['list']:
                    dt_object = datetime.fromtimestamp(entry['dt'])
                    date_only = dt_object.date()
                    if date_only not in seen_dates:
                        forecast_list.append({
                            "Date": dt_object.strftime("%Y-%m-%d %H:%M"),
                            "Temperature": entry['main']['temp'],
                            "Description": entry['weather'][0]['description'].capitalize(),
                            "Icon": get_icon_url(entry['weather'][0]['icon'])
                        })
                        seen_dates.add(date_only)

                if forecast_list:
                    # Create a DataFrame for the chart
                    df_forecast = pd.DataFrame(forecast_list)
                    df_forecast["Date"] = pd.to_datetime(df_forecast["Date"])
                    df_forecast.set_index("Date", inplace=True)

                    st.line_chart(df_forecast["Temperature"])

                    st.write("Detailed 5-Day Forecast:")
                    for entry in forecast_list:
                        st.markdown(f"""
                        <div style="display: flex; align-items: center; margin-bottom: 10px; border: 1px solid #ddd; padding: 10px; border-radius: 5px;">
                            <img src="{entry['Icon']}" width="50" style="margin-right: 15px;">
                            <div>
                                <strong>{pd.to_datetime(entry['Date']).strftime('%A, %B %d')}</strong><br>
                                Temp: {entry['Temperature']}{unit_symbol}<br>
                                {entry['Description']}
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
                else:
                    st.warning("Could not retrieve daily forecast data.")


            else:
                st.error(f"Error fetching forecast data: {forecast_data.get('message', 'Unknown error')}")

        elif current_data["cod"] == "404":
            st.error("City not found. Please check the spelling.")
        else:
            st.error(f"Error fetching weather data: {current_data.get('message', 'Unknown error')}")
    else:
        st.warning("Please enter a city name.")

st.markdown("---")
st.markdown("Developed with ❤️ using Streamlit and OpenWeatherMap API.")
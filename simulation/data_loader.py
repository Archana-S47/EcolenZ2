import requests
import streamlit as st


# -------------------------------------------------
# WEATHER FETCH (Open-Meteo)
# -------------------------------------------------
@st.cache_data(ttl=600)
def fetch_weather(lat=10.0, lon=78.0):
    try:
        url = (
            "https://api.open-meteo.com/v1/forecast"
            f"?latitude={lat}&longitude={lon}"
            "&current=temperature_2m,relative_humidity_2m,precipitation"
        )

        res = requests.get(url, timeout=10).json()
        current = res["current"]

        return {
            "temperature": current["temperature_2m"],
            "humidity": current["relative_humidity_2m"],
            "precipitation": current["precipitation"],
        }

    except Exception as e:
        return fallback_weather()


# -------------------------------------------------
# AIR QUALITY FETCH
# -------------------------------------------------
@st.cache_data(ttl=600)
def fetch_air_quality(lat=10.0, lon=78.0):
    try:
        url = (
            "https://air-quality-api.open-meteo.com/v1/air-quality"
            f"?latitude={lat}&longitude={lon}&current=european_aqi"
        )

        res = requests.get(url, timeout=10).json()

        return {
            "aqi": res["current"]["european_aqi"]
        }

    except Exception:
        return {"aqi": 50}


# -------------------------------------------------
# FALLBACK
# -------------------------------------------------
def fallback_weather():
    return {
        "temperature": 30,
        "humidity": 60,
        "precipitation": 2,
    }


# -------------------------------------------------
# MASTER BASELINE
# -------------------------------------------------
def load_baseline(lat=10.0, lon=78.0):
    weather = fetch_weather(lat, lon)
    air = fetch_air_quality(lat, lon)

    baseline = {
        **weather,
        **air
    }

    return baseline
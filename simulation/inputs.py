import streamlit as st


def scenario_sliders():
    # -------------------------
    # CITY
    # -------------------------
    st.sidebar.markdown("---")
    st.sidebar.subheader("🌍 City Selection")

    cities = {
        "Global Demo": (10, 78),
        "Delhi": (28.6, 77.2),
        "Mumbai": (19.07, 72.87),
        "Bangalore": (12.97, 77.59),
        "New York": (40.7, -74),
        "London": (51.5, -0.1),
    }

    city = st.sidebar.selectbox(
        "Select City",
        list(cities.keys()),
        key="city_select"
    )

    lat, lon = cities[city]

    # -------------------------
    # SCENARIO
    # -------------------------
    st.sidebar.markdown("---")
    st.sidebar.subheader("⚙ Scenario Controls")

    green_cover = st.sidebar.slider(
        "🌳 Green Cover (%)",
        0, 100, 30,
        key="green"
    )

    rainfall_change = st.sidebar.slider(
        "🌧 Rainfall Change (%)",
        -30, 60, 0,
        key="rain"
    )

    temp_increase = st.sidebar.slider(
        "🌡 Temperature Increase (°C)",
        0.0, 5.0, 1.0,
        step=0.1,
        key="temp"
    )

    population_density = st.sidebar.slider(
        "🏙 Population Density Factor",
        1, 10, 5,
        key="pop"
    )

    year = st.sidebar.slider(
        "📅 Projection Year",
        2025, 2050, 2030,
        key="year"
    )

    return city, lat, lon, green_cover, rainfall_change, temp_increase, population_density, year
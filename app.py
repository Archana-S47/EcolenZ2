import streamlit as st
from simulation.inputs import scenario_sliders
from simulation.data_loader import load_baseline
from simulation.engine import train_models, predict_risks, optimize_green, sensitivity_analysis
from simulation.actions import generate_actions
from simulation.narrator import generate_insight
import plotly.express as px
import pandas as pd

# -------------------------
# PAGE CONFIG
# -------------------------
st.set_page_config(
    page_title="EcolenZ",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------
# SIDEBAR
# -------------------------
st.sidebar.title("🌍 EcolenZ")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Map View", "Analytics", "Reports"]
)

# GLOBAL SCENARIO (only once)
city, lat, lon, green, rain, temp, pop, year = scenario_sliders()

# =========================
# DASHBOARD
# =========================
if page == "Dashboard":
    st.title("📊 Dashboard")

    st.write("### Current Scenario")
    st.write(
        {
            "City": city,
            "Green Cover": green,
            "Rainfall Change": rain,
            "Temperature Increase": temp,
            "Population Density": pop,
            "Projection Year": year
        }
    )

    # Baseline
    baseline = load_baseline(lat, lon)
    st.write("### Baseline Environment")
    st.json(baseline)

    # Model
    models = train_models()

    # Projection
    years_ahead = year - 2025
    temp_proj = temp + years_ahead * 0.03
    rain_proj = rain + years_ahead * 0.2
    pop_proj = pop + years_ahead * 0.05

    # Prediction
    flood, heat, air, resilience = predict_risks(
        models,
        green,
        rain_proj,
        temp_proj,
        pop_proj,
        baseline["humidity"]
    )

    # Metrics
    st.write("### Predicted Risks")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Flood Risk", round(flood, 1))
    c2.metric("Heat Risk", round(heat, 1))
    c3.metric("Air Risk", round(air, 1))
    c4.metric("Resilience Score", round(resilience, 1))

    # Charts
    risk_df = pd.DataFrame({"Risk": ["Flood", "Heat", "Air"], "Score": [flood, heat, air]})
    st.plotly_chart(px.bar(risk_df, x="Risk", y="Score", title="Urban Risk Breakdown"), use_container_width=True)

    radar_df = pd.DataFrame(dict(r=[flood, heat, air], theta=["Flood", "Heat", "Air"]))
    st.plotly_chart(px.line_polar(radar_df, r="r", theta="theta", line_close=True, title="Risk Radar"), use_container_width=True)

    gauge = px.pie(values=[resilience, 100-resilience], names=["Resilience", "Risk"], hole=0.7, title="Resilience Gauge")
    st.plotly_chart(gauge, use_container_width=True)

    # Actions
    st.write("### Recommended Actions")
    for a in generate_actions(flood, heat, air):
        st.info(a)

    # Optimizer
    best_g, best_res = optimize_green(models, baseline, rain_proj, temp_proj, pop_proj)
    st.write("### 💡 Intervention Optimization")
    st.success(f"Optimal green cover ≈ {round(best_g,1)}% → Resilience {round(best_res,1)}")

    # Narrator
    insight = generate_insight(city, flood, heat, air, year, best_g)
    st.write("### 🧠 AI Urban Insight")
    st.info(insight)

    # -------------------------
    # SCENARIO MANAGER (FIXED)
    # -------------------------
    st.write("### 💾 Scenario Manager")

    if "scenarios" not in st.session_state:
        st.session_state.scenarios = []

    scenario_name = st.text_input("Scenario name")

    if st.button("Save Scenario"):
        st.session_state.scenarios.append({
            "name": scenario_name if scenario_name else f"Scenario {len(st.session_state.scenarios)+1}",
            "city": city,
            "resilience": round(resilience,1),
            "flood": round(flood,1),
            "heat": round(heat,1),
            "air": round(air,1),
            "green": round(green,1),
            "year": year
        })

    # Display scenarios
    for s in st.session_state.scenarios:
        st.success(
            f"{s['name']} | {s['city']} | Resilience {s['resilience']} "
            f"(Flood {s['flood']} Heat {s['heat']} Air {s['air']})"
        )

# =========================
# MAP VIEW
# =========================
elif page == "Map View":
    st.title("🗺 Urban Risk Map")

    baseline = load_baseline(lat, lon)
    models = train_models()

    years_ahead = year - 2025
    temp_proj = temp + years_ahead * 0.03
    rain_proj = rain + years_ahead * 0.2
    pop_proj = pop + years_ahead * 0.05

    flood, heat, air, resilience = predict_risks(
        models,
        green,
        rain_proj,
        temp_proj,
        pop_proj,
        baseline["humidity"]
    )

    import folium
    from streamlit_folium import st_folium

    m = folium.Map(location=[lat, lon], zoom_start=6)

    zones = [
        ("Central Core", lat, lon, 1.2),
        ("Residential", lat+0.5, lon+0.5, 1.0),
        ("Green Belt", lat-0.5, lon-0.5, 0.7),
        ("Industrial", lat+0.3, lon-0.6, 1.3),
    ]

    for name, z_lat, z_lon, factor in zones:
        zone_risk = flood * factor

        color = "green"
        if zone_risk > 70:
            color = "red"
        elif zone_risk > 50:
            color = "orange"

        folium.CircleMarker(
            location=[z_lat, z_lon],
            radius=15,
            popup=f"{name} Risk: {round(zone_risk,1)}",
            color=color,
            fill=True,
            fill_opacity=0.7,
        ).add_to(m)

    st_folium(m, width=900)

# =========================
# ANALYTICS
# =========================
elif page == "Analytics":
    st.title("📈 Sensitivity Analysis")

    baseline = load_baseline(lat, lon)
    models = train_models()

    green_range, resilience_vals = sensitivity_analysis(
        models,
        baseline,
        green,
        rain,
        temp,
        pop
    )

    df = pd.DataFrame({"Green Cover": green_range, "Resilience": resilience_vals})

    st.plotly_chart(px.line(df, x="Green Cover", y="Resilience", title="Resilience vs Green Cover"), use_container_width=True)

    st.info("This shows how increasing green infrastructure improves resilience.")

# =========================
# REPORTS
# =========================
elif page == "Reports":
    st.title("📄 Reports")
    st.write("Reports coming")
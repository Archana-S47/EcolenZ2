# 🌍 EcolenZ: Urban Resilience Simulator

EcolenZ is an interactive urban planning and resilience simulation platform. It empowers city planners, environmentalists, and policymakers to visualize, predict, and optimize urban environments against climate-related risks such as flooding, extreme heat, and air pollution.

Using synthetic data modeling and linear regression, EcolenZ provides a data-driven approach to understanding how interventions like increasing green cover can mitigate risks and improve a city's overall resilience score.

## 🚀 Features

- **Interactive Dashboard:** Real-time risk prediction based on user-defined scenarios (Green Cover, Rainfall, Temperature, Population).
- **Risk Visualization:** Comprehensive charts including Risk Radars, Urban Risk Breakdowns, and Resilience Gauges powered by Plotly.
- **Scenario Manager:** Save and compare multiple urban planning scenarios to track progress and evaluate different strategies.
- **Spatial Analysis (Map View):** Visualize risk distribution across different urban zones (Central, Residential, Green Belt, Industrial) using Folium maps.
- **Sensitivity Analysis:** Analyze the correlation between green infrastructure and urban resilience to identify the most impactful interventions.
- **AI Urban Insight:** Automated narrative generation providing actionable insights and recommendations based on current simulation data.
- **Intervention Optimization:** Automatically calculates the optimal green cover percentage required to achieve maximum resilience for a given scenario.

## 🛠️ Tech Stack

- **Frontend:** [Streamlit](https://streamlit.io/)
- **Visualizations:** [Plotly](https://plotly.com/), [Folium](https://python-visualization.github.io/folium/)
- **Machine Learning:** [Scikit-learn](https://scikit-learn.org/) (Linear Regression)
- **Data Processing:** [Pandas](https://pandas.pydata.org/), [NumPy](https://numpy.org/)
- **Language:** Python 3.x

## 📂 Project Structure

```text
EcolenZ/
├── app.py                # Main Streamlit application entry point
├── requirements.txt      # Project dependencies
├── simulation/           # Core simulation logic
│   ├── engine.py         # ML models, risk prediction, and optimization
│   ├── actions.py        # Logic for generating recommended actions
│   ├── data_loader.py    # Baseline data management
│   ├── inputs.py         # Sidebar scenario sliders and inputs
│   └── narrator.py       # AI-driven insight generation
├── components/           # Reusable UI components
├── data/                 # Static data assets
└── utils/                # General utility functions
```

## ⚙️ Setup and Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd EcolenZ
   ```

2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application:**
   ```bash
   streamlit run app.py
   ```

## 📖 How to Use

1. **Adjust Scenarios:** Use the sidebar sliders to set the city parameters (Temperature increase, Rainfall change, Green cover, etc.).
2. **Explore Dashboard:** View the predicted risks and resilience scores. Check the "AI Urban Insight" for a summary of the current state.
3. **Optimize:** Look at the "Intervention Optimization" section to see the ideal green cover for your current climate projections.
4. **Compare:** Save your scenario in the "Scenario Manager" and try a different configuration to see how the metrics change.
5. **Analyze:** Switch to "Map View" to see spatial risks or "Analytics" for deep-dive sensitivity charts.

---
*Developed to bridge the gap between urban data and actionable climate resilience strategies.*

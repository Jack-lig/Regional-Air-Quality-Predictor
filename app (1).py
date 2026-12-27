import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Regional AQI Predictor", page_icon="🌍")

@st.cache_resource
def load_model():
    return joblib.load("aqi_rf_model.pkl")

model = load_model()

def set_weather_background(pm25_val=None):
    if pm25_val is None:
        bg_url = "https://unsplash.com"
    elif pm25_val <= 35:
        # Good Weather: Clear blue sky
        bg_url = "https://unsplash.com"
    elif pm25_val <= 75:
        # Moderate Weather: Light clouds / haze
        bg_url = "https://unsplash.com"
    else:
        # Hazardous Weather: Heavy smog
        bg_url = "https://unsplash.com"

    css = f"""
    <style>
    .stApp {{
        background-image: linear-gradient(rgba(15, 17, 22, 0.72), rgba(15, 17, 22, 0.82)), url("{bg_url}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

set_weather_background(None)

st.title("🌍 Regional Air Quality (PM2.5) Predictor")
st.write("Adjust the weather values below to forecast particulate matter (PM2.5) pollution levels.")

col1, col2 = st.columns(2)
with col1:
    temp = st.number_input("Temperature (°C)", 10.0, 38.0, 32.0)
    humidity = st.number_input("Humidity (%)", 20.0, 95.0, 80.0)
with col2:
    wind_speed = st.number_input("Wind Speed (km/h)", 0.5, 25.0, 2.0)
    pressure = st.number_input("Pressure (hPa)", 995.0, 1030.0, 1005.0)

if st.button("Predict Air Quality", type="primary"):
    input_data = pd.DataFrame(
        [[temp, humidity, wind_speed, pressure]],
        columns=['Temperature_C', 'Humidity_Pct', 'Wind_Speed_kmh', 'Pressure_hPa']
    )
    prediction = model.predict(input_data)[0]
    set_weather_background(prediction)

    st.divider()
    st.metric(label="Predicted PM2.5 Level", value=f"{prediction:.1f} µg/m³")

    if prediction <= 35:
        st.success("**Good Weather & Air Quality (0 – 35 µg/m³):** Clean air with minimal risk.")
    elif prediction <= 75:
        st.warning("**Moderate / Mediate Air Quality (35.1 – 75 µg/m³):** Acceptable air; sensitive groups should limit heavy exertion.")
    else:
        st.error("**Hazardous / Severe Pollution (> 75 µg/m³):** High particulate trapping; limit prolonged outdoor exposure.")

st.divider()
st.subheader("📊 PM2.5 Air Quality Reference Ranges")
st.markdown("""

| Category | PM2.5 Range (µg/m³) | Environmental & Health Impact |
| :--- | :--- | :--- |
| 🟢 **Good Weather** | `0.0 – 35.0` | Clear visibility; healthy air for everyone. |
| 🟡 **Moderate (Mediate)** | `35.1 – 75.0` | Light haze; sensitive groups should reduce outdoor exertion. |
| 🔴 **Hazardous Weather** | `Above 75.0` | Dense smog/haze; high health risk for all populations. |
""")

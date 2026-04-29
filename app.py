


import streamlit as st
import joblib
import pandas as pd
import numpy as np
import time
import matplotlib.pyplot as plt

# ---------------------------
# PAGE CONFIG
# ---------------------------
st.set_page_config(page_title="Dynamic Pricing AI", layout="wide")

# ---------------------------
# CUSTOM UI STYLE (UNCHANGED)
# ---------------------------
st.markdown("""
<style>

/* MAIN BACKGROUND (SOFT GRADIENT - NO BLACK) */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #f5f7ff, #e6f0ff, #fdf2ff);
    color: #1a1a1a;
}

/* REMOVE DEFAULT WHITE BOX EFFECT */
.main {
    background: transparent;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #dbeafe, #f0f9ff);
}

/* TITLE STYLE */
h1 {
    background: linear-gradient(90deg, #ff6b6b, #4dabf7, #845ef7);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    text-align: center;
    font-size: 42px;
    font-weight: bold;
}

/* TEXT */
p, label {
    color: #1f2937;
    font-weight: 500;
}

/* INPUT BOX */
.stNumberInput input, .stSlider {
    background-color: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 8px;
}

/* BUTTON */
.stButton>button {
    background: linear-gradient(90deg, #ff6b6b, #4dabf7, #845ef7);
    color: white;
    font-weight: bold;
    border-radius: 12px;
    padding: 10px;
    width: 100%;
    border: none;
}

/* RESULT CARD */
.card {
    background: white;
    padding: 20px;
    border-radius: 15px;
    border-left: 5px solid #4dabf7;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.1);
    margin-top: 15px;
}

/* METRICS */
.metric {
    background: #ffffff;
    padding: 15px;
    border-radius: 12px;
    text-align: center;
    border: 1px solid #e5e7eb;
    box-shadow: 0px 2px 10px rgba(0,0,0,0.05);
}

</style>
""", unsafe_allow_html=True)

# ---------------------------
# LOAD MODEL + DATA (FIXED FOR YOUR FOLDER)
# ---------------------------
@st.cache_resource
def load_model():
    model = joblib.load("pricing_model.pkl")
    feature_columns = joblib.load("feature_columns.pkl")
    return model, feature_columns

@st.cache_data
def load_data():
    return pd.read_csv("dynamic_pricing.csv")

model, feature_columns = load_model()
df = load_data()

# ---------------------------
# TITLE
# ---------------------------
st.title("🚗 Dynamic Pricing AI Engine")
st.write("Dynamic Pricing AI Engine")

# ---------------------------
# INPUT UI (UNCHANGED)
# ---------------------------
col1, col2 = st.columns(2)

with col1:
    riders = st.number_input("🚕 Riders", 1, 200, 50)
    drivers = st.number_input("🚗 Drivers", 1, 200, 30)
    past_rides = st.number_input("📊 Past Rides", 0, 100, 10)

with col2:
    rating = st.slider("⭐ Rating", 1.0, 5.0, 4.0)
    duration = st.slider("⏱ Duration", 10, 200, 60)

# ---------------------------
# FEATURE ENGINEERING
# ---------------------------
demand_supply_ratio = riders / (drivers + 1)
driver_shortage = riders - drivers
customer_value = past_rides * rating
ride_complexity = duration

# ---------------------------
# INPUT FRAME (SAFE FIX)
# ---------------------------
input_data = pd.DataFrame(0, index=[0], columns=feature_columns)

feature_map = {
    "Number_of_Riders": riders,
    "Number_of_Drivers": drivers,
    "Number_of_Past_Rides": past_rides,
    "Average_Ratings": rating,
    "Expected_Ride_Duration": duration,
    "demand_supply_ratio": demand_supply_ratio,
    "driver_shortage": driver_shortage,
    "customer_value": customer_value,
    "ride_complexity": ride_complexity
}

for col in feature_columns:
    if col in feature_map:
        input_data[col] = feature_map[col]

# ---------------------------
# MULTIPLIER
# ---------------------------
def pricing_multiplier(riders, drivers):
    ratio = riders / (drivers + 1)

    if ratio > 1.5:
        return 1.5
    elif ratio > 1.0:
        return 1.2
    else:
        return 0.9

# ---------------------------
# BUTTON
# ---------------------------
if st.button("🚀 Predict Price"):

    progress = st.progress(0)
    status = st.empty()

    for i in range(100):
        time.sleep(0.01)
        progress.progress(i + 1)
        status.text(f"AI Processing... {i+1}%")

    base_price = model.predict(input_data)[0]
    final_price = base_price * pricing_multiplier(riders, drivers)

    progress.empty()
    status.empty()

    # ---------------------------
    # CATEGORY
    # ---------------------------
    if final_price < 200:
        category = "🟢 LOW PRICE"
        msg = "Normal demand, smooth availability"
    elif final_price < 500:
        category = "🟡 MEDIUM PRICE"
        msg = "Moderate demand detected"
    else:
        category = "🔴 SURGE PRICE"
        msg = "High demand + low driver availability"

    # ---------------------------
    # RESULT UI (UNCHANGED)
    # ---------------------------
    st.markdown(f"""
    <div class="card">
        <h2>💰 Final Pricing Result</h2>
        <h3>Base Price: ₹{base_price:.2f}</h3>
        <h1 style="color:#00ffd5;">₹{final_price:.2f}</h1>
        <h3>{category}</h3>
        <p>{msg}</p>
    </div>
    """, unsafe_allow_html=True)

    # ---------------------------
    # METRICS
    # ---------------------------
    col3, col4, col5 = st.columns(3)

    with col3:
        st.markdown(f"<div class='metric'>🚕 Demand Ratio<br>{demand_supply_ratio:.2f}</div>", unsafe_allow_html=True)

    with col4:
        st.markdown(f"<div class='metric'>⚠ Shortage<br>{driver_shortage}</div>", unsafe_allow_html=True)

    with col5:
        st.markdown(f"<div class='metric'>💎 Value<br>{customer_value:.2f}</div>", unsafe_allow_html=True)

    # ---------------------------
    # GRAPH
    # ---------------------------
    st.subheader("📊 Demand vs Supply Visualization")

    fig, ax = plt.subplots()
    ax.bar(["Riders", "Drivers"], [riders, drivers])
    ax.set_title("Demand vs Supply")
    ax.set_ylabel("Count")

    st.pyplot(fig)
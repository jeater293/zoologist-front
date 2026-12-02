import requests
import streamlit as st

"""
# Zoologist front
"""

island = st.selectbox("Island", ["Biscoe", "Dream", "Torgersen"])
bill_length_mm = st.number_input("Bill length (mm)", value=51.9)
bill_depth_mm = st.number_input("Bill depth (mm)", value=19.5)
flipper_length_mm = st.number_input("Flipper length (mm)", value=206.0)
body_mass_g = st.number_input("Body mass (g)", value=3950.0)
sex = st.selectbox("Sex", ["Male", "Female"])

# 1. URL
url = st.secrets["API_URL"] + "/predict"

# 2. Parameter
params = {
    "island": island,
    "bill_length_mm": bill_length_mm,
    "bill_depth_mm": bill_depth_mm,
    "flipper_length_mm": flipper_length_mm,
    "body_mass_g": body_mass_g,
    "sex": sex,
}

"""
## Prediction
"""

if st.button("Predict"):
    # 3. API aufrufen
    response = requests.get(url, params=params)

    if response.status_code == 200:
        # 4. Prediction aus dem JSON holen
        prediction = response.json()["prediction"]
        # Anzeige
        st.success(f"Predicted species: {prediction}")
    else:
        st.error(f"API error: {response.status_code}")

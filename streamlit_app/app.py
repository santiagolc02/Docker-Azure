import streamlit as st
import requests
import json
import os
from db import insert_prediction, get_predictions

# ============================
#   CONFIGURACIÓN DEL BACKEND
# ============================

# Esta variable viene del docker-compose:
# BACKEND_URL: http://backend_fake:8001/score
BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8001/score")

st.title("🛳 Titanic Predictor - Fake Backend + PostgreSQL (Docker Compose)")

st.subheader("Datos del pasajero")

pclass = st.selectbox("Clase", [1,2,3])
sex = st.selectbox("Sexo", ["male","female"])
age = st.number_input("Edad", 0,100,30)
sibsp = st.number_input("SibSp", 0,10)
parch = st.number_input("Parch", 0,10)
fare = st.number_input("Fare", 0.0,600.0,32.2)

if st.button("Predecir (Fake Backend)"):
    payload = {
        "data": [{
            "Pclass": pclass,
            "Sex": sex,
            "Age": age,
            "SibSp": sibsp,
            "Parch": parch,
            "Fare": fare
        }]
    }

    try:
        # 🔥 Petición al backend local (Fake)
        res = requests.post(BACKEND_URL, json=payload)

        if res.status_code == 200:
            result = res.json()
            st.success(result)

            # Guardar en PostgreSQL
            insert_prediction(
                passenger_data=json.dumps(payload),
                prediction=json.dumps(result)
            )
        else:
            st.error(f"Error desde backend: {res.status_code}")
            st.write(res.text)

    except Exception as e:
        st.error("Error de conexión al backend:")
        st.write(str(e))


# ============================
#   HISTORIAL
# ============================

st.subheader("📜 Historial de predicciones")

rows = get_predictions()

if rows:
    for r in rows:
        st.write("-----")
        st.write(f"ID: {r.id}")
        st.write(f"Datos: {r.passenger_data}")
        st.write(f"Predicción: {r.prediction}")
        st.write(f"Fecha: {r.timestamp}")
else:
    st.info("No hay registros aún.")

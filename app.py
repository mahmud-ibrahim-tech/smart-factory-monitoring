import streamlit as st
import pandas as pd
from main import read_sensors, check_temperature

st.set_page_config(
    page_title="Smart Factory Monitoring",
    page_icon="⚙️",
    layout="wide"
)

st.title("⚙️ Smart Factory Monitoring")
st.caption("Industrielle Maschinenüberwachung – Simulation")

automatic = st.sidebar.toggle(
    "Automatische Überwachung"
)

st.sidebar.info(
    "Simulationsgrenzen:\n\n"
    "Normal: unter 70 °C\n\n"
    "Warnung: ab 70 °C\n\n"
    "Kritisch: ab 90 °C"
)

if "history" not in st.session_state:
    st.session_state.history = [read_sensors()]

@st.fragment(run_every=2 if automatic else None)
def dashboard():

    refresh = st.button("Messwerte aktualisieren")

    if refresh or automatic:
        st.session_state.history.append(read_sensors())

    readings = st.session_state.history[-1]

    st.subheader("Maschinenstatus")

    columns = st.columns(4)

    for column, (machine, temperature) in zip(columns, readings.items()):

        with column:
            st.metric(machine, f"{temperature} °C")

            status = check_temperature(temperature)

            if status == "CRITICAL":
                st.error("Kritisch")
            elif status == "WARNING":
                st.warning("Warnung")
            else:
                st.success("Normal")

    df = pd.DataFrame(st.session_state.history)
    df.index.name = "Messung"

    st.divider()
    st.subheader("Temperaturverlauf")
    st.line_chart(df)

    st.subheader("Messdaten")
    st.dataframe(df.tail(10))

    st.download_button(
        "Messdaten als CSV herunterladen",
        df.to_csv().encode("utf-8"),
        file_name="sensor_data.csv",
        mime="text/csv"
    )

    st.caption(
        "Lernprojekt mit simulierten Sensordaten. "
        "Keine industrielle Sicherheitssteuerung."
    )

dashboard()
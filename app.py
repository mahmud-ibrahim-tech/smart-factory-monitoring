import streamlit as st
import pandas as pd
from main import read_sensors, check_temperature

st.set_page_config(
    page_title="Smart Factory Monitoring",
    page_icon="⚙️",
    layout="wide"
)

# Shared Mahmud Ibrahim identity; the simulation stays independent.
from pathlib import Path
st.sidebar.image(str(Path(__file__).with_name("mi-lab-logo.webp")), width=100)
st.sidebar.caption("Mahmud Ibrahim · Lernstation 03")
st.sidebar.markdown("[← Mahmud Ibrahim · Portfolio](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/)")
with st.sidebar.expander("Weitere Stationen / Other stations"):
    st.markdown("[Robotics](https://mahmud-robotic-arm.streamlit.app/)\n\n[Automation](https://mahmud-industrial-automation.streamlit.app/)\n\n**Monitoring · aktuell / current**\n\n[Traffic](https://mahmud-smart-traffic.streamlit.app/)\n\n[Cybersecurity](https://mahmud-industrial-security.streamlit.app/)")
st.sidebar.markdown("[Datenschutz und Nutzung](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/privacy.html)")
st.sidebar.divider()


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
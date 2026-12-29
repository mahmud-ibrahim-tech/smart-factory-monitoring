<p align="center"><img src="https://raw.githubusercontent.com/mahmud-ibrahim-tech/mahmud-ibrahim-tech/main/docs/logo.webp" alt="Mahmud Ibrahim" width="72"></p>

# Smart Factory Monitoring

**Wie erkenne ich anhand von Messdaten, wann eine Maschine auffällig wird?**

Eine Lernsimulation für die Überwachung von vier industriellen Motoren, Temperaturverläufen und Warnzuständen.

[**Interaktive Demo öffnen**](https://mahmud-smart-factory.streamlit.app/) · [Tests & GitHub Actions](https://github.com/mahmud-ibrahim-tech/smart-factory-monitoring/actions) · [Technikportfolio](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/)

## Einblick in die Live-Demo

![Screenshot der tatsächlichen Lernsimulation](docs/preview.webp)

*Aufnahme der laufenden Lernanwendung im Dezember 2026, vor Aktualisierung des Logos. Alle Werte sind simuliert.*

[![Automatisierte Tests](https://github.com/mahmud-ibrahim-tech/smart-factory-monitoring/actions/workflows/portfolio-tests.yml/badge.svg)](https://github.com/mahmud-ibrahim-tech/smart-factory-monitoring/actions/workflows/portfolio-tests.yml)

## So funktioniert das Modell

```mermaid
flowchart LR
  A["Vier simulierte Motoren"] --> B["Temperaturdaten"]
  B --> C["Zustandsbewertung"]
  C --> D["Normal / Warnung / Kritisch"]
  B --> E["Verlaufsdiagramm"]
  E --> F["CSV-Export"]
```

*Vereinfachtes Funktionsmodell, keine industrielle Schaltungs- oder Sicherheitsdokumentation.*

## Selbst ausprobieren

Die Temperaturverläufe und Warnzustände der vier Motoren vergleichen. Messdaten exportieren und einen auffälligen Verlauf anhand der Zeitreihe erklären.

**Fragen zum Weiterlernen:** Was ist der Unterschied zwischen einem Messwert, einem Grenzwert und einem tatsächlichen Maschinenfehler?

---

## Technische Dokumentation

Ein Lernprojekt zur Simulation industrieller
Temperaturüberwachung mit Python und Streamlit.

## Funktionen

- Simulation von vier industriellen Motoren
- Automatische Aktualisierung der Sensordaten
- Temperaturbasierte Zustandsüberwachung
- Warnmeldungen bei kritischen Messwerten
- Grafische Darstellung des Temperaturverlaufs
- CSV-Export der Messdaten
- Automatisierte Funktionstests

## Technologien

- Python
- Streamlit
- Pandas
- Git und GitHub
- Unittest

## Installation

```bash
pip install -r requirements.txt
```

## Start

```bash
streamlit run app.py
```

## Tests

```bash
python -m unittest -v
```

## Hinweis

Dieses Projekt dient dem selbstständigen Lernen
im Bereich Mechatronik und Automatisierung.
Alle Sensordaten und Grenzwerte sind simuliert.

## Autor

Mahmud Ibrahim

## Mahmud Ibrahim — Engineering Portfolio

[Interactive Mahmud Ibrahim portfolio](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/) · [LinkedIn](https://www.linkedin.com/in/mahmud-ibrahim-tech/)

Explore all five independent learning simulations and interactive challenges in one place.

## Portfolio

[Weitere Lernprojekte / More learning projects](https://github.com/mahmud-ibrahim-tech)

## Online-Demo

[Streamlit-Anwendung öffnen](https://mahmud-smart-factory.streamlit.app) (Kostenloser Dienst; die Anwendung kann bei Inaktivität pausieren.)


## Herkunft, Rechte und Datenschutz

[Quellen- und Rechtehinweise](SOURCE_PROVENANCE.md) · [Drittanbieter-Lizenzen](THIRD_PARTY_NOTICES.md) · [Nutzungs- und Datenschutzhinweise](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/privacy.html). Lernprojekt mit KI-Unterstützung; keine industrielle Zertifizierung oder geschäftliche Zugehörigkeit.

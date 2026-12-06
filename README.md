# 🌍 EnviroSense

### Smart IoT Environmental Monitoring & Data Analytics System

\<p align="center">   \<strong>Turning Sensor Data into Environmental Insights.\</strong> \</p>

\<p align="center">   Python • MQTT • Pandas • SQLite • Streamlit • Plotly \</p>

---

## 🚀 About the Project

**EnviroSense** is a Python-based IoT Environmental Monitoring and Data Analytics System designed to collect, process, store and visualize environmental sensor readings.

The system monitors temperature and humidity values using simulated sensor data, transfers readings through MQTT communication, processes the incoming data using Python and Pandas, and stores the results in an SQLite database.

An interactive Streamlit dashboard presents sensor readings, historical trends and environmental analytics.

## ✨ Key Features

- 🌡️ Temperature monitoring
- 💧 Humidity monitoring
- 📡 MQTT-based sensor communication
- 🔄 Automated data collection and processing
- 🧹 Data cleaning and validation using Pandas
- 🗄️ SQLite database integration
- 📊 Interactive environmental trend charts
- 🎯 Temperature and humidity gauge visualizations
- 🚨 Sensor status indicators
- 📥 CSV report export
- 🔁 Automatic dashboard refresh

## 🏗️ System Architecture

```text
      Sensor Simulation
             |
             v
       MQTT Publisher
             |
             v
        MQTT Broker
             |
             v
      MQTT Subscriber
             |
             v
      Python + Pandas
         ETL Process
             |
             v
       SQLite Database
             |
             v
     Streamlit Dashboard
             |
             v
   Environmental Analytics
```

## 🛠️ Technology Stack

| Technology | Purpose                          |
| ---------- | -------------------------------- |
| Python     | Core programming and processing  |
| Paho MQTT  | MQTT communication               |
| MQTT       | Sensor data transmission         |
| JSON       | Data exchange format             |
| Pandas     | Data cleaning and transformation |
| SQLite     | Database storage                 |
| Streamlit  | Interactive dashboard            |
| Plotly     | Interactive charts and gauges    |

## 📂 Project Structure

```text
IoT_Environmental_Monitoring/
│
├── dashboard.py
├── integrated_iot.py
├── mqtt_publisher.py
├── mqtt_subscriber.py
├── etl_pipeline.py
├── iot_etl.py
├── main.py
├── check_database.py
├── integrated_iot.db
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/durgaganesan3-glitch/EnviroSense-IoT-Monitoring.git
```

### 2. Navigate to the project folder

```bash
cd EnviroSense-IoT-Monitoring
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```bash
.venv\Scripts\Activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## ▶️ Running the Project

Run the following programs in separate terminals.

**Terminal 1 – Start the MQTT subscriber and ETL pipeline**

```bash
python integrated_iot.py
```

**Terminal 2 – Start the sensor data publisher**

```bash
python mqtt_publisher.py
```

**Terminal 3 – Launch the dashboard**

```bash
streamlit run dashboard.py
```

Open the local dashboard:

```text
http://localhost:8501
```

## 📊 Dashboard Modules

1. **Overview:** Current temperature, humidity, sensor status and reading count.
2. **Analytics:** Interactive gauges and statistical summaries.
3. **Sensor History:** Stored sensor readings and CSV export.
4. **About Project:** Project architecture and technology information.

## 🔮 Future Enhancements

- Integration with physical IoT sensors such as ESP32.
- Cloud-based database storage.
- Live remote monitoring.
- Advanced environmental anomaly detection.
- Automated notifications for abnormal readings.
- Machine learning-based environmental predictions.

## 🎯 Project Objective

To demonstrate how IoT communication, Python-based ETL processing, database management and interactive data visualization can work together in an environmental monitoring application.

---

\<p align="center">
&#x20; \<strong>ENVIROSENSE\</strong>\<br/>
&#x20; Smart Monitoring. Meaningful Insights.
\</p>

\<p align="center">
&#x20; Built with ❤️ using Python
\</p>

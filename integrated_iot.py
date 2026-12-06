
import json
import sqlite3
from datetime import datetime

import pandas as pd
import paho.mqtt.client as mqtt

# MQTT configuration
BROKER = "test.mosquitto.org"
PORT = 1883
TOPIC = "iot/environmental_monitoring/durga_test_2026"

# Database configuration
DB_NAME = "integrated_iot.db"


# Create database table
def create_database():
    connection = sqlite3.connect(DB_NAME)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS sensor_readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            temperature REAL,
            humidity REAL,
            status TEXT,
            timestamp TEXT
        )
    """)

    connection.commit()
    connection.close()


# Transform and store sensor data
def process_sensor_data(data):

    df = pd.DataFrame([data])

    df = df.dropna()

    df["status"] = df.apply(
        lambda row: "Normal"
        if 0 <= row["temperature"] <= 40
        and 0 <= row["humidity"] <= 100
        else "Check Reading",
        axis=1
    )

    connection = sqlite3.connect(DB_NAME)

    df.to_sql(
        "sensor_readings",
        connection,
        if_exists="append",
        index=False
    )

    connection.close()

    print("Data saved successfully!")
    print(df)


# MQTT message receiver
def on_message(client, userdata, message):

    received_data = json.loads(message.payload.decode())

    received_data["timestamp"] = datetime.now().isoformat()

    print("\nReceived:", received_data)

    process_sensor_data(received_data)


# Start MQTT subscriber
create_database()

client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2
)

client.on_message = on_message

client.connect(BROKER, PORT, 60)

client.subscribe(TOPIC)

print("Waiting for sensor data...")

client.loop_forever()

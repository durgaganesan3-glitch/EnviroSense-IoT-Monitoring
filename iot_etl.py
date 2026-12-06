
import random
import time
import sqlite3
import pandas as pd
from datetime import datetime


# STEP 1: EXTRACT
def extract_sensor_data():

    data = {
        "temperature": round(random.uniform(20, 40), 2),
        "humidity": round(random.uniform(40, 90), 2),
        "timestamp": datetime.now().isoformat()
    }

    print("\nExtracted Sensor Data:")
    print(data)

    return data


# STEP 2: TRANSFORM
def transform_data(data):

    df = pd.DataFrame([data])

    # Validate sensor readings
    df = df[
        (df["temperature"] >= 0) &
        (df["temperature"] <= 60) &
        (df["humidity"] >= 0) &
        (df["humidity"] <= 100)
    ]

    if df.empty:
        print("Invalid sensor reading!")
        return None

    # Classify temperature
    df["status"] = df["temperature"].apply(
        lambda x: "High" if x > 30 else "Normal"
    )

    return df


# STEP 3: LOAD

def load_data(df):

    connection = sqlite3.connect("iot_data.db")

    try:
        df.to_sql(
            "sensor_readings",
            connection,
            if_exists="append",
            index=False
        )

        print("Data successfully saved!")

    except Exception as e:
        print("Database error:", e)

    finally:
        connection.close()



# MAIN EXECUTION
while True:

    sensor_data = extract_sensor_data()

    transformed_data = transform_data(sensor_data)

    if transformed_data is not None:
        load_data(transformed_data)

    time.sleep(3)

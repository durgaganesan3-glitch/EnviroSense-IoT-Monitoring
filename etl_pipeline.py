
import pandas as pd
import sqlite3

# STEP 1: EXTRACT
# Sample IoT sensor data

data = {
    "temperature": [28, 32, 35, 25, None],
    "humidity": [60, 75, 80, 55, 50]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)


# STEP 2: TRANSFORM
# Remove missing values

df = df.dropna()

# Validate sensor readings

df = df[
    (df["temperature"] >= 0) &
    (df["temperature"] <= 60) &
    (df["humidity"] >= 0) &
    (df["humidity"] <= 100)
]

# Add temperature status

df["status"] = df["temperature"].apply(
    lambda x: "High" if x > 30 else "Normal"
)

print("\nTransformed Data:")
print(df)


# STEP 3: LOAD
# Store data in SQLite database

connection = sqlite3.connect("iot_data.db")

df.to_sql(
    "sensor_readings",
    connection,
    if_exists="append",
    index=False
)

print("\nData successfully loaded into database!")

connection.close()


import sqlite3
import pandas as pd

# Connect to the integrated database
connection = sqlite3.connect("integrated_iot.db")

# Read stored sensor records
df = pd.read_sql_query(
    "SELECT * FROM sensor_readings ORDER BY id DESC",
    connection
)

print("IoT Sensor Database Records:")
print(df)

print("\nTotal records:", len(df))

connection.close()

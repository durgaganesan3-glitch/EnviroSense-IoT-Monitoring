
import random
import time
from datetime import datetime

# Simulate IoT sensor readings

while True:

    temperature = round(random.uniform(20, 40), 2)
    humidity = round(random.uniform(40, 90), 2)

    sensor_data = {
        "temperature": temperature,
        "humidity": humidity,
        "timestamp": datetime.now()
    }

    print(sensor_data)

    time.sleep(3)

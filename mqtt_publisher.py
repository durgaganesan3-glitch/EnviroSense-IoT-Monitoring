
import paho.mqtt.client as mqtt
import json
import random
import time

# MQTT broker configuration
broker = "test.mosquitto.org"
port = 1883
topic = "iot/environmental_monitoring/durga_test_2026"

# Create MQTT client
client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2
)

# Connect to broker
client.connect(broker, port, 60)

client.loop_start()

try:
    while True:

        data = {
            "temperature": round(random.uniform(20, 40), 2),
            "humidity": round(random.uniform(40, 90), 2)
        }

        message = json.dumps(data)

        client.publish(topic, message)

        print("Published:", message)

        time.sleep(3)

except KeyboardInterrupt:
    print("Publisher stopped")

finally:
    client.loop_stop()
    client.disconnect()

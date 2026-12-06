
import paho.mqtt.client as mqtt

broker = "test.mosquitto.org"
port = 1883
topic = "durga/iot/room1"

def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("Connected to MQTT broker!")
        client.subscribe(topic)
    else:
        print("Connection failed:", reason_code)


def on_message(client, userdata, message):

    data = message.payload.decode()

    print("Received Topic:", message.topic)
    print("Received Sensor Data:", data)


client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2
)

client.on_connect = on_connect
client.on_message = on_message

client.connect(broker, port, 60)

print("Waiting for sensor data...")

client.loop_forever()

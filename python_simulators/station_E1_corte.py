# python_simulators/station_E1_corte.py
import json, time, random
import paho.mqtt.client as mqtt

BROKER="localhost"; TOPIC="textile/e1/cut"

client = mqtt.Client(client_id="E1_corte")
client.connect(BROKER, 1883, 60)

def sample():
    return {
        "station": "E1",
        "ts": int(time.time()*1000),
        "temp_head": round(random.uniform(35.0, 55.0), 2),     # °C
        "vibration": round(random.uniform(0.2, 2.5), 2),       # mm/s
        "optical_align_ok": random.choices([1,0], weights=[0.95,0.05])[0],
        "status": random.choices(["RUN","IDLE","FAULT"], [0.85,0.10,0.05])[0]
    }

print("E1 publicando en", TOPIC)
while True:
    payload = json.dumps(sample())
    client.publish(TOPIC, payload, qos=0, retain=False)
    time.sleep(2)

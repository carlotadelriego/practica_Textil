# python_simulators/station_E4_empaquetado.py
import json, time, random
import paho.mqtt.client as mqtt

BROKER="localhost"; TOPIC="textile/e4/pack"

client = mqtt.Client(client_id="E4_empaquetado")
client.connect(BROKER, 1883, 60)

OPS = ["cfernandez","lrodriguez","mgarcia","aperez"]
LOTS = ["L2025-001","L2025-002","L2025-003"]

def sample():
    pkg = random.randint(0,2)  # a veces no hay paquete en este ciclo
    return {
        "station":"E4",
        "ts": int(time.time()*1000),
        "packages_increment": pkg,
        "weight_kg": round(random.uniform(0.35, 1.2), 3) if pkg>0 else None,
        "lot": random.choice(LOTS),
        "operator": random.choice(OPS),
        "qr_read": random.choices([1,0], weights=[0.98,0.02])[0]
    }

print("E4 publicando en", TOPIC)
while True:
    client.publish(TOPIC, json.dumps(sample()))
    time.sleep(3)

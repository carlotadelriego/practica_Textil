# python_simulators/station_E3_inspeccion.py
import json, time, random
import paho.mqtt.client as mqtt

BROKER="localhost"; TOPIC="textile/inspection/defects"

client = mqtt.Client(client_id="E3_inspeccion")
client.connect(BROKER, 1883, 60)

DEFECT_TYPES = ["stain","stitch_skip","tear","misalignment"]

def sample():
    pieces = random.randint(5, 12)
    defects = sum(1 for _ in range(pieces) if random.random() < 0.06)
    defect_list = []
    for _ in range(defects):
        defect_list.append({
            "type": random.choice(DEFECT_TYPES),
            "severity": random.choice(["low","med","high"])
        })
    defect_ratio = defects / pieces if pieces else 0.0
    return {
        "station": "E3",
        "ts": int(time.time()*1000),
        "pieces_inspected": pieces,
        "defects": defects,
        "defect_ratio": round(defect_ratio,4),
        "defect_list": defect_list
    }

print("E3 publicando en", TOPIC)
while True:
    client.publish(TOPIC, json.dumps(sample()))
    time.sleep(4)

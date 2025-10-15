# python_simulators/station_E2_costura.py
import json, time, random
import paho.mqtt.client as mqtt

BROKER="localhost"; TOPIC="textile/e2/sew"

client = mqtt.Client(client_id="E2_costura")
client.connect(BROKER, 1883, 60)

pieces_total = 0

def sample():
    global pieces_total
    pcs = random.randint(0, 3)
    pieces_total += pcs
    return {
        "station": "E2",
        "ts": int(time.time()*1000),
        "pieces_increment": pcs,
        "pieces_total": pieces_total,
        "cycle_time_s": round(random.uniform(3.0, 5.5), 2),
        "thread_break": random.choices([0,1], weights=[0.97,0.03])[0],
        "status": "RUN" if pcs>0 else "IDLE"
    }

print("E2 publicando en", TOPIC)
while True:
    client.publish(TOPIC, json.dumps(sample()))
    time.sleep(3)

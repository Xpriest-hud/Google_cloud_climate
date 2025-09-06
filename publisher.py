#!/usr/bin/env python3
"""publisher.py
Simulates climate sensors and publishes JSON messages to Google Pub/Sub.
"""
import json
import random
import time
from datetime import datetime
from google.cloud import pubsub_v1

try:
    from config import PROJECT_ID, PUBSUB_TOPIC, PUBLISH_INTERVAL_SECONDS
except Exception:
    PROJECT_ID = "qwiklabs-gcp-01-35b95e1f12ed"
    PUBSUB_TOPIC = "climate-topic"
    PUBLISH_INTERVAL_SECONDS = 3

publisher = pubsub_v1.PublisherClient()
topic_path = publisher.topic_path(PROJECT_ID, PUBSUB_TOPIC)

def generate_reading(sensor_id: str = "sensor-001"):
    payload = {
        "sensor_id": sensor_id,
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "temperature": round(random.uniform(20.0, 35.0), 2),
        "humidity": round(random.uniform(30.0, 90.0), 2),
        "co2": round(random.uniform(350.0, 600.0), 2)
    }
    return payload

def publish_forever(sensor_id: str = "sensor-001"):
    print(f"Publishing to {topic_path} (project: {PROJECT_ID})...")
    while True:
        data = generate_reading(sensor_id)
        data_bytes = json.dumps(data).encode("utf-8")
        future = publisher.publish(topic_path, data_bytes)
        try:
            message_id = future.result(timeout=10)
            print(f"Published message_id={message_id} payload={data}")
        except Exception as e:
            print("Publish error:", e)
        time.sleep(PUBLISH_INTERVAL_SECONDS)

if __name__ == '__main__':
    publish_forever()
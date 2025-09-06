#!/usr/bin/env python3
"""subscriber.py
Subscribes to Pub/Sub messages and writes them to BigQuery.
"""
import base64
import json
from datetime import datetime
from google.cloud import pubsub_v1, bigquery

try:
    from config import PROJECT_ID, PUBSUB_SUBSCRIPTION, BQ_DATASET, BQ_TABLE
except Exception:
    PROJECT_ID = "qwiklabs-gcp-01-35b95e1f12ed"
    PUBSUB_SUBSCRIPTION = "climate-sub"
    BQ_DATASET = "climate_data"
    BQ_TABLE = "sensor_readings"

subscription_path = pubsub_v1.SubscriberClient().subscription_path(PROJECT_ID, PUBSUB_SUBSCRIPTION)
bq_client = bigquery.Client(project=PROJECT_ID)
table_id = f"{PROJECT_ID}.{BQ_DATASET}.{BQ_TABLE}"

def process_message(message):
    try:
        payload = json.loads(message.data.decode('utf-8'))
    except Exception:
        # message might be base64-encoded depending on environment
        payload = json.loads(base64.b64decode(message.data).decode('utf-8'))

    row = {
        'sensor_id': payload.get('sensor_id'),
        'timestamp': payload.get('timestamp') or datetime.utcnow().isoformat() + 'Z',
        'temperature': float(payload.get('temperature')),
        'humidity': float(payload.get('humidity')),
        'co2': float(payload.get('co2'))
    }

    # Insert row as JSON into BigQuery
    errors = bq_client.insert_rows_json(table_id, [row])
    if errors:
        print('BigQuery insert errors:', errors)
        # Do not ack on error to allow retry (or ack depending on your design)
    else:
        print('Inserted row into BigQuery:', row)
        message.ack()

def callback(message):
    process_message(message)

def subscribe_forever():
    subscriber = pubsub_v1.SubscriberClient()
    streaming_pull = subscriber.subscribe(subscription_path, callback=callback)
    print(f"Listening for messages on {subscription_path}...")
    try:
        streaming_pull.result()
    except KeyboardInterrupt:
        streaming_pull.cancel()
        print("Subscriber stopped.")

if __name__ == '__main__':
    subscribe_forever()
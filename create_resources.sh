#!/usr/bin/env bash
# Usage: bash create_resources.sh YOUR_PROJECT_ID
set -euo pipefail
PROJECT_ID=${1:-$(gcloud config get-value project)}

echo "Using project: $PROJECT_ID"

# Enable APIs
gcloud services enable pubsub.googleapis.com bigquery.googleapis.com

# Create Pub/Sub topic and subscription (idempotent)
gcloud pubsub topics create climate-topic || true
gcloud pubsub subscriptions create climate-sub --topic=climate-topic || true

# Create BigQuery dataset and table
bq --location=US mk --dataset ${PROJECT_ID}:climate_data || true
bq mk --table ${PROJECT_ID}:climate_data.sensor_readings   sensor_id:STRING,timestamp:TIMESTAMP,temperature:FLOAT,humidity:FLOAT,co2:FLOAT || true

echo "Resources created (or already existed)."

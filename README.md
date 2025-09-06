# Secure Climate Sensor Data System (GCP)

This repository contains the demo code for the **Secure Climate Sensor Data System** built on Google Cloud Platform (Pub/Sub → Subscriber → BigQuery). The project simulates climate sensors that publish temperature, humidity and CO₂ readings, then stores them in BigQuery for analysis.

**Important:** Do **not** commit any service account keys or secrets to GitHub. Use Google Cloud's Application Default Credentials (ADC) or service account keys kept outside the repo.

## Repository structure

```
secure-climate-sensor-repo/
├─ publisher.py
├─ subscriber.py
├─ config.py.example
├─ create_resources.sh
├─ requirements.txt
├─ .gitignore
└─ README.md
```

## Prerequisites

- A Google Cloud Project (example: `qwiklabs-gcp-01-35b95e1f12ed`)
- `gcloud` CLI and `bq` CLI installed (Cloud Shell already has these)
- Python 3.10+ and pip
- Pub/Sub API and BigQuery API enabled in the project

## Quick setup (Cloud Shell)

1. Configure project:
```bash
gcloud config set project YOUR_PROJECT_ID
```

2. Create resources (or run `create_resources.sh`):
```bash
bash create_resources.sh YOUR_PROJECT_ID
```

3. Install Python packages:
```bash
pip3 install --user -r requirements.txt
```

4. Copy config template and edit:
```bash
cp config.py.example config.py
# open config.py and set PROJECT_ID and other variables as needed
```

5. Run the publisher and subscriber in two Cloud Shell tabs:
```bash
python3 publisher.py
python3 subscriber.py
```

6. In BigQuery check the dataset `climate_data` and table `sensor_readings` for new rows.

## Files overview

- `publisher.py` – Simulates sensors and publishes messages to a Pub/Sub topic.
- `subscriber.py` – Subscribes to the Pub/Sub topic and writes messages to BigQuery.
- `create_resources.sh` – Shell script to create the Pub/Sub topic/subscription and BigQuery dataset/table.
- `config.py.example` – Example configuration file; copy to `config.py` and update.
- `requirements.txt` – Python dependencies.

## License


# SENTINEL SOC
# Developer Justin Gordon
# Version 0.4.0
# Module: Splunk Data Export

import json
from pathlib import Path
from Incident_management import load_incidents

EXPORT_FILE = Path(__file__).resolve().parent / "sentinel_events.jsonl"


def export_incidents():
    incidents = load_incidents()

    with EXPORT_FILE.open("w", encoding="utf-8") as file:
        for incident in incidents:
            file.write(json.dumps(incident) + "\n")

    return len(incidents)


if __name__ == "__main__":
    count = export_incidents()

    print("=" * 45)
    print(" SENTINEL SOC | Splunk Data Export")
    print("=" * 45)
    print(f"Exported incidents: {count}")
    print(f"Export file: {EXPORT_FILE.name}")
# SENTINEL SOC
# Developer Justin Gordon
# Version 0.4.0
# Module: Incident Management

import json
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

INCIDENT_FILE = Path(__file__).resolve().parent / "incidents.json"

# Generate structured incident record

def create_incident(username, rules, score, severity, action):
    incident = {
        "incident_id": f"SEN-{uuid4().hex}",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "account": username,
        "triggered_rules": sorted(set(rules)),
        "risk_score": score,
        "severity": severity,
        "status": "OPEN",
        "recommended_action": action,
        "analyst_notes": []
    }

    return incident


# Load existing incident records
def load_incidents():
    if not INCIDENT_FILE.exists():
        return []

    with INCIDENT_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)
    # Save incident records

def save_incident(incident):
    incidents = load_incidents()

    incidents.append(incident)

    with INCIDENT_FILE.open("w", encoding="utf-8") as file:
        json.dump(incidents, file, indent=4)

if __name__ == "__main__":

    incident = create_incident(
        "admin",
        ["SEN-001", "SEN-002", "SEN-003"],
        100,
        "CRITICAL",
        "Immediate investigation and containment"
    )

    save_incident(incident)

    print("Incident successfully saved.")
    print(f"Incident ID: {incident['incident_id']}")
    print(f"Total stored incidents: {len(load_incidents())}")
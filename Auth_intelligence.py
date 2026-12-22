# SENTINEL SOC
# Developer Justin Gordon
# Version 0.2.0
# Module: Authentication Intelligence

from datetime import datetime
from Risk_intelligence import (
    calculate_risk,
    classify_risk,
    recommend_action
)

# Stored triggered detection rules by account

detected_threats = {}

def record_detection(username, rule_id):
    if username not in detected_threats:
        detected_threats[username] = []

    detected_threats[username].append(rule_id)


print(" SENTINEL SOC | Authentication Intelligence")
print("=" * 45) 

# Simulated authentication event
login_event = {
    "username": "admin",
    "location": "Germany",
    "time": "19:07",
    "status": "SUCCESS",
    "ip_address": "192.0.2.45"
}

# Extract authentication information
print("User:", login_event["username"])
print("Location:", login_event["location"])
print("Time:", login_event["time"])
print("Status:", login_event["status"])
print("IP Address:", login_event["ip_address"])


# Simulated authentication logs
login_logs = [
    {
        "username": "admin",
        "location": "California",
        "time": "19:01",
        "status": "SUCCESS",
        "ip_address": "192.0.2.10"
    },
    {
        "username": "admin",
        "location": "Germany",
        "time": "19:02",
        "status": "FAILED",
        "ip_address": "192.0.2.45"
    },
    {
        "username": "admin",
        "location": "Germany",
        "time": "19:03",
        "status": "FAILED",
        "ip_address": "192.0.2.45"
    },
    { 

        "username": "admin",
        "location": "Germany",
        "time": "19:04",
        "status": "FAILED",
        "ip_address": "192.0.2.45"
    },


    {
        "username": "employee01",
        "location": "California",
        "time": "19:05",
        "status": "FAILED",
        "ip_address": "192.0.2.20"
    },
    {
        "username": "admin",
        "location": "Germany",
        "time": "19:06",
        "status": "FAILED",
        "ip_address": "192.0.2.45"
    },

    {
        "username": "admin",
        "location": "Germany",
        "time": "19:07",
        "status": "SUCCESS",
        "ip_address": "192.0.2.45"
    }

    
]

# Process authentication events
for event in login_logs:
    print("User:", event["username"])
    print("Location:", event["location"])
    print("Time:", event["time"])
    print("Status:", event["status"])
    print("IP Address:", event["ip_address"])
    print("-" * 45)

print("Total events:", len(login_logs))


# SEN-001: Repeated Authentication Failures

print("\n--- USER THREAT ANALYSIS ---")

failed_by_user = {}
threshold = 3

for event in login_logs:
    username = event["username"]

    if event["status"] == "FAILED":
        failed_by_user[username] = (
            failed_by_user.get(username, 0) + 1
        )

# Evaluate each affected account
for username, count in failed_by_user.items():
    print(f"User: {username}")
    print(f"Failed attempts: {count}")

    if count >= threshold:
        print("[HIGH] Possible brute-force activity")
        print("Rule triggered: SEN-001")
        record_detection(username, "SEN-001")   
    else:
        print("[LOW] Continue monitoring")

    print("-" * 45)


# SEN-003: Success After Repeated Failures

print("\n--- ACCOUNT COMPROMISE ANALYSIS ---")

failure_history = {}

for event in login_logs:
    username = event["username"]
    status = event["status"]

    if status == "FAILED":
        failure_history[username] = (
            failure_history.get(username, 0) + 1
        )

    elif status == "SUCCESS":
        previous_failures = failure_history.get(
            username, 0
        )

        if previous_failures >= threshold:
            print("[HIGH] Potential account compromise")
            print(f"User: {username}")
            print(f"Location: {event['location']}")
            print(f"Time: {event['time']}")
            print(f"Previous failures: {previous_failures}")
            print("Rule triggered: SEN-003")
            record_detection(username, "SEN-003")
            print("ACTION: Investigate account access")

        failure_history[username] = 0


# SEN-002: Geographic Authentication Anomaly

print("\n--- GEOGRAPHIC THREAT ANALYSIS ---")

last_success = {}
travel_threshold = 60

for event in login_logs:

    if event["status"] == "SUCCESS":

        username = event["username"]
        location = event["location"]

        current_time = datetime.strptime(
            event["time"], "%H:%M"
        )

        if username in last_success:

            previous = last_success[username]

            elapsed_minutes = (
                current_time - previous["time"]
            ).total_seconds() / 60

            if (
                location != previous["location"]
                and 0 <= elapsed_minutes < travel_threshold
            ):
                print("[HIGH] Possible impossible travel")
                print(f"User: {username}")
                print(f"From: {previous['location']}")
                print(f"To: {location}")
                print(f"Elapsed: {elapsed_minutes:.0f} minutes")
                print("Rule triggered: SEN-002")
                record_detection(username, "SEN-002")
                print("ACTION: Verify user identity")

        last_success[username] = {
            "location": location,
            "time": current_time
        }

 # Prioritized account risk assessment

print("\n" + "=" * 45)
print(" SENTINEL SOC | INCIDENT RISK REPORT")
print("=" * 45)

ranked_accounts = sorted(
    detected_threats.items(),
    key=lambda account: calculate_risk(account[1]),
    reverse=True
)

for incident_number, (username, rules) in enumerate(
    ranked_accounts, start=1
):
    score = calculate_risk(rules)
    severity = classify_risk(score)
    action = recommend_action(severity)

    print(f"Incident ID: SEN-INC-{incident_number:04d}")
    print(f"Account: {username}")
    print(f"Risk score: {score}/100")
    print(f"Threat level: {severity}")
    print(f"Triggered rules: {', '.join(sorted(set(rules)))}")
    print(f"Recommended action: {action}")
    print("-" * 45)      




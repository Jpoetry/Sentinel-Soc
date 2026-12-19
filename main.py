# SENTINEL SOC
# Developer Justin Gordon
# Version 0.1.0
# Module: Authentication Monitoring

print("=" * 45)
print(" sentinel soc | Threat Detection Engine")
print('=' * 45)

#Simulated authentication logs
login_logs = [
    "success",
    "Failed",
    "Failed",
    "success",
    "Failed",
    "Failed",
    "Failed",
]

# Detection settings
failed_attempts = 0
threshold = 5

# Analyze authentication activity
for attempt in login_logs:
    if attempt == "Failed":
        failed_attempts += 1
        print("[WARNING] Failed login detected")
        
    else:
        print("=[INFO] Successful login")

# Evaluate potential threats
print("\n--- SECURITY ASSESSMENT ---")
print(f"Total events: {len(login_logs)}")
print(f"Failed attempts: {failed_attempts}")
if failed_attempts >= threshold:
    print("THREAT LEVEL: HIGH")
    print("ALERT: Possible brute-force activity")
    print("ACTION: Investigate authentication logs")
else:
    print("THREAT LEVEL: LOW")
    print("ACTION: Continue monitoring")
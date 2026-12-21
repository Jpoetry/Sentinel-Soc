# SENTINEL SOC
# Developer Justin Gordon
# Version 0.3.0
# Module: Risk Intelligence

risk_weights = {
    "SEN-001": 25,
    "SEN-002": 40,
    "SEN-003": 35,  
}

account_risk = {}

print("=" * 45)
print(" SENTINEL SOC | Risk Intelligence")
print("=" * 45)


# Calculate account risk score

def calculate_risk(triggered_rules):
    score =0

    for rule in set(triggered_rules):
        score += risk_weights.get(rule, 0)

    return min(score, 100)

# simulated detection results

detected_rules = [
    "SEN-001",
    "SEN-002",
    "SEN-003"
]

risk_score = calculate_risk(detected_rules)

print(f"Account risk score: {risk_score}/100")

# Classify account threat level

def classify_risk(score):
    if score >= 80:
        return "CRITICAL"
    elif score >= 60:
        return "HIGH"
    elif score >= 30:
        return "MEDIUM"
    else:
        return "LOW"

threat_level = classify_risk(risk_score)

print(f"Threat level: {threat_level}")
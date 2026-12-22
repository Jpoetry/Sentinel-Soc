# SENTINEL SOC | Risk Intelligence Testing

from Risk_intelligence import calculate_risk, classify_risk

test_cases = [
    ([], 0, "LOW"),
    (["SEN-001"], 25, "LOW"),
    (["SEN-002"], 40, "MEDIUM"),
    (["SEN-001", "SEN-003"], 60, "HIGH"),
    (["SEN-001", "SEN-002", "SEN-003"], 100, "CRITICAL"),
    (["SEN-001", "SEN-001"], 25, "LOW"),
    (["UNKNOWN"], 0, "LOW")
]

for rules, expected_score, expected_level in test_cases:
    score = calculate_risk(rules)
    level = classify_risk(score)

    assert score == expected_score
    assert level == expected_level

    print(f"[PASS] {rules} | {score}/100 | {level}")

print("\nAll risk intelligence tests passed.")

# Test multi-account risk prioritization

test_accounts = {
    "employee01": ["SEN-001"],
    "admin": ["SEN-001", "SEN-002", "SEN-003"],
    "employee02": ["SEN-002"]
}

ranked_accounts = sorted(
    test_accounts.items(),
    key=lambda account: calculate_risk(account[1]),
    reverse=True
)

assert [account[0] for account in ranked_accounts] == [
    "admin",
    "employee02",
    "employee01"
]

print("\n--- INCIDENT PRIORITIZATION TEST ---")

for username, rules in ranked_accounts:
    score = calculate_risk(rules)
    print(f"{username}: {score}/100")

print("[PASS] Account prioritization")
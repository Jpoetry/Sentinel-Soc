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
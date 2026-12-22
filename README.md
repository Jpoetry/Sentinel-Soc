
# Sentinel SOC

### Python-Based Cybersecurity Detection Lab

**Developer:** Justin Gordon  
**Version:** 0.2.0  
**Status:** Active Development

## Project Overview

Sentinel SOC is a personal cybersecurity lab designed
to simulate Security Operations Center (SOC) activities
through Python-based authentication monitoring,
threat detection, and security event analysis.

This project complements my CompTIA Security+ and
Python studies through practical application.

## Detection Capabilities

| Rule ID | Detection Rule | Status |
|---------|----------------|--------|
| SEN-001 | Repeated Authentication Failures | Implemented |
| SEN-002 | Possible Impossible Travel | Implemented |
| SEN-003 | Potential Account Compromise | Implemented |
| SEN-004 | Potential Password Spraying | Planned |

## Technical Skills Demonstrated

- Python programming
- Lists and dictionaries
- Conditional logic and loops
- Structured log processing
- Stateful threat detection
- Timestamp analysis
- Detection rule tuning
- Security incident investigation

## Getting Started

Requires Python 3. No external packages are required.

Run the original detection engine:

```bash
python3 main.py
```

Run the authentication intelligence engine:

```bash
python3 Auth_intelligence.py
```

## Development Roadmap

- [x] Basic authentication monitoring
- [x] Structured authentication logs
- [x] User-based threat detection
- [x] Geographic anomaly detection
- [x] Success after repeated failures
- [ ] Time-based detection windows
- [ ] Password spraying detection
- [ ] Modular detection architecture
- [ ] CSV and JSON log ingestion
- [ ] Interactive SOC dashboard
- [ ] Automated incident reporting

## Current Limitations

This application uses simulated authentication data.
Detection rules are educational prototypes.

Geographic anomaly detection uses a fixed time
threshold rather than actual geographic distances.

The application does not currently enforce
time-based failure windows or monitor live systems.

## Development Philosophy

## v0.3.0 — Risk Intelligence Engine

Sentinel SOC introduces automated risk correlation and prioritized incident reporting across simulated authentication events.

### New capabilities

- Modular authentication and risk intelligence engines
- Account-level threat correlation
- Weighted risk scoring (0–100)
- Four-tier threat severity classification
- Duplicate detection protection
- Risk-based incident prioritization
- Session-based incident identification
- Recommended analyst response actions
- Automated risk-scoring tests

### Risk scoring model

| Rule | Detection | Weight |
|---|---|---:|
| SEN-001 | Repeated authentication failures | 25 |
| SEN-002 | Geographic authentication anomaly | 40 |
| SEN-003 | Potential account compromise | 35 |

### Execution

Run the integrated authentication and risk intelligence engine:

`python3 Auth_intelligence.py`

Run automated risk-scoring tests:

`python3 test_risk.py`

### Project purpose

Sentinel SOC is an educational cybersecurity portfolio project designed to demonstrate Python development, authentication analysis, threat correlation, risk assessment and SOC incident triage.

All authentication events are simulated. Risk weights and severity thresholds are custom educational models rather than standardized industry risk measurements.

Study it. Build it. Test it. Understand it.

**Focus | Believe | Stay Resilient**

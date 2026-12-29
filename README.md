
# SENTINEL SOC

### Python-Based Cybersecurity Detection & SIEM Lab

![Version](https://img.shields.io/badge/version-0.4.0-blue)
![Python](https://img.shields.io/badge/Python-3.9+-3776AB)
![Tests](https://img.shields.io/badge/tests-8%2F8_passed-brightgreen)
![SIEM](https://img.shields.io/badge/SIEM-Splunk-orange)
![Status](https://img.shields.io/badge/status-active_development-success)

**Developer:** Justin Gordon  
**Version:** 0.4.0  
**Status:** Active Development

## Project Overview

Sentinel SOC is an educational cybersecurity lab designed to simulate Security Operations Center (SOC) operations through Python-based authentication monitoring, threat detection, risk correlation, incident management, and SIEM analysis.

The project complements my CompTIA Security+ and Python studies through hands-on application of cybersecurity concepts, detection engineering, and incident investigation.

## System Architecture

```mermaid
flowchart TD
    A[Simulated Authentication Events] --> B[Authentication Intelligence]
    B --> C[Detection Rules]
    C --> D[Risk Intelligence Engine]
    D --> E[Incident Management]
    E --> F[Persistent JSON Storage]
    F --> G[Splunk Data Export]
    G --> H[JSONL Event Records]
    H --> I[Splunk SIEM]
    I --> J[Security Analysis and Dashboards]
```

## Detection Capabilities

| Rule ID | Detection Rule | MITRE ATT&CK Reference | Status |
|---|---|---|---|
| SEN-001 | Repeated Authentication Failures | T1110 | Implemented |
| SEN-002 | Possible Impossible Travel | T1078 (contextual) | Implemented |
| SEN-003 | Potential Account Compromise | T1078 (contextual) | Implemented |
| SEN-004 | Potential Password Spraying | T1110.003 | Planned |

MITRE ATT&CK references represent educational mappings to potentially related adversary behavior. Detection alerts alone do not establish confirmed compromise.

## Risk Intelligence Engine

Sentinel SOC correlates detection rules at the account level and calculates weighted risk scores to support incident prioritization.

| Rule | Detection | Weight |
|---|---|---:|
| SEN-001 | Repeated authentication failures | 25 |
| SEN-002 | Geographic authentication anomaly | 40 |
| SEN-003 | Potential account compromise | 35 |

### Risk Intelligence Capabilities

- Weighted risk scoring from 0 to 100
- Four-tier severity classification
- Account-level threat correlation
- Duplicate detection protection
- Unknown rule handling
- Risk-based incident prioritization
- Recommended analyst response actions

### Validated Risk Scenarios

| Detection Scenario | Score | Severity |
|---|---:|---|
| No detection | 0 | LOW |
| SEN-001 | 25 | LOW |
| SEN-002 | 40 | MEDIUM |
| SEN-001 + SEN-003 | 60 | HIGH |
| All three rules | 100 | CRITICAL |

## Incident Management

Version 0.4.0 introduces persistent incident storage and structured security event exports.

- Session-based incident identification
- Persistent JSON incident records
- Structured incident retrieval
- Separation of detection and storage logic
- JSONL export for SIEM ingestion
- Local data exclusions through Git configuration

## Splunk SIEM Integration

Sentinel SOC exports incident records into newline-delimited JSON (JSONL) for ingestion into Splunk.

Current capabilities include:

- Structured incident data exports
- Manual Splunk data ingestion
- Security event searches
- Incident visualization
- SOC dashboard development

Automated ingestion through Splunk HTTP Event Collector (HEC) is a planned enhancement.

## Project Structure

```text
Sentinel-SOC/
├── main.py
├── Auth_intelligence.py
├── Risk_intelligence.py
├── Incident_management.py
├── Splunk_export.py
├── test_risk.py
├── README.md
└── .gitignore
```

Generated incident records and local event exports are excluded from version control.

## Getting Started

Requires Python 3.9 or later. No external Python packages are required for the core detection and export modules.

### Run the original detection engine

```bash
python3 main.py
```

### Run the integrated authentication engine

```bash
python3 Auth_intelligence.py
```

### Run risk intelligence tests

```bash
python3 test_risk.py
```

### Export incident records for Splunk

```bash
python3 Splunk_export.py
```

The exporter generates `sentinel_events.jsonl` from locally stored incident records.

## Testing and Validation

Latest validation: December 29, 2026

| Test Category | Result |
|---|---|
| Risk scoring | PASS |
| Severity classification | PASS |
| Duplicate rule handling | PASS |
| Unknown rule handling | PASS |
| Account prioritization | PASS |
| Incident export | PASS |
| JSON event validation | PASS |

**Risk intelligence test checks:** 8/8 passed.

**Export validation:** 2 simulated incident records successfully exported and validated as JSON objects.

These results represent controlled lab testing rather than real-world detection accuracy.

## Technical Skills Demonstrated

### Cybersecurity

- Security Operations Center workflows
- Authentication monitoring
- Detection engineering
- Threat correlation
- Risk assessment
- Incident triage and prioritization
- MITRE ATT&CK technique mapping
- SIEM data ingestion and analysis

### Software Development

- Python programming
- Modular application architecture
- Stateful event processing
- JSON and JSONL serialization
- Persistent data storage
- Functional testing
- Git and GitHub version control
- Visual Studio Code

## Development History

### v0.1.0 — Detection Foundation

- Basic authentication monitoring
- Structured authentication events
- Repeated failure detection

### v0.2.0 — Authentication Intelligence

- User-based threat detection
- Geographic anomaly detection
- Potential account compromise detection

### v0.3.0 — Risk Intelligence

- Modular risk intelligence engine
- Weighted risk scoring
- Severity classification
- Incident prioritization
- Automated risk-scoring tests

### v0.4.0 — Incident Persistence & SIEM Integration

- Persistent JSON incident storage
- Dedicated incident management module
- Splunk-compatible JSONL exports
- Structured event validation
- Initial Splunk dashboard development
- Improved local data exclusions

## Development Roadmap

- [x] Basic authentication monitoring
- [x] Structured authentication logs
- [x] User-based threat detection
- [x] Geographic anomaly detection
- [x] Success after repeated failures
- [x] Modular detection architecture
- [x] Weighted risk intelligence
- [x] Persistent incident storage
- [x] JSONL event exports
- [x] Initial Splunk dashboard
- [ ] Time-based detection windows
- [ ] Password spraying detection
- [ ] External CSV and JSON log ingestion
- [ ] Automated Splunk HEC ingestion
- [ ] Duplicate ingestion prevention
- [ ] Expanded SPL detection queries
- [ ] Automated incident reporting
- [ ] Documented SOC investigation case studies

## Security and Current Limitations

All authentication events are simulated.

Detection rules are educational prototypes and are not intended for production deployment.

Geographic anomaly detection uses a fixed time threshold rather than actual geographic distances.

The application does not currently enforce time-based authentication failure windows or monitor live systems.

Risk weights and severity thresholds are custom educational models rather than standardized industry risk measurements.

The JSONL exporter produces a snapshot of stored incidents. Automated ingestion and duplicate event prevention remain planned enhancements.

Credentials, generated incident records, and local configuration files should not be committed to the repository.

## Development Philosophy

Sentinel SOC represents my transition into cybersecurity through continuous learning, practical experimentation, and disciplined software development.

The objective is not simply to write code, but to understand how security events become actionable intelligence.

**Study it. Build it. Test it. Understand it.**

**Focus | Believe | Stay Resilient**

---

Developed by Justin Gordon | Sentinel SOC

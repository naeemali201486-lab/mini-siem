# Mini-SIEM Final Project Report

## Project Overview

Mini-SIEM is a lightweight Security Information and Event Management system built with Python. It collects security events, detects suspicious activity, manages alerts, and displays information through a web dashboard.

## Architecture

Security Log
    |
    v
Event Collector
    |
    v
events.json
    |
    v
Detection Engine
    |
    v
alerts.json
    |
    v
Alert Manager
    |
    v
alert_state.json
    |
    v
Web Dashboard

## Components

### Event Collector
Reads security log entries and converts them into structured JSON events.

### Detection Engine
Analyzes events using rule-based detection and generates security alerts.

### Alert Manager
Manages alert states: OPEN, ACKNOWLEDGED, and CLOSED.

### Dashboard
Provides system health, event monitoring, alert monitoring, severity statistics, search, filters, and alert actions.

## Testing

The project includes:

- tests/health_test.py
- tests/run_all.py

The full pipeline tests:

1. Event collection
2. Alert detection
3. Alert management
4. Required project files
5. JSON validity

Latest result:

ALL MINI-SIEM TESTS: PASS

## Technologies

- Python
- Python HTTP Server
- JSON
- HTML
- CSS
- JavaScript
- Git
- GitHub

## Conclusion

Mini-SIEM demonstrates a simplified SIEM and SOC workflow and can be extended with additional detection rules, persistent storage, authentication, and real-time event ingestion.

# Service Desk SLA Analytics

This IT operations case study tracks synthetic incident tickets and their service-level targets. It validates inputs, identifies overdue and at-risk cases, and calculates closed-ticket SLA compliance.

```bash
python sla.py
```

The output is a JSON report with per-ticket age, target, status, SLA compliance and a rejected-row list.

## Model

Priority targets: P1 = 4 hours; P2 = 8 hours; P3 = 24 hours; P4 = 48 hours. These are fictional targets.

- Closed tickets at or under target meet SLA.
- Open tickets at target are at risk; above target are overdue.
- Open tickets at 75% of target are at risk.
- Invalid timestamps, unknown priorities, duplicates, and reversed dates are quarantined.
- Compliance denominator includes valid closed tickets only.

The example uses elapsed UTC hours and a fixed reporting time, so results are reproducible. Actual business-hour SLAs may exclude weekends, holidays and waiting periods.

## QA checks

Automated tests cover exact SLA boundaries, overdue tickets, invalid priorities, duplicate IDs and future dates. Run the test command below from the repository root.

Interview discussion: explain how a support analyst prioritizes overdue incidents, why open cases should not silently inflate closed-ticket compliance, and how data validation prevents misleading reports.

## Automated tests

```bash
python -m unittest discover -v
```

Python 3.10+; no third-party dependencies. AI-assisted learning case study using fictional data.

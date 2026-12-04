import csv
import json
from datetime import datetime, timezone
from pathlib import Path

TARGETS = {"P1": 4, "P2": 8, "P3": 24, "P4": 48}
AS_OF = datetime(2026, 11, 2, 12, tzinfo=timezone.utc)


def parse_timestamp(value):
    dt = datetime.fromisoformat(value)
    if dt.tzinfo is None:
        raise ValueError("timestamp must include timezone")
    return dt


def report(rows, as_of=AS_OF):
    tickets, rejected, seen = [], [], set()
    for row in rows:
        try:
            ticket_id = row["id"].strip()
            if not ticket_id or ticket_id in seen:
                raise ValueError("missing or duplicate ticket ID")
            seen.add(ticket_id)
            target = TARGETS.get(row["priority"])
            if target is None:
                raise ValueError("unknown priority")
            opened = parse_timestamp(row["opened"])
            closed = parse_timestamp(row["closed"]) if row["closed"] else None
            end = closed or as_of
            if opened > end or end > as_of:
                raise ValueError("invalid date order")
            age = (end - opened).total_seconds() / 3600
            if closed:
                status = "met" if age <= target else "breached"
            else:
                status = "overdue" if age > target else "at_risk" if age >= .75 * target else "on_track"
            tickets.append({"id": ticket_id, "priority": row["priority"], "age_hours": age,
                            "target_hours": target, "status": status})
        except (KeyError, TypeError, ValueError, AttributeError) as exc:
            rejected.append({"id": row.get("id"), "reason": str(exc)})
    closed = [t for t in tickets if t["status"] in {"met", "breached"}]
    compliance = sum(t["status"] == "met" for t in closed) / len(closed) if closed else None
    return {"as_of": as_of.isoformat(), "closed_ticket_compliance": compliance,
            "tickets": tickets, "rejected": rejected}


if __name__ == "__main__":
    with Path(__file__).with_name("tickets.csv").open(newline="", encoding="utf-8") as f:
        print(json.dumps(report(csv.DictReader(f)), indent=2))

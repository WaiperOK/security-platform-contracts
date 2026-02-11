from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = ROOT / "schemas"


def load_schema(name: str) -> dict:
    return json.loads((SCHEMAS / name).read_text(encoding="utf-8"))


def required(schema: dict) -> set[str]:
    return set(schema.get("required", []))


def validate_required_fields(schema: dict, payload: dict) -> None:
    missing = sorted(required(schema) - set(payload.keys()))
    if missing:
        raise AssertionError(f"missing required fields: {missing}")


def main() -> int:
    triage = {"severity": "high", "score": 78, "recommended_playbook": "credential-compromise", "confidence": 0.81}
    drift = {"drift_count": 2, "aggregate_risk": 85, "drifts": [{"key": "iam.mfa_required", "severity": "critical", "risk_score": 95}]}
    audit = {"request_id": "req-1", "team": "blue", "model": "gpt-4o-mini", "status": "ok", "latency_ms": 42}

    validate_required_fields(load_schema("triage_event.schema.json"), triage)
    validate_required_fields(load_schema("drift_report.schema.json"), drift)
    validate_required_fields(load_schema("gateway_audit_event.schema.json"), audit)
    print("schema required-field validation passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

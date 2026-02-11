# security-platform-contracts

Shared JSON schemas and validation tools for the security anchor ecosystem.

## Purpose

This repository centralizes contracts used across:

- `llm-gateway-control-plane`
- `soc-llm-triage-lab`
- `cloud-drift-guardian`

## Included schemas

- `schemas/triage_event.schema.json`
- `schemas/drift_report.schema.json`
- `schemas/gateway_audit_event.schema.json`

## Validation

```bash
python3 tools/validate_samples.py
```

## Roadmap

See `docs/ROADMAP.md`.

# Hermes + Sankhya via MCP — sanitized case study

> The model proposes intent. The backend decides authorization. No free-form SQL.

A public, sanitized case study of integrating a corporate agent (Hermes) with
MCP tools related to the Sankhya ERP. This repository demonstrates
**architecture patterns** — it does not reproduce production infrastructure and
contains no credentials, company/client names, internal addresses, or real
data. All examples are **[SYNTHETIC]**.

## What is evidenced

- MCP tool discovery and calls by Hermes (Enterprise and Pilot MCPs).
- A **fixed, aggregated, read-only** financial catalog, with no arbitrary SQL.
- Documentation/history search; **static** SQL analysis/validation.
- An offline "ERP Explorer V1" candidate with contracts, a preflight policy and
  **11 passing tests** — **not deployed and with no Oracle access**.
- Reported on 2026-12-15: 11 tools in the Enterprise MCP and 7 in the Pilot
  (do not add them up as unique functions).

## What is NOT evidenced (and not claimed)

- Generic/unrestricted ERP or Oracle access; free-form `SELECT` execution.
- End-to-end individual identity and per-user/department ACLs.
- Full audit trail for sensitive queries; homologated multi-company isolation.
- Production latency, volume, users, or productivity gains.

## Synthetic demo

```bash
python3 -m unittest discover -s tests -v
python3 demo/demo.py
```

Scope/company authorization, an approved-metric catalog (no free SQL), row
limits, and an audit event — synthetic data only. See
[docs/architecture.md](docs/architecture.md) and
[docs/evidence.md](docs/evidence.md) (PT-BR).

## Author

Italo Antonio Costa Felisbino — Systems Analyst (Sankhya ERP) and Applied AI
Engineer. https://italoantonio.com.br · https://github.com/italoantonio-dev

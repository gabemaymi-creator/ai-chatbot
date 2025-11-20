# Privacy & Compliance

## Principles
- Data minimization by default; only collect slots required for the task.
- Use `detect_pii`/`redact_pii` before logging or sending payloads.
- Honor consent: trigger `action_log_consent` before storing any contact details.
- Honor opt-out: `action_handle_opt_out` clears contact slots and stops writes.

## Data flow
1. User message -> NLU (config.yml) -> intents/entities.
2. Slots populated via forms in `data/domain.yml`.
3. Custom actions call connectors with redacted payloads.
4. Logs stored with hashed contact values; retention window configurable via platform.

## Retention & deletion
- Configure log retention to minimum needed for debugging.
- Provide support path for deletion/subject access requests referencing `intent_source` and `provenance` slots.

## Security
- TLS everywhere; no secrets in repo.
- Restrict action server egress; allowlist required domains.
- Add abuse/PII filtering upstream (WAF or API gateway) when possible.

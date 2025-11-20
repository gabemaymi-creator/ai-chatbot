# Developer Guide

## Extending NLU & dialogue
- Add intents/entities in `data/nlu.yml`; keep 15–20 examples per intent minimum.
- Update slots/responses in `data/domain.yml`; keep PII optional and default `opt_out: true` when unsure.
- Add user journeys in `data/stories.yml` and guardrails in `data/rules.yml` (fallbacks, handoffs, consent prompts).

## Custom actions
- Implement APIs in `src/actions/actions.py`.
- Use `detect_pii`/`redact_pii` before logging/sending payloads.
- Return `provenance` slot values when using external knowledge.
- Favor idempotent requests; retry helpers are provided in `safe_post`.

## Configurations
- Tune NLU pipeline in `config.yml`; adjust `FallbackClassifier.threshold` to control hallucinations.
- Use env vars for secrets: `SCHEDULING_API_URL`, `SCHEDULING_API_KEY`, `CRM_API_URL`, `CRM_API_KEY`.

## Testing
- Unit tests live in `tests/` (pytest). Add fixtures for API mocks.
- Run Rasa tests via `scripts/evaluate.sh` and gate with `scripts/evaluate_nlu.py`/`scripts/evaluate_stories.py`.

## Coding standards
- No secrets in code. Load via env/secret store.
- Keep responses concise and add source attribution when answers rely on external KBs.
- Prefer small, composable actions and connectors to simplify overrides.

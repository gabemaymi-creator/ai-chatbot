# AI Chatbot Scaffold

Flexible Rasa-style chatbot starter built from the PRD in `docs/prompt_prd.md`. It ships templates for NLU data, dialogue, actions, privacy tooling, evaluation scripts, and deployment scaffolding so teams can swap in business content fast.

## Quickstart (dev)
1. Create env: `python -m venv .venv && source .venv/bin/activate`
2. Install: `pip install -r requirements.txt` (add deps as you extend; defaults to Rasa OSS + SDK).
3. Train: `./scripts/train.sh`
4. Run servers:
   - `rasa run --enable-api --cors "*"` in one shell for the bot server.
   - `rasa run actions --port 5055` in another for custom actions.
5. Chat locally: `rasa shell` or hit the REST endpoint `POST /webhooks/rest/webhook`.
6. Evaluate: `./scripts/evaluate.sh` to run NLU + story checks and produce reports in `reports/`.

## Repo layout
- `data/`: NLU, stories, rules, domain templates.
- `src/actions/`: Custom actions, connectors, PII utilities.
- `scripts/`: Train, evaluate, export helpers.
- `docs/`: Guides, governance, prompts, PRD.
- `tests/`: Pytest stubs for actions and utilities.
- `ci/`: CI/CD examples (GitHub Actions).
- `docker/`: Container template.
- `web/`: Embeddable webchat snippet.
- `examples/`: Placeholders for business-specific data.

## Privacy & safety highlights
- PII detection/redaction utilities in `src/actions/pii_utils.py`.
- Consent & opt-out slots in `data/domain.yml` and flows in `data/stories.yml`.
- Content guardrails in `src/actions/actions.py` and prompt templates in `docs/prompts/`.

## Next steps
- Replace example intents/entities with your domain data in `data/nlu.yml` and `data/domain.yml`.
- Implement real API calls in `src/actions/actions.py` connectors.
- Update CI secrets and Docker base image to align with your platform.
- Add evaluation datasets in `tests/fixtures/` and tune thresholds in `scripts/evaluate_*.py`.

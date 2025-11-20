# Getting Started

This quickstart mirrors the PRD goals: minimal setup, privacy by default, and fast iteration.

## Prereqs
- Python 3.10+
- Rasa OSS + Rasa SDK (see `requirements.txt`).
- Optional: Docker if you prefer containers.

## Steps
1. `python -m venv .venv && source .venv/bin/activate`
2. `pip install -r requirements.txt`
3. Train: `./scripts/train.sh`
4. Run servers in two shells:
   - `rasa run --enable-api --cors "*"`
   - `rasa run actions --port 5055`
5. Chat locally with `rasa shell` or open `web/widget.html` and point `socketUrl` to your server.
6. Evaluate: `./scripts/evaluate.sh && python scripts/evaluate_nlu.py && python scripts/evaluate_stories.py`.

## Swap in your data
- Edit `data/nlu.yml` and `data/domain.yml` with your intents, entities, and slots.
- Keep provenance: set `provenance` slot in actions with KB version identifiers.
- Update `scripts/evaluate_*` thresholds via env vars to match your quality bar.

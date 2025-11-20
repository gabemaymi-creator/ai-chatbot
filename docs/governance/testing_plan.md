# Testing Plan

- **NLU**: `rasa test nlu` with holdout sets. Gate CI using `MIN_INTENT_F1`/`MIN_ENTITY_F1` env vars in `scripts/evaluate_nlu.py`.
- **Stories**: `rasa test` for end-to-end flows. Fail CI if `MAX_FAILED_STORIES` or `MAX_FALLBACK_RATE` exceeded (see `scripts/evaluate_stories.py`).
- **Actions**: Pytest unit tests in `tests/`; mock external APIs.
- **Regression**: Keep `reports/` artifacts per release; compare against previous baselines.
- **Manual**: Interactive `rasa shell` checks for new intents plus opt-out/consent flows.

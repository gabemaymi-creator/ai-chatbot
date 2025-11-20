# Prompt Product Requirements Document (PRD)

Purpose
-------

This document defines requirements for the `ai-chatbot` project: a flexible, business-agnostic chatbot scaffold and prompt engineering product that any organization with an online presence can adapt and extend. It focuses on clarity, privacy, accuracy, truthfulness, and safety while providing a full development pipeline, file structure, and documentation plan.

Scope
-----

- Provide a reusable Rasa-based (or framework-agnostic) scaffold for building chatbots that handle FAQs, bookings, and lead qualification.
- Offer configurable templates for NLU, dialogue management, custom actions, and integrations (REST/WebSocket, webchat).
- Include documentation, testing strategies, CI/CD, and governance guidance (privacy, safety, logging).

Goals & Success Criteria
-----------------------

- **Flexible**: Works across industries with minimal adaptation. Success: configurable templates accept example business data and run without code changes.
- **Accurate & Precise**: Intent classification and entity extraction meet configurable thresholds (e.g., 90% intent accuracy on seed data). Success: evaluation scripts report metrics.
- **Truthful & Clear**: Responses are sourced or marked and avoid hallucination. Success: guidelines + automated checks for unverifiable claims.
- **Private & Safe**: PII is minimized, stored securely, and opt-outs are supported. Success: documented data flow and PII redaction utilities.
- **Developer Friendly**: Clear file structure, examples, and tests. Success: new developer can run local tests and launch a dev server in < 15 minutes.

Target Audience
---------------

- Product managers planning chatbot features.
- Engineers implementing and customizing the scaffold.
- Data privacy officers and compliance reviewers.
- Non-technical stakeholders who will provide example content.

Assumptions
-----------

- Users will supply business-specific content (FAQ, services, appointment rules) later.
- The scaffold targets Rasa-style conversational patterns but keeps prompts and templates framework-agnostic where possible.

High-Level Features
-------------------

- Project scaffold and file structure.
- Configurable NLU & dialogue templates (intents, entities, slots, stories, rules).
- Custom actions scaffolding with safe API integration examples.
- Privacy and safety guardrails and redaction utilities.
- Testing harness for NLU and stories, and evaluation metrics.
- Documentation, examples, and onboarding checklist.
- CI/CD pipelines for linting, testing, container builds, and deployment.

Functional Requirements
-----------------------

- `FR-001` Configurable domain model: intents, entities, slots, responses must be editable via YAML/JSON files.
- `FR-002` NLU training data template with example annotations and a script to convert CSV/JSON business data into training format.
- `FR-003` Actions API: `actions.py` (or `src/actions/`) must include safe connector templates (scheduling, CRM) with retries and backoff.
- `FR-004` Integration endpoints: REST/WebSocket connectors documented with example request/response flows.
- `FR-005` Example front-end widget: embeddable JavaScript webchat with basic theming.

Non-Functional Requirements
---------------------------

- **Privacy**: Minimize PII collection, provide redaction and anonymization utilities, and support data retention configuration.
- **Security**: Store secrets in environment variables, use TLS for connectors, validate/sanitize external data.
- **Performance**: Provide guidance for scaling (workers, concurrency, caching) and observability hooks.
- **Extensibility**: Templates must be modular so teams can replace single components without rewriting the project.

Governance: Privacy, Accuracy, Truthfulness, Clarity, Safety
--------------------------------------------------------

- **Privacy**
  - **Data Minimization**: Only collect data necessary for the task. Default domain templates should avoid optional PII slots unless explicitly enabled.
  - **PII Handling**: Provide `pii_utils.py` with functions: `detect_pii()`, `redact_pii()`, and `hash_pii()`; document retention and deletion flows.
  - **Consent & Opt-out**: Provide templates for logging consent and an opt-out flow (per-session) that prevents storing user data.
  - **Data Storage**: Use encrypted stores for logs and access controls. Recommend secrets manager for credentials.

- **Accuracy & Precision**
  - **Evaluation**: Include `evaluate_nlu.py` and `evaluate_stories.py` that produce precision/recall/F1 and confusion matrices.
  - **Thresholds**: Allow teams to configure alert thresholds that prevent model promotions in CI/CD if metrics drop.
  - **Versioned Training Data**: Keep training data under `data/` with semantic versioning.

- **Truthfulness**
  - **Source Attribution**: If answers are derived from external content (FAQ docs, knowledge bases), include provenance metadata in responses.
  - **Fallback Strategy**: Avoid hallucinations by using safe fallback responses with options to ask clarifying questions or escalate to human support.

- **Clarity**
  - **Simple Language**: Response templates should be concise, avoid ambiguous phrasing, and provide explicit next steps.
  - **Prompt Templates**: Provide copy-ready prompt blocks and examples for actions, system messages, and assistant responses to ensure consistent tone.

- **Safety**
  - **Content Filtering**: Include filters for abusive, sexual, or dangerous requests; provide escalation or canned refusal messages.
  - **Rate Limiting & Abuse Detection**: Provide monitoring hooks and recommended limits for API usage.

Development Pipeline
--------------------

1. Local Development
   - `python -m venv .venv` and `pip install -r requirements.txt` (or `poetry` support).
   - Run dev server: `rasa run --enable-api` (or framework-specific command) and `rasa run actions`.
   - Hot-reload templates while editing `data/`, `domain.yml`, and `actions/`.

2. Tests & Validation
   - Unit tests for custom actions and utilities (pytest).
   - NLU tests via `rasa test nlu` and story tests via `rasa test` (or scripted equivalents).
   - Automated evaluation scripts to produce metrics and markdown reports.

3. CI/CD
   - Lint (yamllint, flake8), run tests, evaluate metrics.
   - Build container image and run a smoke test with seeded example data.
   - Deploy to staging if checks pass; manual promotion to production.

4. Monitoring & Observability
   - Structured logging of user interactions (with PII redaction).
   - Expose metrics: NLU confidence distributions, intent counts, fallback rate, response latency.
   - Alerts when fallback rates or error rates exceed thresholds.

File Structure (recommended)
--------------------------

- `README.md` — Overview and quickstart.
- `prompt_prd.md` — This document.
- `ai-chatbot-prep.md` — Original project prep notes (kept as reference).
- `data/` — NLU training data (`nlu.yml`), stories (`stories.yml`), rules (`rules.yml`), domain (`domain.yml`).
- `config.yml` — NLU pipeline and policy configs with environment overrides.
- `src/` or `actions/` — `actions.py`, `pii_utils.py`, connectors, and helper modules.
- `examples/` — Business-specific example data placeholders (to be added by user).
- `docs/` — User docs, developer guides, prompt templates, and governance.
- `tests/` — Unit and integration tests, test fixtures.
- `ci/` — CI job templates (GitHub Actions workflows) and deployment scripts.
- `docker/` — Dockerfiles and container run scripts.
- `scripts/` — Utility scripts: `train.sh`, `evaluate.sh`, `export_model.sh`.

Documentation Plan
------------------

- **Getting Started**: Quickstart to run locally in 10–15 minutes.
- **Developer Guide**: How to extend NLU, add intents, actions, and modify responses.
- **Ops Guide**: Deploying, scaling, backup/restore, secrets management.
- **Privacy & Compliance**: Data flow diagrams, retention policy examples, opt-out flows.
- **Prompt Engineering Guide**: Reusable prompt templates (role, mission, constraints, response format) with examples and guardrails.

Prompt & Messaging Guidelines (copy-ready)
-----------------------------------------

- Role and Mission: Define the assistant role and what it's allowed to do; example:

  "You are a helpful appointment assistant for {{BUSINESS_NAME}}. Your goal is to schedule appointments, answer FAQ, and qualify leads. If you cannot answer, ask one clarifying question or offer to connect to a human."

- Response Format: Prefer short, numbered steps for actions and bullet lists for options. Provide source attribution if pulling from documents.

- Safety Guardrails: Never ask for full credit card numbers; for payment flows redirect to a secure channel and confirm consent.

Testing Plan
------------

- NLU: Unit tests for intent classification and entity extraction using held-out datasets.
- Dialogue: Story tests verifying expected responses and slot filling across edge cases.
- Actions: Mock external APIs (scheduling, CRM) with deterministic responses for unit and integration tests.
- Regression: Track NLU and story metrics across releases; prevent promotion if critical thresholds regress.

Deployment & CI/CD
------------------

- Provide a GitHub Actions example that runs lint, tests, train, evaluate, build Docker image, and push to registry.
- Stage/Prod promotion: manual approval step after smoke tests in staging.

Integrations
------------

- **Scheduling**: Connector template with idempotent booking calls and availability checks.
- **CRM**: Example for creating or enriching lead records with opt-in checks.
- **Knowledge Base**: Template for retrieving FAQ entries with provenance and confidence scoring.

Security & Secrets
------------------

- Store secrets in environment variables or vaults; never commit secrets.
- Use role-based access control for production model deployment and data access.

Maintenance, Roadmap & Handover
-------------------------------

- Versioning: Semantic versioning for training data and model artifacts (e.g., v1.2.0-data / v1.2.0-model).
- Upgrade policy: Document supported dependency upgrade cadence and testing requirements.
- Handover checklist: Seed business data, stakeholder sign-off for tone, privacy sign-off, acceptance tests.

Appendices
----------

- Appendix A: Minimal `domain.yml` template.
- Appendix B: Prompt templates for actions and system messages.
- Appendix C: Example CI job definitions.

Next Steps
----------

- Add `examples/` business data placeholders and update `README.md` quickstart with exact commands.
- Scaffold `data/`, `actions/`, `docs/`, `tests/` and CI templates as the next implementation step.

Contact
-------

Project maintained by the AI engineering team. For questions, open an issue against this repository.

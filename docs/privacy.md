# Privacy & Safety Guidelines

Purpose
-------

These guidelines describe privacy, safety, and security best practices for the `ai-chatbot` project. They are intended to help teams design, implement, and operate chatbots in a way that protects user data, reduces model hallucination and unsafe outputs, and meets reasonable regulatory expectations.

Scope
-----

Applies to all code, configuration, and content used to build or operate chatbots derived from this repository, including NLU, dialogue logic, custom actions, integrations with third-party systems (scheduling, CRM, KBs), and logging/monitoring systems.

Principles (short)
-------------------

- Data Minimization: Collect only what is necessary.
- Purpose Limitation: Use data only for explicitly-stated purposes.
- Transparency: Be explicit with users about what is collected and why.
- Security by Design: Secrets management, TLS, and least-privilege.
- Human-in-the-loop: Provide escalation and human review options.

1. Data Minimization & Collection
--------------------------------

- Default to minimal slots: do not add PII slots unless required by the integration (e.g., appointment contact phone if necessary).
- Prefer ephemeral session storage over persistent storage when possible.
- When persistent storage is required (e.g., CRM sync), document the reason and retention period.
- Avoid storing or transmitting sensitive identifiers (SSN, full credit card number) in conversation logs. Redirect payment collection to secure, PCI-compliant channels.

2. PII Detection, Redaction, & Anonymization
-------------------------------------------

- Provide utilities (suggested `src/pii_utils.py`) implementing:
  - `detect_pii(text) -> List[PII_Spans]` using regexes and optional ML models
  - `redact_pii(text) -> text` (replace sensitive spans with placeholders)
  - `hash_pii(value, salt) -> token` to link records without storing raw values

- Redact PII before writing logs to disk or sending to analytics. Keep raw records only when strictly necessary and encrypted at rest.

3. Consent, Opt-in, & Opt-out
-----------------------------

- At session start, show a brief consent message that explains what will be stored and how it will be used. Provide an explicit opt-out method that can be triggered by the user.
- If a user opts out, do not persist any new personally identifiable fields and ensure subsequent messages are not attributed to an identifiable record.

4. Data Retention & Deletion
----------------------------

- Define and document retention periods for: conversational logs, analytics, and exported models derived from user data.
- Implement deletion workflows that remove both raw and derived data (e.g., embeddings) when requested. Keep an audit trail of deletion requests (without logging deleted content).

5. Secure Storage & Secrets Management
-------------------------------------

- Store credentials and API keys in environment variables or a secrets manager (e.g., AWS Secrets Manager, HashiCorp Vault). Do NOT commit secrets to source control.
- Use TLS for all external integrations. Verify certificates and enforce secure ciphers.
- Apply least-privilege to any service accounts used by connectors (scheduling, CRM).

6. Logging, Monitoring & Auditability
-------------------------------------

- Log structured events (timestamp, intent, confidence, anonymized user id, action) with PII redaction.
- Monitor key signals: fallback rate, NLU confidence distribution, unusual session length, and rate of sensitive requests.
- Retain audit logs for security events (authentication, secrets access, deployment) separately and with restricted access.

7. Model Outputs: Truthfulness & Hallucination Control
-----------------------------------------------------

- Source Attribution: For answers drawn from internal KBs or FAQs, attach provenance metadata (document id, confidence).
- Escaping Uncertainty: When confidence is low, use calibrated fallback messages that ask clarifying questions or offer human escalation. Avoid fabricating facts (no invented dates, policies, or contact details).
- Response Templates: Use canned phrases for uncertainty and refusal. Example: "I don't have that information. May I connect you with a human agent or search our FAQ?"

8. Content Filtering & Safety
---------------------------

- Filter user inputs and model outputs for abusive, sexual, or dangerous content; on detection, respond with a safe refusal and escalate if required.
- Maintain a configurable blocklist and allow teams to add business-specific forbidden phrases or topics.

9. Rate Limiting & Abuse Mitigation
----------------------------------

- Implement rate limits per IP/session and require CAPTCHAs or human verification on suspicious behavior.
- Track spikes in activity as potential abuse and automatically throttle or escalate.

10. Integrations & 3rd Party Data
---------------------------------

- Validate and sanitize all data returned by third-party APIs before using it in prompts or bot responses.
- Map incoming fields to internal schema and drop unexpected fields unless explicitly whitelisted.

11. Human Escalation & Review
-----------------------------

- Provide a clear, auditable handoff path for sensitive or high-risk conversations (e.g., billing disputes, safety reports).
- Store a minimal context snapshot and a reference ID for agents to continue the conversation while avoiding unnecessary PII display.

12. Testing & Validation
------------------------

- Unit tests: PII redaction, consent flows, opt-out behavior, and connector error handling.
- Integration tests: Verify logs do not contain raw PII, backups are encrypted, and deletion requests properly remove data.
- Simulation tests: Synthetic sessions to test rate limiting, abuse detection, and fallback rates.

13. Metrics & Alerts
--------------------

- Track and alert on:
  - Fallback rate (percentage of sessions that hit fallback response)
  - PII leakage incidents (detected PII in logs)
  - Unusual spikes in session counts or message volume
  - Number of opt-out/deletion requests

14. Compliance & Legal Considerations
-----------------------------------

- GDPR/CCPA: Provide data subject access and deletion workflows. Maintain records of processing activities where required.
- If operating across jurisdictions, document region-specific requirements and adapt retention and consent flows accordingly.

15. Developer Guidelines & Patterns
----------------------------------

- Sanitize inputs: Normalize and validate all user-provided data early in the pipeline.
- Fail safe: When an external API fails, degrade gracefully and surface a friendly message to the user.
- Idempotency: Make actions idempotent where possible (e.g., booking calls) to avoid double-bookings.

16. Incident Response
---------------------

- Prepare an incident response plan that covers data leakage, credential compromise, and model behavior incidents. Include steps for containment, notification, and remediation.

17. Transparency & User Communication
------------------------------------

- Provide a concise privacy notice in the chat UI describing what is collected, who can see it, and how long it's kept.
- Offer an easy way to request human support or data deletion directly from the chat.

18. Implementation Checklist (short)
----------------------------------

- [ ] Add `detect_pii` / `redact_pii` utilities.
- [ ] Add consent banner/first-message template and opt-out handler.
- [ ] Configure logs to redact PII before persistence.
- [ ] Configure secrets via environment or vault and document usage.
- [ ] Add monitoring for fallback rate and PII leakage.

Appendix: Example Redaction Snippet (concept)
--------------------------------------------

This repository avoids adding runnable code by default per project policy, but teams should implement redaction similar to:

```
def redact_pii(text):
    # run simple regexes for email, phone, cc-like patterns
    # optionally run a small NER model for names
    # replace matches with placeholders like [REDACTED_EMAIL]
    return redacted_text
```

Further Reading
---------------

- OWASP Top 10 for security guidance
- NIST Privacy Framework
- Local/regional data protection laws (GDPR, CCPA)

Contact & Governance
--------------------

For privacy exceptions, legal questions, or to request stronger retention/deletion policies, open an issue or contact the project data steward.

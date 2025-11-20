# Ops Guide

## Deployment
- Use `docker/Dockerfile` as a starting image; bake trained model artifacts into the image or mount at runtime.
- Provide secrets via env vars or a secrets manager; never bake into images.
- Run `rasa run --enable-api` behind TLS; pair with `rasa run actions` service.

## Scaling
- Increase workers for high QPS; enable streaming sockets for webchat.
- Cache frequent FAQ answers; set request timeouts on connectors.
- Monitor latency and fallback rate; alert if fallback rate exceeds 15%.

## Observability
- Enable structured JSON logs; add log redaction using `pii_utils.py`.
- Track metrics: intent confidence distributions, fallback counts, action failures, response time.
- Ship logs/metrics to your APM or SIEM; restrict PII at the edge.

## Data retention & opt-out
- Respect `opt_out` slot: skip CRM writes and obfuscate contact info.
- Configure log rotation and retention windows; document deletion flows.

## Release process
- CI template in `ci/github-actions.yml` runs lint + tests + evaluation.
- Require manual approval before production promotion; keep `models/` versioned.

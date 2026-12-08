# Deployment Readiness and Operational Gaps

Before a controlled beta or production claim:
- Separate development, test and per-identity investor Qdrant collections; never reuse legacy/smoke collections.
- Verify approved corpus manifests and negative cross-identity tests.
- Verify live generation only with approved content and credentials.
- Configure TLS, trusted ingress, secret management, least privilege, observability and rate limiting.
- Review every processor's data location, retention, deletion, training and transfer terms.
- Implement tested backup/restore, revocation/deletion and incident response.
- Replace or constrain process-local job/media stores before horizontal scaling.
- Run browser E2E for sync, identity switching, interruption, cancellation, revocation and fallback.
- Obtain counsel/owner approval for corporate, IP, privacy, participant and commercial arrangements.

Core's /live, /health and /ready endpoints have different meanings; process liveness does not establish dependency readiness. A provider configuration flag does not prove a successful provider session.

# Testing and Runtime Evidence

## Reported baselines (not rerun here)
- The 6 Dec Knowledge Hub context reports Core 272 tests and Investor 33 tests.
- A 4 Dec Engineering Acceptance Report lists Core 263 and Investor 30; synthetic Core/Investor subprocess E2E was blocked on HTTP health.
- Historical Sprint 1 reports 71 tests, 8 public-source documents, 24 UDVs and six queries that all reached Category B under development configuration.

These counts cover different revisions/scopes and must not be collapsed into one result. This Hub review did not run the local application suites.

## What automated tests exercise
Core suites cover source governance, ingestion validation, retrieval filtering/isolation, MCG classification, Category C suppression, MRM and provider contracts. Investor tests cover auth/session, limits, proxying, sanitisation and mocked media adapter behaviour.

## What they do not establish
- Owner approval of personal/canonical sources.
- Real-corpus factual accuracy or claim/locator support.
- Live OpenAI generation.
- Participant voice/likeness permission.
- Live provider-backed synchronized browser playback.
- Production hosting, privacy/processor contracts, retention/deletion and backup/restore.
- Formal owner acceptance of each phase.

A valid acceptance record states commit, command, environment, corpus manifest/version, test count, real vs synthetic data and provider calls, with limitations.

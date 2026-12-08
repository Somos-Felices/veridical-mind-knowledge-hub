# Four Identity Governance — Evidence Index

## Implementation
Core IdentityResolver accepts four logical identity keys and requires distinct corpus, permission and disclosure configuration; missing/invalid configuration fails closed. The Investor UI/readiness mapping is server-side; the client selects only a logical identity key. Retrieval filters use exact corpus identity and approved/demo permission state.

## History and source evidence
Core IdentityResolver and avatar orchestration paths; tests/unit/test_retriever_corpus_isolation.py; tests/acceptance/test_avatar_core_authority_endpoint.py; Investor README/server readiness mapping; 6 Dec Master Blueprint SRC-00044; 8 Dec staging WhatsApp report for Cristian-related canonical records only.

## Remaining gaps
No evidence of four approved production corpora or four fully accepted identities. No evidence that the 150 canonical staging records represent Karen, Demian or Marcela. Do not treat shared backend support as participant onboarding.

# Requirement-to-Evidence Map

| Requirement | Code/source evidence | What remains to prove |
|---|---|---|
| Fail-closed source eligibility | Core src/micd/source_registry.py, corpus.py, ingestion validation tests | Real approved manifest and isolated ingestion run. |
| Immutable source version and locators | corpus_ingestor.py and MICD models/docs | Approved corpus with full traceable source/version/locator chain. |
| P01–P10 exclusion | OWNER_EXCLUDED_SOURCE_IDS and registry validation; owner instruction | Ensure transcription, indexing, memory, dashboard and external connectors enforce the same exclusion. |
| Identity/corpus isolation | Core IdentityResolver, Qdrant filters, retriever isolation tests | Live per-person corpus configuration and negative cross-corpus tests. |
| Retrieval relevance | src/mrec/retriever.py and ir.py | Real-source retrieval coverage, counterevidence and citation/claim support. |
| A/B/C decision | src/mcg/classifier.py, answerability.py, gateway.py | Real-corpus calibration and acceptance. |
| Category C suppression | Gateway and unit tests/test_category_c_suppression.py | Real provider boundary: zero LLM, TTS, renderer and playback calls. |
| Claim/evidence citations | MICD claim/locator models, QueryService and serializer | Approved source/locator map and citation accuracy benchmark. |
| MRM audit | src/mrm/logger.py | Deployment retention, access, redaction and operations review. |
| Voice/avatar | Core adapters and Investor media contract | Participant rights, provider terms, live browser session and synchronization. |
| Four identities | Core identity resolver and Investor readiness states | Separate consent, approved corpus, identity mapping and acceptance for each person. |
| 150-record staging | 8 Dec WhatsApp report, SRC-00019 and SRC-00089–SRC-00106 | Local staging not independently inspected here; owner approval of evaluation subset pending. |
| Carey pilot | 6 Dec discussion/email | No partner agreement or data permission evidenced. |
| Privacy/production | Security/deployment docs | Processor agreements, hosting, retention/deletion, backup/restore and incident controls. |

## Evidence interpretation
A code path is not evidence of production operation. Unit tests cover only specified properties and fixtures. A synthetic Qdrant test does not prove private autobiographical corpus behaviour. A message reporting local staging does not mean the GitHub reviewer ran that staging system.

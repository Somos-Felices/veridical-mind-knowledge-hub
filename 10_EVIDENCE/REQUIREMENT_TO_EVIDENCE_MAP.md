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

## 9 December 2026 — post-merge integration and provider update

## 9 December integration evidence addendum

| Requirement | New evidence | Remaining proof |
|---|---|---|
| Core local provider transport | PR #7 merged at `fa05fb82c046d8f6f63020c5270f361008d8ee24`; Core CI + Secret Scan successful; loopback proxy bypass and redirect rejection covered | Live model run with approved staged records and redacted trace |
| Investor/Core timeout | Investor PR #4 merged at `9c7aa5e334351d778e103a272d7257e8d96e1fae`; local Investor suite reported 34/34 passing | Positive real-corpus browser journey |
| Synthetic integrated generation | OpenAI synthetic E2E passed for Cristian and Karen synthetic identities; cross-corpus, refusal, revocation and cleanup checks passed | Does not replace private-corpus factual evaluation |
| Real-corpus P0 | 104+46 staging reported locally; canonical line hashes reported 104/104 and 46/46 | Fresh real-evidence A/B/qualified/C run, 20-case benchmark, claim/source locator review and owner sign-off |

Evidence grades remain separate: remote GitHub checks are verified remotely; local test and staging reports are engineering-reported; synthetic E2E is not real-corpus acceptance.

## 9 December historical local A/B/C trace addendum

The 7 December local session records a real-staging A/B/C Core run against the then-existing 150-point collection using a deterministic local extractive adapter (no external provider):
- A trace: `81b294f8-0eab-473f-bb62-6845cc96ac06`
- B trace: `90524428-58a0-4c38-916d-14f3b8870738`
- C trace: `165fb519-afa6-4a43-b993-44dc5a828586`

Evidence grade: **AGENT-REPORTED historical local execution**. The accessible session record does not include raw trace payloads, exact test questions, output text or the per-claim source/locator associations. The same session states that a first A probe returned B and was narrowed; a later Qdrant timeout occurred after A/B outputs were captured.

A later 7 December governance reconciliation reset all 150 points to pending/unverified/rights-pending while preserving `ADMIN_PRIVADO`; regular approved-only retrieval then returned zero, and the diagnostic retriever did not call the Gateway. Therefore these historical traces are valid evidence that the local decision pipeline was exercised at that earlier checkpoint, but are **not** final accepted real-corpus A/B responses under the corrected source lifecycle. Re-run only with Cristian's currently approved first-person subset and preserve exact redacted source/locator traces.

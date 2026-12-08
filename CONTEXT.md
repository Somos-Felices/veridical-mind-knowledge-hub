# VERIDICAL MIND — PROJECT CONTEXT

**Last Updated:** 2026-12-08T19:42:30+05:30
**Project Owner / Founder:** Cristian José Núñez Gana
**Technical Lead:** Yashas Sadananda
**Entities:** Veridical Mind SpA (operating), Veridical Vault SpA (IP holding), Asociación Cultural Somos Felices

## 1. What Veridical Mind Is
Veridical Mind is an evidence-governed human identity and knowledge-preservation platform. Its initial proving ground is four independently configured conversational digital identities: **Cristian José Núñez Gana**, **Karen Neumann**, **Demian Müller**, and **Marcela Thais**.

The core thesis is that realistic faces and voices are not the enduring moat—the moat is **pre-generation evidence governance**: source preservation, claim/evidence traceability, contradiction/correction management, identity-level isolation, explicit uncertainty/abstention (Category A/B/C), and provider independence.

## 2. Current Architecture & Repositories
- `veridical-mind-core` (84 commits, FastAPI/Python, Qdrant, `fastembed`): Identity isolation, retrieval, NLI evidence support, abstention, provider-neutral voice/avatar job lifecycle contracts. Reported 272 passing tests (as of 2026-12-06).
- `veridical-mind-investor-demos` (14 commits, Node.js/React): Four-avatar frontend, pre-ingestion readiness mode, protected media streaming. Reported 33 passing tests (as of 2026-12-06).
- `somos-felices-site` (13 commits): Public site (public patent disclosures removed in commit `3080bcc0`).

## 3. Active Milestones & Workstream Statuses
- **Core (`WS-CORE`):** `implemented_and_tested` (synthetic/unit tests; live real-corpus E2E pending).
- **Voice & Avatar (`WS-VOICE-AVATAR`):** `contracts_implemented_live_e2e_blocked` (provider-neutral adapters & job lifecycle implemented in `1d66a757` / `7cc5b7d5`; live paid provider E2E blocked on consent, keys, real assets, browser E2E).
- **Real Corpus (`WS-REAL-CORPUS`):** `dry_run_ready_real_ingestion_pending` (R1 ZIP `Corpus_KittyKills_2026-12-06_14-57_Asia-Makassar_R1.zip` not yet ingested).
- **Four Identities (`WS-FOUR-IDENTITIES`):** `backend_ready_corpus_pending`.
- **Legal & IP (`WS-LEGAL-IP`):** `active_verification_required`.

## 4. Critical Blockers
1. `BLK-REAL-CORPUS`: Actual R1 knowledge ZIP not yet ingested/validated.
2. `BLK-LIVE-PROVIDER`: Live voice/avatar provider E2E not yet verified.
3. `BLK-PRIVACY-CONTRACTS`: Production hosting, processor contracts, and retention plan pending.

## 5. How to Retrieve Detailed Memory
- Run `python 16_AUTOMATION/memory_cli.py status` or `search <query>`
- Connect via local MCP server: `python 16_AUTOMATION/mcp_server.py`
- Open `14_DASHBOARD/index.html` in a browser.

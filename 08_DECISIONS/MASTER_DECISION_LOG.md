# Master Decision Log

| Decision | State | Content | Evidence / caveat |
|---|---|---|---|
| Evidence-state discipline | Confirmed project rule | Implemented, tested, integrated, live-verified and accepted are separate states. | 6 Dec blueprint and Knowledge Hub instructions. |
| Provider-neutral adapters | Implemented at contract level | Keep voice/avatar providers behind replaceable adapters; Core remains answer authority. | Core 1d66a757, Investor 7cc5b7d5; no live provider acceptance. |
| OpenAI Core generation default | Implemented in Core main 12 Dec | OpenAI API is the default model-generation provider; Ollama is explicit local opt-in. This is a provider-selection decision, not blanket source-transfer or Investor permission. | Core PR #35/#36; 96bc35a702f85b9b4eeefc2154f017a0a93c655e; source-specific and owner-evaluation scopes remain separately enforced. |
| P01–P10 exclusion | Owner instruction | P01–P10 excluded from inspection, indexing, retrieval and demos. | POC scope addendum and Core source registry. |
| Canonical staging only | Founder-confirmed 6 Dec | 104 BIO + 46 testimony package staging only, ADMIN_PRIVADO, no external API or third-party transfer. | WhatsApp and SRC-00019, SRC-00089–SRC-00106. |
| NULL correction targets | Founder-confirmed 6 Dec | Eight correction rows retain NULL target BIO; do not force-map. | SRC-00090 and WhatsApp. |
| Miami variants unresolved | Founder-confirmed 6 Dec | Six Miami variants stay open questions, not confirmed corrections. | SRC-00093. |
| Inferred correction links pending | Founder instruction 6 Dec | Six editorially inferred links await human review. | SRC-00099. |
| Original ZIPs audit-only | Founder-confirmed 6 Dec | ZIPs under 06_ARCHIVOS_ORIGINALES_NO_INGESTAR are audit copies, not new facts to index. | SRC-00107 and package records. |
| Carey public-source pilot | Proposal/discovery | One practice area, public sources and lawyer-designed evaluation proposed; not signed. | 6 Dec communication. |

## Open decisions
- Exact local source-ID manifest and exclusion proof for the 9 Dec owner-approved first-person testimony evaluation batch.
- Controlling release class/date.
- Approved corpus manifests per identity.
- Provider choice is now OpenAI API for Core model generation; API usage budget and source-specific external-processing permissions remain separately governed.
- Voice/likeness rights and provider retention terms per participant.
- Production hosting, region, processor agreements, retention/deletion and backup policy.
- Patent/PCT/assignment/entity status verified by counsel.
- Carey pilot scope, legal owner, source list, security and budget if partner interest is confirmed.

A decision is not closed because a task or document exists. Record who approved what, when and with which evidence.


## 9 December 2026 founder updates

- **Scoped evaluation approval — confirmed:** Cristian authorised private local evaluation of his direct first-person testimony records only. The 11 inherited unvalidated records, sensitive child/family/third-party material, unresolved corrections and Miami variants are excluded. All material remains ADMIN_PRIVADO; no external APIs. This does not cover all 150 records or production/external processing. Evidence: `COMMS-2026-12-09-01`.
- **Payment commitment — promised, receipt unverified:** Cristian said he would send $150 for the current month; the payment category and any continuing terms are unspecified. Evidence: `COMMS-2026-12-09-01`.
- **Company/legal formalisation — founder-stated plan, not executed:** Cristian is arranging legal funding/advice for both companies, shareholder structure, Yashas's formal inclusion and paperwork. Do not infer legal formation, employment, equity or executed agreements. Evidence: `COMMS-2026-12-09-01`.

## 9 December 2026 — post-merge integration and provider update

- **Core local Ollama path — merged:** PR #7 squash-merged to Core `main` at `fa05fb82c046d8f6f63020c5270f361008d8ee24`; Core CI and Secret Scan passed on the merge commit. Ollama loopback transport bypasses environment proxies and rejects redirects. This adds a provider option; it does not prove a real-corpus evaluation.
- **Investor timeout — merged:** PR #4 merged at `9c7aa5e334351d778e103a272d7257e8d96e1fae`; PR #5 closed as duplicate.
- **Synthetic OpenAI E2E — passed:** two synthetic identities generated responses through the isolated Core/Investor path; isolation, refusal, session/source revocation and cleanup checks passed. No private canonical records were used.
- **Provider choice — updated, relayed by Yashas:** Cristian has since confirmed that any suitable LLM/provider is acceptable for proceeding with the planned P0 evaluation. This supersedes the earlier provider restriction for that evaluation. Preserve `ADMIN_PRIVADO` and source-level exclusions; do not infer a permission reclassification or production/public-release approval.

### Still open
- Real-corpus A/B/qualified-inference/abstention benchmark and claim-to-source trace review.
- Full positive Investor browser journey against the real staged corpus.
- Local record-scope/exclusion manifest and redacted execution evidence.
- Formal P0 acceptance and confirmation of the founder walkthrough date.


## 12 December 2026 — OpenAI default and execution guard

OpenAI API is the selected Core model-generation provider by default; Ollama is not the default. Core main PR #35/#36 is integrated and its PR checks passed (460 and 461 tests respectively; Secret Scan passed). The exact owner-evaluation provider reference can authorize OpenAI only within its validated source-line scope. No general source permission or Investor audience is inferred. See `2026-12-12_OPENAI_GENERATION_DEFAULT_AND_DATA_GUARD.md`.

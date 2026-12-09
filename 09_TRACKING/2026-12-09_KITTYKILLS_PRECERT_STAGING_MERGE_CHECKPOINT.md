# KittyKills PRECERT V1 — staging importer merge checkpoint

**Checkpoint:** 9 December 2026, 18:58 IST  
**Founder instruction:** Cristian's 9 December message authorises ingestion of 104 canonical BIOs and 46 preserved testimony extracts into staging only. It expressly forbids external API processing with this data, access-level changes, and treating five original ZIPs as new facts.

## Core integration — merged

Core PR #17, [P0: add verified KittyKills PRECERT staging importer and acceptance battery](https://github.com/Somos-Felices/veridical-mind-core/pull/17), is merged to `main`.

- Merge commit: `c281a691d378f4449a2ccac7557d64d621877b97`.
- PR-head Core CI: **363 passed**; compile, dependency consistency and patch whitespace passed.
- PR-head Secret Scan: **success**.
- Merge-commit Core CI and Secret Scan: **success**.
- PR #16 was closed unmerged as an earlier duplicate; #17 is the authoritative merged implementation.

Merged implementation:
- `scripts/run_kittykills_precert_staging.py` reconstructs the 96,183-byte runner from 28 gzip code shards. CI test checks exact source byte length and SHA-256: `933c621203a906a1a5e6e82bcc9d1bbf1e9ac8d85605a696a6058fd91fc51e1d`.
- `scripts/RUN_KITTYKILLS_PRECERT_STAGING_V3_20261209.ps1` prepares a clean dedicated worktree from Core main; it does not reset the user's main checkout.
- `src/micd/corrections.py` adds typed immutable correction and unresolved-Miami-variant models with anti-promotion invariants.
- Tests cover NULL-target preservation, inferred-link non-promotion, archive-verified-but-unapproved mapping, non-application, Miami variant separation, and runner payload integrity.

## Data mapping and hard safety constraints

The local runner validates the PRECERT outer ZIP and all 24 package-manifest entries; checks the five embedded original audit ZIPs by byte count, SHA-256 and ZIP CRC; validates 104 unique BIO records, 46 testimony extracts, original JSONL-line hashes, and 104 BIO traceability rows.

| Package material | Treatment |
|---|---|
| 104 canonical BIOs | Core source + pending claim + source locator + claim-source link |
| 46 preserved testimony extracts | Core source + pending claim + source locator + claim-source link |
| 15 correction records | Typed private correction registry |
| 8 NULL correction targets | Remain NULL |
| 6 inferred correction links | Candidate-only, unresolved |
| 1 archive-verified relation | Mapped to its Core claim but still unapproved and unapplied |
| 6 Miami variants | Separate unresolved non-correction registry, target NULL |
| 14 questions / 19 modules / 104 traceability rows | Private sidecar; not indexed as new facts |
| 5 original ZIPs | Hash/CRC audit only; not indexed as new facts |

All 150 staged source records remain `ADMIN_PRIVADO`, unapproved, rights-pending, verification-unassessed, lifecycle-pending, with no public permission, no demo permission and no external-processing permission. The four-identity Investor resolver is not modified. No source status or permissions are promoted.

## Acceptance battery included in the local runner

The importer is pinned to a new local collection `vm_cristian_precrt_staging_20261209` and corpus ID `cristian-kittykills-precert-stage-20261209`. It refuses any other collection and refuses a collision with configured Core or Investor collections.

Checks included:
1. Package ZIP/manifest/nested audit ZIP/source-line/traceability integrity.
2. Deterministic source, claim, locator and Qdrant point mapping.
3. Staging collection content-integrity check and repeat-upsert idempotency.
4. Real staged-source scope/ablation probe.
5. Core `CorpusIngestor` / `QdrantRetriever` revocation lifecycle probe on a synthetic in-memory fixture; no real Cristian record is revoked.
6. Local baseline-versus-multilingual embedding comparison.
7. Bilingual reviewed-facet NLI / Gateway routing with a local recording stub; no real LLM generation.
8. Investor retriever audience-control check; unapproved ADMIN_PRIVADO staging evidence must return zero results.
9. Before/after counts for the existing Core and Investor collections.
10. Private local acceptance report and correction registry export below a git-ignored output folder.

The Python runner reads only `QDRANT_URL`, `QDRANT_API_KEY`, and the configured collection names from the existing local Core `.env`. It accepts only loopback HTTP on port 6333. It blocks non-loopback DNS/socket traffic and forces Hugging Face/Transformers offline mode. It does **not** read or use OpenAI/Ollama keys. External API calls and generation-provider calls are zero.

## Runtime status — not falsely marked complete

**Repository implementation and CI are complete. The actual Windows staging ingestion/acceptance run has not yet been executed from this Hub checkpoint.** It requires the user's local Docker/Qdrant loopback and cached baseline FastEmbed, multilingual FastEmbed and multilingual NLI models. Missing local models fail before any Qdrant mutation. The importer must be executed with `--apply` after those preflight checks succeed.

A successful run will write a private report named `precert_staging_acceptance_report.json`, plus private Core manifest and correction registry exports, under:
`veridical-mind-core/data/intake/cristian/private_eval_runs/kittykills-precert-stage-20261209/`.

The benchmark's 20 cases / 43 reviewed facets are the already-existing five-testimony diagnostic slice, not 150 new gold Q/A labels. The local recording adapter proves route/gating behaviour only; it does not certify factual answer quality, live OpenAI generation, avatar playback, the production Investor browser journey, or formal P0 founder acceptance.

## Next evidence to attach

After local run: record the exact Core main SHA, package SHA-256, collection point count, model cache/preflight evidence, all PASS/FAIL statuses, private report SHA-256 and any failure details. Keep raw private Q/A, source text, embeddings and traces local and git-ignored. Do not send raw traces through ordinary email or commit them; Cristian's requested secure transfer still requires a separate agreed secure channel and receipt.

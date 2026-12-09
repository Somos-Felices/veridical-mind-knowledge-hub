# KittyKills PRECERT staging implementation checkpoint — 9 December 2026

## Founder instruction and boundary

Cristian's latest instruction authorises the 104 canonical BIO records and 46 preserved testimony extracts to be ingested into staging only. It expressly prohibits external API calls with this package, access-level changes, and indexing the five ZIP originals as new facts.

This checkpoint implements that staging path. It does not broaden source rights, consent, approval, verification, audience access or production permissions.

## Repository implementation

Core PR #17 was merged to `main` as `c281a691d378f4449a2ccac7557d64d621877b97` on 9 December 2026.

- Core CI: **363 passed**; compile, dependency consistency and whitespace checks passed.
- Full Git history Secret Scan: **success**.
- The old draft implementation PR #16 was closed; PR #17 is the merged implementation.
- The private PRECERT package itself, JSONL records, testimony, answers and traces were not committed to Git.

Merged components include:
- deterministic, offline PRECERT staging importer and Windows runner;
- typed correction registry and separate unresolved Miami-variant model;
- pinned package/source-shard integrity test;
- package verification, mapping and staging acceptance documentation.

## Exact staging behaviour

- Dedicated Qdrant collection: `vm_cristian_precrt_staging_20261209`.
- Dedicated corpus: `cristian-kittykills-precert-stage-20261209`.
- 104 canonical BIO records plus 46 preserved testimony extracts are mapped to Core source, pending claim, locator and claim-source-link models.
- All sources remain `ADMIN_PRIVADO`, unapproved, pending rights/verification/lifecycle, and without public/demo/external-processing permissions.
- Five original ZIP files are hash/CRC-audited only and never indexed as independent facts.
- 15 corrections remain non-mutating: eight NULL targets remain NULL, six inferred relations remain unresolved/candidate-only, and the one archive-verified relation is mapped for traceability but is unapproved and unapplied.
- Six Miami variants remain a separate unresolved record type with NULL targets.
- Research questions, modules, correction prose and archive inventories remain private sidecar/audit data, not new indexed facts.

The staging runner forces Hugging Face offline mode, blocks non-loopback DNS/socket access from the Python process, uses local CPU embedding/NLI components and a local recording generation adapter, and reads only the loopback Qdrant settings from Core's local `.env`. It does not read or use OpenAI or Ollama credentials. It asserts the Core main and Investor collections are unchanged.

The acceptance battery covers ZIP/manifest hashes and CRCs, record counts and source-line hashes, schema/lineage mapping, deterministic Qdrant staging IDs, idempotency, source ablation, synthetic in-memory source-revocation lifecycle behaviour, bilingual embedding comparison, facet-NLI/Gateway pre-generation routing, audience-control rejection, and unchanged non-staging collections.

## What has not happened yet

**The local Windows staging run has not yet been executed.** The CI run verifies repository code and test suite; it cannot access the operator's loopback Qdrant or local private ZIP. The one-command Windows launcher was prepared to assemble the user's existing local package, 20-case/43-facet mappings and merged Core runner, then execute the offline staging acceptance battery.

No result is claimed for Qdrant staging ingestion, idempotency readback, ablation, bilingual evaluation or the real local audience-control checks until that Windows runner reports success.

The prior five-source OpenAI facet evaluation (20/20 executions, 17/20 category matches, macro-F1 0.8564, zero Category-C false-safes) remains a separate historical diagnostic. It does not authorise OpenAI processing of the 104+46 PRECERT package and is not evidence that this new staging battery has run.

## Acceptance status

- Core repository implementation: **merged and CI-verified**.
- PRECERT package integrity: **verified in the earlier local package-inspection report** (outer ZIP 1,714,247 bytes; SHA-256 `15b08fabaf95776a513fd917753dce57743735177a67af90ff39b941f355fd99`; 24/24 package-manifest entries and 5/5 embedded audit ZIPs verified).
- Local 104+46 Qdrant staging ingestion and acceptance battery: **awaiting Windows execution**.
- Human review of case answers, evidence, claims and locators: **open**.
- Positive, authenticated Investor browser journey with appropriately approved audience permissions: **open**.
- Formal P0 owner acceptance and shareholder milestone disposition: **open**.

Do not report P0 as 100% complete or formally accepted until the local runtime evidence, manual review and founder disposition are recorded.

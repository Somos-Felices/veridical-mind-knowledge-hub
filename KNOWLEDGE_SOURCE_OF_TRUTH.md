# Knowledge Source of Truth

## Authority hierarchy
1. Current explicit owner decisions and permissions.
2. Structured records in 17_STRUCTURED_MEMORY/records/master_records.json.
3. Current application source, tests, CI/runtime evidence and commits.
4. Dated specifications, plans, communications and reports.
5. Preprocessed derivatives linked to originals.
6. Summaries and dashboards.

A summary is not stronger than its evidence. A test applies only to its scope and environment. A communication can prove someone reported progress, not that a reviewer independently verified runtime.

## Recency and conflicts
- Prefer later explicit owner decisions but preserve earlier decisions as history.
- Prefer current code/CI/runtime over stale design docs for implementation status; record conflicts.
- Do not equate unit tests with real-corpus acceptance.
- Do not conflate the R1 audit-copy archive with the 150-record canonical staging report.
- Do not close approval blockers without written approval.

## Key source IDs
- SRC-00044: 6 Dec Master Blueprint.
- SRC-00038: 6 Dec Strategic & Technical Assessment.
- SRC-00016: FMT Avatar Master Corpus V2.
- SRC-00015: Yashas independent Sep technical proposal.
- SRC-00052: founder confidential technical memo, NDA/patent-sensitive.
- SRC-00019: canonical pre-certification package.
- SRC-00089–SRC-00106: canonical BIO/testimony/correction/question/variant/schema/validation artifacts.
- SRC-00107: R1 original ZIP inside audit-only folder; do not re-ingest.
- SRC-00055: WhatsApp ZIP; readable export is under 20_PREPROCESSED_SOURCES/COMMUNICATIONS/.

## 8 Dec staging report
A WhatsApp message at 18:09 on 8 Dec reports 104 BIO + 46 testimony records reconciled/preserved and locally retrievable in isolated staging; security/regression runs reportedly passed; a defined subset awaited Cristian's approval for private local answer evaluation. All records remain ADMIN_PRIVADO and no external API use was authorised. This is engineering-reported, not independently verified by this GitHub review.

## Search database freshness
SQLite FTS5 is a generated snapshot. A GitHub Markdown/JSON change does not mutate a downloaded database. After record/text changes, rebuild the DB locally, verify records_fts against JSON count and documents_fts against intended processed sources, run CLI validation and regression tests. Until refreshed, retrieve new information from current Markdown/JSON.

## Security
P01–P10 are excluded by owner instruction. ADMIN_PRIVADO data remains local/restricted; no external transfer without new explicit approval. A private GitHub repo does not automatically authorise every connected AI provider to receive every record.

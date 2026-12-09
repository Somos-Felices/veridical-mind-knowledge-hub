# Source Coverage and Gaps

## Repository-visible counts
- Source catalogue: 2,027 data rows.
- Processing ledger: 10,550 data rows: 5,553 INDEXED, 4,964 COPIED, 33 REVIEW_REQUIRED.
- Git-tracked preprocessed folder: 92 files at the last recursive tree inspection (88 document-derived text files, three communication text exports and one media metadata JSON; alternate versions/duplicates exist).
- SQLite FTS5 snapshot previously reported 5,645 document rows and 20 structured record rows. This is an earlier generated build; new Markdown/JSON changes require local re-indexing.

## These stages are distinct
- Discovered: inventory record exists.
- Copied: original bytes preserved in local package.
- Extracted: readable derivative exists.
- Indexed: text searchable in FTS.
- Analysed: content was reviewed for facts/decisions/requirements.
- Reconstructed: content linked to chronology, workstreams, decisions and evidence.

An index row does not prove analysis. A copied binary is not a cloud-readable derivative.

## Known gaps
1. 33 items were marked review-required; includes three media items with FFprobe metadata only and oversized text.
2. Three audio/video items have no full transcript in this Hub.
3. All mails extracted text is a short stub, not a complete mailbox/thread record.
4. P01–P10 are intentionally excluded.
5. 8 Dec 150-record staging is a WhatsApp engineering report; local staging DB is not in Git and was not independently inspected.
6. R1 original ZIP is under 06_ARCHIVOS_ORIGINALES_NO_INGESTAR as audit copy, not a fresh ingest target.
7. Earlier workspace report identified a 7.72 GB Drive archive and other package dependencies not present in the then-authorised roots; current availability is unverified.
8. Local raw originals under 01_ORIGINAL_SOURCES are excluded from Git.

## Policy
When source is missing, excluded, unprocessed or restricted, record that status. Do not infer contents from filename or metadata. Do not mark DISCOVERED as fully processed.


## 9 Dec 2026 incremental intake

A new append-only intake note records `SRC-02028`, the one-page Gili Eco Connect PDF supplied in the conversation. Its SHA-256 is recorded in the associated inbox note. The PDF's content was reviewed and summarised, but the original binary was not copied into this Git commit; the source remains the original conversation attachment. Do not count it as part of the existing 2,027-row source catalogue or 10,550-outcome processing ledger.

The same date's founder approval is recorded as redacted communication derivative `COMMS-2026-12-09-01`. Raw WhatsApp screenshots and voice-note binaries are not committed. This intake does not resolve the incomplete All mails extraction or any pre-existing source coverage gap.

# Data and Evidence Model

A source can prove that a statement was made without proving the statement true. Retrieval relevance does not establish claim entailment. The system must keep original source, immutable version, locator, claim and evidence relation separate.

## Conceptual entities
- Source: identity, owner/author, date, type, language, rights, provenance, sensitivity and digest.
- SourceVersion: immutable content version and transformation lineage.
- Locator: page, section, paragraph, timestamp or repository path in a specific version.
- UDV/evidence unit: semantic unit linked to a SourceVersion, locator and claims.
- Claim: bounded proposition with attribution, temporal scope and lifecycle state.
- ClaimSourceLink: typed support, contradiction, qualification or contextual relationship.
- CorpusManifest: identity-specific corpus, source allowlist, permissions and approval.
- Session/Trace: request, decision, source references and redacted audit information.

## Lifecycle states
The Core schemas distinguish source states such as APPROVED, PENDING_APPROVAL, UNVERIFIED, EXCLUDED_BY_OWNER, REVOKED and SUPERSEDED. Claim states include DOC_EVENT, DOC_STATEMENT, FOUNDER_RECOLLECTION, EXTERNAL_EVIDENCE, PROPOSAL, UNVERIFIED, DISPUTED and REJECTED. Preserve these states rather than flattening them into "fact".

## Transformation lineage
OCR, transcription, translation, redaction, normalization and editorial correction can change meaning. Preserve the original, transformation version/tool, offsets/locators and human-review status. A derivative never silently replaces the source.

## Governance invariants
Check owner exclusion before source open/chunk/embed; require approval, rights and corpus identity; keep claim/source/locator relationships; link duplicates/derivatives rather than treating them as independent corroboration; never infer consent from receipt of a file; keep ADMIN_PRIVADO data local and restricted.

# Retrieval and Information Relevance — Decisions and Constraints

The client cannot choose arbitrary corpus IDs or source filters. Exact corpus, approval status and demo permission are server-side. Revoked/superseded source/claim states are excluded. Retrieval similarity is not entailment or factual reliability. Model/dimension changes require re-indexing and a new validated collection rather than silent mixing.

## Open decisions/dependencies
Approved source subset and corpus; dedicated collection; embedding model/version/dimension lock; independent evaluation questions and source locators; retrieval recall/precision and counterevidence analysis; latency and failure-mode evidence; negative cross-corpus test.

Any change to permission, corpus identity, source approval or status requires explicit owner approval and a versioned record.
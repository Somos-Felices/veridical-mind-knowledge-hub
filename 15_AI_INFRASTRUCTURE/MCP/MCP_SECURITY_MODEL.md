# MCP Security Model

- Default to read-only retrieval.
- Constrain file/system access to the Hub root; do not expose a general machine filesystem browser.
- Enforce P01–P10 exclusion before search, transcriptions, indexing and memory updates.
- Keep ADMIN_PRIVADO data local and restricted; no external API/provider transfer without explicit owner approval.
- Do not treat a tool request as approval. Propose, validate, obtain human approval, then commit.
- Do not expose credentials, raw personal media, sensitive biography or patent-sensitive implementation details through general search.
- Remote transports require TLS, authentication, authorization, audit, rate limiting and revocation.
- Private GitHub does not authorise every AI vendor to process all repository contents.
- Review actual MCP tool handlers before describing read/write capabilities; docs must match code.

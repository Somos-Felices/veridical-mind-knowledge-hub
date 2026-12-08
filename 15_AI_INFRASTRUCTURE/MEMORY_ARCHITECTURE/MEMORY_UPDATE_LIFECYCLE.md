# Memory Update Lifecycle

1. Drop new files in `18_INBOX/NEW_DOCUMENTS/` and run `python 16_AUTOMATION/memory_cli.py ingest`.
2. Propose authoritative record changes via `python 16_AUTOMATION/memory_cli.py update --target-id <ID> --status <STATUS> --note "<REASON>"`.
3. Proposals are written to `18_INBOX/PENDING_REVIEW/` with `"approved": false` until human approval.

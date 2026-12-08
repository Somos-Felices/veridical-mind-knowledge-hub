# Contributing to Veridical Mind Knowledge Hub

1. Read `CONTEXT.md` before making any changes.
2. Never overwrite historical records in `17_STRUCTURED_MEMORY/records/master_records.json`; use `supersedes` / `superseded_by` links.
3. Propose updates via `python 16_AUTOMATION/memory_cli.py update --target-id <ID> --status <STATUS> --note "<REASON>"`.
4. Run `python 16_AUTOMATION/validation/test_memory_system.py` before committing.
5. Never commit secrets, `.env` files, or `P01`–`P10` restricted correspondence.

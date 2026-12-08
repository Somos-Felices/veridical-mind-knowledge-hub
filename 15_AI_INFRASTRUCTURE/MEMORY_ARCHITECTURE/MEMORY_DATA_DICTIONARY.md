# Memory Data Dictionary

Schema: `17_STRUCTURED_MEMORY/schemas/record.schema.json`.
- `id`: Stable identifier (e.g. `WS-VOICE-AVATAR`, `INST-AVATAR-01`, `DEC-PROVIDER-NEUTRAL`, `BLK-LIVE-PROVIDER`).
- `record_type`: `workstream | instruction | decision | milestone | blocker | timeline_event | evidence | repository`.
- `confidence`: `founder_confirmed | source_documented | engineering_reported | implemented | automated_tested | integrated | live_verified | formally_accepted | proposed | unverified | superseded`.
- `supersedes` / `superseded_by`: Links preserving historical decisions.

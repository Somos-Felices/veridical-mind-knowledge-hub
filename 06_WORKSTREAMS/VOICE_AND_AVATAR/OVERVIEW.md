# Voice and Avatar — Overview

## Purpose
Render an approved Core response through participant-authorised voice/visual assets while preserving identity disclosure, evidence authority, consent, session isolation and synchronization. A provider is a renderer, not a source of knowledge or an answer authority.

## Implementation
Core src/avatar includes contracts, orchestrator, session, jobs, readiness, audio, provider adapters and synchronization contracts. Investor defines session-protected media paths, expiry/size controls, playback acknowledgements and browser adapter logic. Commits 1d66a757 (Core) and 7cc5b7d5 (Investor) record provider/avatar/job lifecycle contract work. The Investor production entrypoint does not register a production provider adapter.

## Current state
Provider-neutral contracts, job lifecycle and synthetic adapters exist. The Investor application documentation states its production entrypoint currently has no media provider registered and returns media unavailable/provider_not_configured. Live paid-provider E2E and synchronized browser conversation are not verified or accepted.


## 23 December 2026 — current implementation checkpoint

Core PR #94 is merged on current main and the older PR #82 is closed as superseded. The new Core code prepares a Cristian-only custom LiveAvatar LITE configuration and separate approval references; all provider flags remain disabled. Current Core CI passed 673 tests; PowerShell parser and Secret Scan passed. Investor production still has no media provider registered and returns `provider_not_configured`. This does not claim a live avatar or voice path. Remaining engineering is tracked in Core #96, Investor #26 and Core #98; owner plan access and source-register access are separate gates.

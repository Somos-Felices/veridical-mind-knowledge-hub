# Engineering Repository Inventory

## Core
Repository: Somos-Felices/veridical-mind-core  
Branch: main; current reviewed head `e92913983378945f569a67722635c4bd613a923b` (23 Dec 2026). No open PRs; draft PR #82 closed as superseded by merged PR #94.  
Purpose: FastAPI/Python Core for source governance, ingestion, Qdrant retrieval, evidence/MCG, generation control, MRM and avatar lifecycle contracts.

Key paths: src/main.py; src/micd/; src/mrec/; src/mcg/; src/service/query_service.py; src/mrm/; src/avatar/; tests/unit, tests/integration, tests/acceptance; docs/; evals/.

## Investor application
Repository: Somos-Felices/veridical-mind-investor-demos  
Branch: main; current reviewed head `4ff68136758be7011ad08a9d12709d607677d0a8` (23 Dec 2026). No open PRs; latest available CI baseline 72/72 passed and Secret Scan passed.  
Purpose: Node.js server and browser app for access-code sessions, identity readiness, request validation, Core proxying, source sanitisation and protected media route contracts.

Key paths: server.mjs; public/index.html, app.js, avatar-client.mjs and CSS; docs/ARCHITECTURE.md, CORE_INTEGRATION.md, AVATAR_MEDIA_CONTRACT.md and POC_SCOPE.md; tests and scripts.

## Public site
Repository: Somos-Felices/somos-felices-site  
Branch: main; current reviewed head `9c8de8941433a29d0d8ad2eeb333618202d552c9` (23 Dec 2026). No open PRs; site CI/audit/build and Namecheap deploy passed.  
Purpose: Separate React/TypeScript/Vite public website for Asociación Cultural Somos Felices. It is not the Core API or investor application.

## Boundary
The public site history records patent-disclosure cleanup at 3080bcc0. Do not copy protected technical details into public material. Historical commit counts are not current implementation evidence; inspect the branch head for any new task.


## 23 December 2026 — repository closeout

All four tracked repositories (Core, Investor Demos, public site, and this Knowledge Hub) were checked for open PRs: **zero open PRs**. Core PR #94, public-site PR #1/#4 and Hub PR #41/#43 are merged; Core PR #82 is closed as superseded. The canonical active issue register is `09_TRACKING/2026-12-23_REPOSITORY_ISSUE_REGISTER.md`. Remaining active work is assigned to Core #95–#99, Investor #26–#27, public site #2, and Hub #42; site issue #3 is closed after zero-vulnerability remediation.

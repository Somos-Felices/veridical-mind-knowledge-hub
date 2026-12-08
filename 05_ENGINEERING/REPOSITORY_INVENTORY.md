# Engineering Repository Inventory

## Core
Repository: Somos-Felices/veridical-mind-core  
Branch: main; inspected head 1d66a757.  
Purpose: FastAPI/Python Core for source governance, ingestion, Qdrant retrieval, evidence/MCG, generation control, MRM and avatar lifecycle contracts.

Key paths: src/main.py; src/micd/; src/mrec/; src/mcg/; src/service/query_service.py; src/mrm/; src/avatar/; tests/unit, tests/integration, tests/acceptance; docs/; evals/.

## Investor application
Repository: Somos-Felices/veridical-mind-investor-demos  
Branch: main; inspected head 7cc5b7d5.  
Purpose: Node.js server and browser app for access-code sessions, identity readiness, request validation, Core proxying, source sanitisation and protected media route contracts.

Key paths: server.mjs; public/index.html, app.js, avatar-client.mjs and CSS; docs/ARCHITECTURE.md, CORE_INTEGRATION.md, AVATAR_MEDIA_CONTRACT.md and POC_SCOPE.md; tests and scripts.

## Public site
Repository: Somos-Felices/somos-felices-site  
Branch: main; inspected head 915d7230.  
Purpose: Separate React/TypeScript/Vite public website for Asociación Cultural Somos Felices. It is not the Core API or investor application.

## Boundary
The public site history records patent-disclosure cleanup at 3080bcc0. Do not copy protected technical details into public material. Historical commit counts are not current implementation evidence; inspect the branch head for any new task.

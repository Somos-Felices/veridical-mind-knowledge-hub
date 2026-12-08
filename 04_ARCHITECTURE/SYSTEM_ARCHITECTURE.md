# System Architecture — Implementation View

## Request flow

User/browser → Investor session/auth/validation/rate limit → Core server-side identity resolution → QueryService → query embedding → Qdrant retrieval with corpus/approval/permission filters → IR ranking → answerability/MCG decision → Generation Gateway or RPA → MRM trace → sanitised response → optional authorised media adapter.

## Investor application
The Node server authenticates the access-code session, validates logical identity and question, rate-limits, proxies with a server-held Core bearer key and sanitises response/evidence. It is not the retrieval or generation engine.

## Core
FastAPI owns source/corpus resolution, retrieval, evidence decision and generation permission. IdentityResolver maps a server-accepted identity reference to distinct corpus, permission and disclosure labels. Missing or invalid bindings fail closed.

## Ingestion
MICD validates manifest metadata before opening, chunking, embedding or writing content. A source version retains provenance, approval, rights, identity/corpus, locator and claim relationships. New content creates new versions; revocation and supersession are explicit lifecycle states.

## Retrieval and answer control
MREC retrieves Qdrant candidates with server-side corpus and permission filters. IR ranks candidates. MCG decides whether generation is allowed. Category C must suppress LLM and downstream media, not merely display a refusal string.

## Monitoring and media
MRM records decision traces and operational metadata. Voice/avatar orchestration accepts only a Core-authorised response. The Investor app does not currently register a production media adapter. Process-local job/media stores are not durable across restarts or replicas.

## Runtime checks
Core distinguishes /live process liveness, /health legacy health and /ready dependency/collection readiness. A live process does not imply the approved corpus or full pipeline is ready.

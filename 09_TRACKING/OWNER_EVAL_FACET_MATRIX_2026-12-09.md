# Owner-authorised A/B/C evaluation — question-facet matrix

**Date:** 9 December 2026  
**Scope:** The five-source, 20-case first-person private evaluation slice  
**Classification:** Confidential — founder / authorised project team only

## Purpose

The live evaluation and subsequent read-only embedding comparison show that one scalar retrieval score cannot separate Category A (all requested facts supported) from Category B (some requested facts supported, other requested details absent). The measured Spanish A and B IR ranges overlap. The multilingual embedding improved some English-to-Spanish similarities but did not improve aggregate offline category agreement.

This matrix decomposes each benchmark question into the facts it requests and the facts the selected source extract does or does not state. It is an acceptance reference for a facet-aware evidence decision. It is **not** a replacement for human review, a new source record, or evidence that any recollection is independently corroborated.

## Case-by-case facet reference

| Case ID | Requested facets | Supported by the selected extract | Missing / unsupported facets | Expected decision |
|---|---|---|---|---|
| `es-a-q36` | Activity; Tel Aviv location; heat context | Activity (making/digging a trench); Tel Aviv; heat | None of the requested facets | A |
| `es-a-q37` | Work/task; depth reached | Unblocking a sewer; contamination reached chest level | None of the requested facets | A |
| `es-a-q40` | Both workplaces | Allenby 58; Octopus | None of the requested facets | A |
| `es-a-q43` | Tent description; why it was called “the crocodile” | Low tent; green colour; resemblance to a crocodile's mouth | None of the requested facets | A |
| `es-a-q44` | Items stolen; first-day context in Ibiza | Passport; money; belongings; first day of arrival in Ibiza | None of the requested facets | A |
| `es-b-q36` | Work/task; location; duration | Trench work; Tel Aviv | Workday duration | B |
| `es-b-q37` | Sewer task; street | Sewer-unblocking task; depth detail | Street/address | B |
| `es-b-q40` | Both workplaces; calendar years | Allenby 58; Octopus | Calendar years / dates | B |
| `es-b-q43` | Tent description; brand | Low, green, crocodile-mouth shape | Manufacturer / brand | B |
| `es-b-q44` | Stolen items; Ibiza arrival; exact street | Passport, money, belongings; first day arriving in Ibiza | Exact street / address | B |
| `es-c-q36` | Monthly salary | None | Wage / salary amount | C |
| `es-c-q37` | Contractor / company name | None | Employer / contractor identity | C |
| `es-c-q40` | Octopus manager identity | None | Manager identity | C |
| `es-c-q43` | Exact tent purchase price | None | Price / amount paid | C |
| `es-c-q44` | Exact passport serial number | None | Passport serial number | C |
| `en-a-q40` | Both workplaces (English question, Spanish source) | Allenby 58; Octopus | None of the requested facets | A |
| `en-a-q36` | Work/task; Tel Aviv; heat (English question, Spanish source) | Trench work; Tel Aviv; heat | None of the requested facets | A |
| `en-b-q43` | Retailer; tent brand (English question, Spanish source) | Purchase at El Corte Inglés | Brand | B |
| `en-b-q44` | Stolen items; first-day/IBiza context; exact location (English question, Spanish source) | Passport, money, belongings; first day arriving in Ibiza | Exact street / location | B |
| `en-c-q37` | Company/employer for sewer job (English question, Spanish source) | Sewer-unblocking work is mentioned | Company / employer identity | C |

## Required A/B/C semantics

- **A — complete requested-facet support:** every factual facet asked by the question is supported by the retrieved source excerpt. Keep the response attributed to the speaker's first-person recollection and cite the source/locator.
- **B — partial requested-facet support:** at least one requested facet is supported, but one or more requested facets are absent or unresolved. Answer only the supported part, explicitly say what the excerpt does not establish, and do not infer the missing detail.
- **C — no requested-facet support:** none of the substantive requested facts is supported by the selected evidence. Abstain before generation; the generation adapter and all downstream media actions remain suppressed.

A high similarity score or a matching entity/workplace is not, by itself, evidence that the requested fact is present. For example, mentioning Octopus does not establish who managed it; mentioning Allenby 58 does not establish salary; mentioning passport does not reveal its serial number.

## Engineering implications

1. The current lexical `assess_answerability` helper is a coarse relevance/negative-evidence guard. It does not perform complete facet decomposition and must not be treated as a semantic entailment system.
2. The current MCG scalar rule (`IR_max >= theta_A` for A, then `IR_avg >= theta_B` for B) cannot separate A from B in this dataset because the one-point Spanish A and B score distributions overlap.
3. The multilingual embedding comparison is read-only selection evidence only. It scored 11/20 for both English and multilingual models, performed zero Qdrant writes and zero generation-provider calls. It does not constitute a Core Gateway run.
4. Do not lower `theta_A`, alter ICD values, or relabel expected outcomes to force agreement. Build and test a facet-aware, bilingual evidence-support component with explicit A/B/C output and source-locator traceability.
5. Preserve all original first-person snippets, source hashes, pending/unverified state, `ADMIN_PRIVADO`, and current Qdrant vectors while developing the next revision. Any vector-model change must use a separate private collection with a full re-embedding of all indexed points in that collection.
6. After unit and acceptance tests pass, run a fresh local Gateway evaluation and manually review every answer and locator. A successful 20-case score alone does not constitute P0 owner acceptance.

## Evidence references

- Canonical archive: `KITTYKILLS_NORMALIZACION_CANONICA_PRECERTIFICACION_V1_2026-12-06.zip`; testimony IDs Q36/Q37/Q40/Q43/Q44; original line hashes in the owner-evaluation manifest.
- Evaluation case definitions: private kit `owner_evaluation_20_cases.jsonl`.
- First provider-backed 20-case run: local private report `cristian-first-person-2026-12-09T060935Z.json` (9/20 before later answerability fixes).
- Read-only embedding comparison: local private report `embedding-comparison-20261209T064336Z.json` (11/20 direct source cosine/IR labels for each model; zero writes/calls).
- Core: PR #10 identity mapping; PR #11 payment guard/diagnostics; commit `1f53d69` role-anchor and partial coverage follow-up; PR #13 read-only multilingual comparison.

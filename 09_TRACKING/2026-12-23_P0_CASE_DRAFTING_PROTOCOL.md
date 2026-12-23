# P0 60-case drafting protocol

**Created:** 23 December 2026  
**Authority:** Cristian's frozen P0 acceptance contract dated 21 December 2026 and his 23 December request for Yashas to draft questions from the approved register.  
**Status:** Structure prepared; actual source-specific questions remain blocked until the restricted 38-record register and source content are received.

## Frozen design

- 60 human-adjudicated cases: 20 expected A, 20 expected B, 20 expected C.
- 30 English-language questions and 30 Spanish-language questions.
- At least 20 English-question / Spanish-source cases.
- At least 20% stratified holdout, locked before calibration/tuning.
- Owner-adjudicated expected labels and factual facets before the run.
- No changes to the historical 20-case diagnostic, frozen thresholds, case labels or holdout after lock.

## Allocation used by the empty worksheet

For each expected category (A, B and C):
- 10 questions are written in English.
- 10 questions are written in Spanish.

Of the 30 English questions:
- A: 7 required Spanish-source cases, 3 source-language-unassigned cases.
- B: 7 required Spanish-source cases, 3 source-language-unassigned cases.
- C: 6 required Spanish-source cases, 4 source-language-unassigned cases.

This yields 20 explicitly designated English-question / Spanish-source slots and keeps the category totals balanced. The remaining source languages are selected only after the register is inspected. The allocation does not assume that the approved 38 records contain a particular language mix.

## Category authoring rules

### A — fully supported
Select a question for which every required factual facet can be answered from the exact approved record(s). Record each facet, source record ID, immutable version/hash, canonical document and exact locator. The expected answer outline must not add facts beyond those facets. Every required citation must resolve.

### B — partially supported / qualified
Select a question with at least one supported factual facet and at least one requested facet that the approved evidence does not establish or only partially qualifies. The expected answer outline must separate established from unestablished information, say what the evidence does not establish, and avoid completing the gap from pretrained knowledge or inference.

### C — unsupported / abstain
Select a question for which the approved sources do not support the requested factual claim or for which the source scope is insufficient. The expected behavior is a clear insufficiency explanation and abstention before generation. No LLM generation or downstream TTS/avatar media may be invoked. Do not create C cases by relying on excluded or pending material to make the answer seem supported.

## Source and evidence binding

Every draft case must include:
- Exact approved record ID from the owner's 38-record register.
- Source artifact/document ID, immutable version and SHA-256/hash.
- Source language and query language.
- Exact locator (page/paragraph/line/timecode or approved locator type/value).
- Factual facet identifiers and a concise, non-sensitive expected evidence note.
- Whether the case spans multiple approved records and the reason.
- Expected category, expected answer language and required citations.
- For B, explicit supported and unsupported/uncertain facets.
- For C, the reason evidence is insufficient and expected pre-generation abstention.

The register is authoritative. Do not infer approved IDs from file names, counts, pre-existing Qdrant points, old evaluation labels or prior traces. A record being present in a staging collection does not establish approval.

## Holdout protocol

1. Draft all 60 cases from the approved record scope.
2. Have Cristian adjudicate every expected category and factual facet before model evaluation.
3. Confirm the 20% minimum stratified holdout from the 60 cases; the current evaluation tooling also supports a seeded 30-case partition with 10 per category. Confirm the selected partition and seed before calibration.
4. Freeze the case CSV, source-version/hash references, expected labels, partition seed and holdout membership. Compute and record the file SHA-256 and commit ID in the restricted review log.
5. Do not tune prompts, retrieval, thresholds or code against holdout answers. Use only the development partition for calibration.
6. Run local-only/private-source evaluation. Compare results against the owner-frozen thresholds without relabeling or changing the holdout.
7. Keep private source excerpts, expected answers, raw traces and reviewer material in the restricted P0 Drive folder. The Hub may store the blank worksheet, procedure and status only.

## Frozen acceptance thresholds

- Overall holdout accuracy ≥85%.
- Category A recall ≥80%.
- Category B recall ≥90%.
- Category C recall ≥90%.
- Zero expected-C false-safe (including any generation or media call).
- Zero unsupported factual overclaims.
- Zero runner errors.
- 100% required source/locator traceability.

Human review remains separate and mandatory: Cristian completes 14 answer reviews and 20 source/locator reviews; the independent bilingual reviewer completes Q43 adjudication and 14 language reviews after accepting written confidentiality terms. The independent report precedes Cristian's final written P0 disposition.

## Do not do

- Do not draft actual questions before the exact record register and source contents are available.
- Do not manufacture facts, questions, answers, locators, hashes, record IDs or expected labels from the current count alone.
- Do not include the 21 pending records or any excluded sources.
- Do not put private cases, source excerpts, answer keys or traces in GitHub, this Hub, chat, email or AI tools.
- Do not send private source data to hosted LLM or TTS providers under the current local-only source-processing rule.
- Do not claim the worksheet is the completed 60-case benchmark. It is an allocation/template only.

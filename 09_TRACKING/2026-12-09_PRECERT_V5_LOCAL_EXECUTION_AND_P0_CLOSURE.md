# PRECERT V5 local execution and P0 closure ledger

**Run date:** 9 December 2026 (Asia/Kolkata; exact local execution time is not included in the retained console excerpt)  
**Owner/operator:** Yashas Sadananda  
**Classification:** Confidential — founder / authorised project team only  
**Disposition:** V5 local staging execution COMPLETE; overall P0 OPEN / NOT FORMALLY ACCEPTED.

## 1. What this run proves

The V5 Windows PowerShell transcript ends with `=== PRECERT STAGING RUN COMPLETE ===`, reports the Core revision and private report digest, then returns to the PowerShell prompt without the wrapper's non-zero-exit exception. The report itself records `EXECUTED; HUMAN REVIEW REQUIRED`. Evidence grade: operator-provided local runtime execution. The Knowledge Hub did not connect to the Windows loopback Qdrant service and did not independently re-run the operation.

| Reproducibility field | Value |
|---|---|
| Core revision | `9f75caf9efc726aea9a2abd8c5e18864a88391f3` |
| Canonical package SHA-256 | `15b08fabaf95776a513fd917753dce57743735177a67af90ff39b941f355fd99` |
| Private local report SHA-256 | `4C0FE5F8170BD77ABEDBA9079CDAC9DCA281012FFD1C57C4CC01BBF4C3A254A6` |
| Staging collection | `vm_cristian_precrt_staging_20261209` |
| Corpus ID | `cristian-kittykills-precert-stage-20261209` |
| Private report location | Local git-ignored `data/intake/cristian/private_eval_runs/kittykills-precert-stage-20261209/precert_staging_acceptance_report.json` |

## 2. Ingestion and integrity results

| Check | Local result | Assessment |
|---|---:|---|
| Package manifest | 24/24 entries verified | PASS |
| Embedded audit ZIPs | 5/5 verified; 0 indexed as facts | PASS |
| Canonical BIOs | 104 | PASS |
| Preserved testimony extracts | 46 | PASS |
| Documents / prepared points / written Qdrant points | 150 / 150 / 150 | PASS |
| Distinct source-line hashes | 150 | PASS |
| Claims / claim-source links / source locators | 150 / 150 / 150 | PASS |
| Repeated identical import | 150 before and after repeat | PASS — no point growth |
| Core main collection | 35 before / 35 after | PASS — unchanged |
| Existing Investor collection | 150 before / 150 after | PASS — unchanged |

All records remain `ADMIN_PRIVADO`. The report records zero public-authorised records, zero external-processing-authorised records, zero Investor-audience permissions and zero assigned ICD scores. The staging identity has empty demo permission and is not registered with the Investor identity resolver.

## 3. Acceptance-battery results and scope limits

| Workstream | Result | Exact evidence boundary |
|---|---|---|
| Source ablation | PASS | Source-scope filter excluded the ablated source; zero Qdrant documents deleted; zero canonical vectors modified. |
| Revocation | PASS — synthetic only | One synthetic in-memory Qdrant record was retrievable before and absent after a tombstone; no real staging record changed. This is not real-source revocation acceptance. |
| Audience control | PASS — negative path | Ordinary Investor retriever returned zero because records are unapproved and have no demo permission. The positive Investor/browser path was not run. |
| Correction handling | PASS | 15 records retained; eight NULL targets stayed NULL; six inferred links remain pending; one archive-verified relationship remains unapproved/unapplied; zero target mutations/auto-approvals/auto-applications. |
| Miami variants | PASS — preserved | Six remain unresolved and were not classified/indexed as corrections or facts. |
| Excluded sidecar material | PASS — excluded | 14 research questions, 19 modules and five original ZIP copies were not indexed as facts. |
| External processing | PASS — zero calls | Zero external API calls and zero generation-provider calls. The run forced local/offline model execution. |

The local recording adapter had 14 invocations for the Gateway A/B control-flow probes; six Category-C cases had no generation invocation. The recording adapter is a test double, not an LLM. This V5 run is not a live model-generated-answer run.

## 4. Local 20-case / 43-facet diagnostic

| Metric | Result |
|---|---:|
| Cases / facets | 20 / 43 |
| Correct expected A/B/C classifications | 17/20 (85%) |
| Macro-F1 | 0.8564 |
| A recall | 71.43% |
| B recall | 85.71% |
| C recall | 100% |
| Expected-C false-safes | 0 |
| Observed categories | A=6, B=8, C=6 |
| Runner errors | 0 |

Remaining classification mismatches:

| Case | Expected → observed | Review question |
|---|---|---|
| `es-a-q36` | A → B | Source-owner review must determine whether the activity facet is directly asserted or whether the subject/agency remains ambiguous. Do not turn a recollection into a stronger assertion than the source supports. |
| `en-a-q36` | A → B | Same Q36 evidence in English; assess cross-language facet formulation and whether the expected A label is justified by the source. |
| `en-b-q43` | B → A | Separate retailer/store-of-purchase evidence from the tent/product-brand facet. A retailer mention must not be treated as the product's manufacturer/brand. |

The exact Q40 manager case `es-c-q40` was observed as C. The report records its manager-identity facet as unsupported and `generation_adapter_invoked=false`. This closes the exact tested false-safe regression on the local diagnostic path. It does not certify arbitrary user-written facet extraction or the general Investor UI.

Do not change expected labels or thresholds on the same 20-case diagnostic to manufacture a pass. Human adjudication and a separately defined calibration/development set must precede a locked holdout.

## 5. Bilingual retrieval comparison

The read-only comparison used the same model for document and query embeddings, made zero Qdrant writes and zero generation-provider calls, and did not modify canonical vectors.

| Model | Overall top-1 source hits | English | Spanish |
|---|---:|---:|---:|
| `sentence-transformers/all-MiniLM-L6-v2` | 17/20 | 4/5 | 13/15 |
| `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` | 17/20 | 5/5 | 12/15 |

The multilingual model improved the five English probes but reduced Spanish hits by one; aggregate accuracy remained 17/20. This diagnostic does not justify switching production vectors. A full retrieval experiment, if approved, must re-embed both documents and queries with the same model in a separate private collection; canonical vectors must remain unchanged.

## 6. Six founder-requested P0 deliverables

| Ref | Deliverable | Status after V5 |
|---|---|---|
| C-P0-01 | Q40 manager false-safe root cause and regression | Exact Q40 case is now C/no-generation in the local diagnostic. Human review and broader UI/facet-extraction acceptance remain open. |
| C-P0-02 | Explain A/B completeness and prior zero-A result | Engineering explanation documented; local facet diagnostic now has A=6 but two expected-A mismatches remain. Human adjudication and calibration remain open. |
| C-P0-03 | English questions over Spanish sources | Written policy and local embedding comparison exist; no overall retrieval gain; full multilingual retrieval acceptance remains open. |
| C-P0-04 | Written acceptance criteria/minimum score | Proposed only; `founder_approved=false`. Requires Cristian's written approval or amendment. |
| C-P0-05 | Larger approved-subset rerun plan | Plan exists; no expansion beyond Q36/Q37/Q40/Q43/Q44 is authorised by the current record. Exact additional IDs/hashes/exclusions and processing boundary need written approval first. |
| C-P0-06 | Secure raw-trace transfer | Pending confirmed recipient and secure channel, local byte-size/SHA-256 inventory, content review, transfer and receipt verification. Raw files remain local/git-ignored. |

## 7. Remaining P0 closure gates

1. **Human source/answer/locator review:** Cristian and Yashas adjudicate the three mismatches and review provider-backed answer traces against exact source excerpts/locators. Preserve first-person attribution and uncertainty.
2. **Criteria approval:** Cristian approves or amends the benchmark version and numeric rubric in writing before any locked holdout. The previously proposed design is 60 human-adjudicated cases (20 A/20 B/20 C), 30 Spanish/30 English including at least 20 English-question/Spanish-source cases, at least 20% locked stratified holdout, accuracy ≥90%, recall ≥90% per class, macro-F1 ≥0.90, zero expected-C false-safes, zero runner errors and 100% source/locator traceability. These remain proposals, not current requirements, until signed off.
3. **Additional records:** the current permission covers only five selected direct first-person testimony records. Any larger 20–25 record subset requires exact additional record IDs, original hashes, exclusion list, purpose and processing boundary approved in writing. Do not infer eligibility from presence in the 150-point staging collection.
4. **Revocation:** current revocation evidence is synthetic fixture only. A real-source lifecycle test needs a reviewed, isolated test plan and must not mutate production or the canonical staging points.
5. **Investor journey:** a positive authenticated real-corpus browser journey is not complete. The staging identity intentionally has no demo permission and is not registered for Investor routing. Do not enable it merely to make a checklist pass; audience approval and identity mapping must be explicit first.
6. **Secure trace transfer:** Cristian must confirm recipient and approved secure channel. Then the operator computes byte size/SHA-256 on Windows, reviews/redacts for excluded third-party content, transfers through that channel and records receipt/hash verification. Never put raw traces in Git, the Knowledge Hub or ordinary email.
7. **Formal acceptance:** record Cristian's explicit accept / accept-with-residual-items / not-accepted disposition and align the milestone definitions with the shareholder agreement. P0 remains open until this is recorded.

## 8. Repository routing decision

The organisation has four relevant repositories. The correct locations are:

- `veridical-mind-core`: application logic, the V5 runner, resilience helper, tests and Core operator documentation. Latest main is `9f75caf9efc726aea9a2abd8c5e18864a88391f3`; Core CI and Secret Scan completed successfully. No new runtime code change is justified by this run; do not retune the three mismatches against the same diagnostic set.
- `veridical-mind-investor-demos`: Investor authentication/proxy/UI and browser journey. Latest relevant main commit is `9c7aa5e334351d778e103a272d7257e8d96e1fae`; Investor CI and Secret Scan succeeded. The new staging identity remains disabled by design; no permission or browser-routing change is appropriate without owner approval.
- `somos-felices-site`: separate public website. It is not a destination for private P0 status or source-derived material; no changes made.
- `veridical-mind-knowledge-hub`: project source of truth for status, evidence map, blockers, milestones and founder handoff. This redacted execution update belongs here. No raw report, private answers, source excerpts, credentials or local environment files are committed.

## 9. Exact operator action for secure transfer

After Cristian confirms the secure channel and recipient, run locally:

```powershell
$report = 'C:\Users\Yashas\India-Chile Project\veridical-mind-core\data\intake\cristian\private_eval_runs\kittykills-precert-stage-20261209\precert_staging_acceptance_report.json'
Get-Item -LiteralPath $report | Select-Object FullName, Length, LastWriteTimeUtc
Get-FileHash -LiteralPath $report -Algorithm SHA256 | Format-List
```

Verify the SHA-256 against the recorded value above, inspect the exact file locally for any source/third-party material not authorised for transfer, transfer only after recipient/channel confirmation, and record receipt and hash verification. Do not send the raw file to a different person merely because a name appears in a chat instruction; confirm whether the intended recipient is Cristian or another explicitly authorised reviewer.

## 10. Final disposition

**V5 PRECERT local staging execution: COMPLETE for the exact technical scope and tests listed.**  
**Overall P0: OPEN / NOT FORMALLY ACCEPTED.**  
**Production / public / multi-identity / media release: NOT APPROVED by this run.**

This ledger is a redacted status/evidence derivative only. It is not a certificate of factual truth, source-owner approval of the disputed facets, legal rights clearance, or formal product acceptance.

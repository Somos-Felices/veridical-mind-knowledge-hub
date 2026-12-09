# Veridical Mind P0 — founder handoff

**Snapshot:** 9 December 2026, 12:20 IST  
**Audience:** Cristian Núñez Gana and authorised project team  
**Classification:** Confidential — founder / authorised project team only

## Executive verdict

The engineering work has reached a real local staging milestone. The canonical package was validated; five first-person testimony records were mapped to original R1 source-line hashes; the exact five-point private Qdrant preflight passed; a pre-write backup was created; a separate purpose-bound evaluation marker was applied to the five points; and a 20-case provider-backed Core run completed with zero runner errors.

However, the first live A/B/C benchmark achieved **9/20 expected category matches (45%)**. It therefore did **not** pass category acceptance. Core PRs #11 and #12 subsequently corrected identified payment/role false positives and a partial-evidence false negative. PR #13 added a read-only multilingual embedding comparison. A fresh live Gateway run after those fixes, manual answer/locator review, a positive Investor browser journey and formal founder acceptance remain outstanding.

**Recommendation:** this may be sent now as an honest engineering handoff for founder review, but it must not be represented as “P0 complete”, “100% accepted”, production-ready or approved for public use. Cristian should decide whether to accept the current state as a staging prototype with residual gates or require the remaining acceptance work before P0 sign-off.

## Delivered

### Canonical source package

The supplied archive contains 104 canonical BIOs, 46 preserved testimony extracts, 15 corrections, 14 proposed questions, 6 Miami variants, 19 base modules, 104 BIO traceability rows and 5 embedded audit ZIPs. The integrity review reported 24/24 package hashes, 5/5 embedded audit ZIPs, 5/5 schemas, 104/104 BIO source-line hashes and 46/46 testimony source-line hashes passing.

The first evaluation slice is intentionally limited to five direct first-person testimony extracts from `SRC-013`:

| Testimony | BIO | Original line | Access |
|---|---|---:|---|
| Q36 | BIO-000038 | 36 | ADMIN_PRIVADO |
| Q37 | BIO-000039 | 37 | ADMIN_PRIVADO |
| Q40 | BIO-000042 | 40 | ADMIN_PRIVADO |
| Q43 | BIO-000045 | 43 | ADMIN_PRIVADO |
| Q44 | BIO-000046 | 44 | ADMIN_PRIVADO |

Each exact original source-line hash was verified against the embedded R1 audit copy. The snippets are partial recollections, not original audio or complete transcripts, and not independent historical corroboration.

### Local Qdrant execution

The corrected Windows installer reported:
- five exact private pending testimony points passed read-only preflight;
- a pre-write backup was created (SHA-256 `8f046eafa988582ce9935e9b1d07c7e2638c819929e1260cf7c03457aab76b5a`);
- the purpose-bound owner-evaluation marker was applied to exactly five points;
- source approval, rights, verification, lifecycle, permission and general external-processing fields remained unchanged.

All five sources remain `ADMIN_PRIVADO`, pending/unverified and not approved. The evaluation marker does not approve sources or promote the corpus. The ordinary approved-only retriever was not changed.

### Core engineering

Repository: `Somos-Felices/veridical-mind-core`, private repository.

| PR | Merge commit | Change | Merge CI |
|---|---|---|---|
| #10 | `1d676c99402d4e01f70adf9b25cc058769cac5ff` | Exact canonical hash → testimony document ID → staging point ID mapping. | 321 tests passed; Secret Scan passed. |
| #11 | `701e979572e08c0dca0817834b7a83f1ba2692d2` | Payment-intent false-positive guard; MCG/answerability diagnostics. | 326 tests passed; Secret Scan passed. |
| #12 | `1f53d69bdc3b1606127f4ec99ca3c6442c1a8fcc` | Role evidence guard and partial Spanish evidence regression. | 329 tests passed; Secret Scan passed. |
| #13 | `6403d145ad6f96c6050f951904fdf306d6080d3e` | Read-only English vs multilingual embedding comparison tool. | 332 tests passed; Secret Scan passed. |

No MCG threshold, IR formula or canonical vector was changed by these corrections.

## Evaluation evidence

### First live provider-backed 20-case run

- Cases executed: 20
- Successful: 20
- Runner errors: 0
- Expected A/B/C category matches: **9/20 (45%)**
- Observed categories: B=10, C=10, A=0

It failed expected category acceptance. The raw report remains in the local git-ignored evaluation folder on Yashas's Windows machine; it is not committed to Git or included in this handoff.

### Read-only embedding comparison

The local comparison read exactly five authorised points, performed zero Qdrant writes and zero generation-provider calls. It reported:
- Existing English MiniLM: 11/20 category-label matches.
- Multilingual MiniLM: 11/20 category-label matches.
- Some English-to-Spanish cosine/IR scores improved, but the lexical answerability gate still rejected all English probes.
- Spanish A and B score ranges overlap; a single scalar IR threshold cannot safely separate the categories.

This is offline source-text cosine/IR analysis, not a full retrieval/Gateway acceptance run. Do not switch the canonical embedding model based on this result.

## Remaining P0 gates

1. **Founder adjudication:** review and approve the 20 expected A/B/C labels and requested/supported/missing facets. A should mean all requested facts are supported within the first-person testimony, not independently corroborated history.
2. **Facet-aware bilingual support:** current lexical answerability is not a general semantic claim/facet evaluator. Build and test an evaluator that classifies A = all requested facets supported; B = some supported, some missing; C = none supported, with C suppressing generation.
3. **Live post-fix rerun:** rerun the provider-backed 20-case Gateway benchmark only after the evaluator/policy has been reviewed and tests pass.
4. **Human answer and locator review:** inspect every answer, source and locator from the private local report with Cristian.
5. **Positive browser journey:** complete the authenticated Investor journey against the real staged Core corpus if this remains in the acceptance walkthrough scope.
6. **Real-source acceptance battery:** complete idempotency, ablation, revocation/supersession, bilingualism, audience-control and correction-handling evidence. Existing synthetic/fixture tests are partial evidence, not full real-source acceptance.
7. **Formal P0 disposition:** Cristian records accept / accept-with-residual-items / reject, date, scope and remaining owners.

## Governance items that remain unresolved

- Eight correction targets remain NULL until evidence supports mapping.
- Six Miami variants remain unresolved.
- Six inferred correction links remain pending human review.
- The other 41 testimony extracts are outside this first five-record batch; this approval does not activate them.
- Family/child/third-party sensitive material remains excluded unless separately authorised by the relevant source owner.
- No source access level or public permission is inferred.

## Separate production-readiness decisions

The narrow staging approval does not complete participant-specific consent for four identities, voice/likeness rights, provider terms, production provider/model and budget, hosting region, processor agreements, retention/deletion/backup operations, legal/entity/shareholder/IP verification, production deployment, monitoring or support.

## Decision requested from Cristian

1. Confirm the five-record scope and the status above.
2. Review/approve the 20 benchmark labels and the A/B/C facet semantics.
3. Decide whether this is accepted as a staging prototype handoff with residual gates, or whether the remaining gates are required before P0 sign-off.
4. Adjudicate unresolved source/correction questions rather than allowing engineering to infer answers.
5. Confirm the next acceptance scope and owner.

**Status:** substantial engineering and real local staging execution delivered; P0 acceptance remains open.

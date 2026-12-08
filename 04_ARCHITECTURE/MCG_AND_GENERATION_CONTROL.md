# MCG and Generation Control — General Architecture

## Principle
Evidence/answerability control runs before the language model. A refusal string generated after an LLM call is not equivalent to physical suppression of generation.

## Inspected implementation
- src/mrec/ir.py ranks retrieved UDV candidates.
- src/mcg/classifier.py returns A/B/C and an LLM-allowed decision.
- src/mcg/answerability.py evaluates query/evidence coverage.
- src/mcg/gateway.py applies generation/abstention control.
- src/service/query_service.py constructs a prompt grounded in retrieved documentary evidence.
- src/mrm/logger.py records decision and trace metadata.
- src/mcg/evaluation.py defines typed evaluation cases, citation validation and blocked/evaluated states.

## Category semantics
- A: sufficient documentary support; generation permitted within the evidence.
- B: partial or inferential support; only qualified output is permitted.
- C: insufficient or disallowed evidence; LLM generation suppressed and deterministic abstention returned. Downstream TTS/rendering must also be suppressed.

## Acceptance evidence
Verify exact approved corpus selection, claim-to-locator support, zero LLM/TTS/renderer calls on C, qualified output for B, claim-specific citation correctness, conflict handling and a redacted audit trace. Synthetic tests do not establish real-corpus accuracy.

## Confidential boundary
The 26 September founder technical memo is marked CONFIDENTIAL/protected under NDA and contains patent-sensitive details. This general architecture document intentionally does not reproduce proprietary formulas, weights, thresholds or protected claim language. Authorised reviewers must use the restricted source access process.

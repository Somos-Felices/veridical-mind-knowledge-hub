# Evidence Governance, Answerability and MCG — Evidence Index

## Implementation references
Core areas inspected: src/mcg/classifier.py, answerability.py, evidence_support.py, gateway.py and evaluation.py; src/service/query_service.py supplies bounded retrieved evidence; src/mrm/logger.py records decision/trace data. Category C is represented by llm_allowed=false and deterministic RPA routing. Media orchestration must also stop downstream speech/rendering when generation is disallowed.

## Historical / source evidence
Core src/mcg/classifier.py, answerability.py, evidence_support.py, gateway.py, evaluation.py; src/service/query_service.py; tests for Category C suppression and evidence support; historical Sprint1 results; 6 Dec blueprint and assessment. The Core evaluation catalog marks cases blocked when owner-approved evidence dependencies are unavailable.

## Coverage gaps
No independently rerun tests in this Hub review. Synthetic adversarial turns are not real FMT/private-corpus acceptance. No accepted 500-question real corpus benchmark or peer-reviewed validation is evidenced. Patent-sensitive internals intentionally omitted.

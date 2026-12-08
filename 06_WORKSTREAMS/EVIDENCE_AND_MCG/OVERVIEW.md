# Evidence Governance, Answerability and MCG — Overview

## Purpose
Decide whether retrieved documentary evidence justifies an answer before invoking a language model, qualify partial/inferential support and abstain on insufficient or disallowed evidence.

## Actual implementation
Core areas inspected: src/mcg/classifier.py, answerability.py, evidence_support.py, gateway.py and evaluation.py; src/service/query_service.py supplies bounded retrieved evidence; src/mrm/logger.py records decision/trace data. Category C is represented by llm_allowed=false and deterministic RPA routing. Media orchestration must also stop downstream speech/rendering when generation is disallowed.

## Current state
A/B/C classification, answerability utilities, gateway suppression and evaluation primitives exist in the inspected Core code. Tests exercise code paths with unit/synthetic fixtures. Real-corpus acceptance, source/locator completeness and final calibration are not verified.

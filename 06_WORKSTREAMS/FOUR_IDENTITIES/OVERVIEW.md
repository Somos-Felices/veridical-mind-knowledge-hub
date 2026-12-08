# Four Identity Governance — Overview

## Purpose
Ensure that a shared Core never mixes source material, personal history, permissions, voice/likeness or session context across Cristian, Karen, Demian and Marcela.

## Implementation
Core IdentityResolver accepts four logical identity keys and requires distinct corpus, permission and disclosure configuration; missing/invalid configuration fails closed. The Investor UI/readiness mapping is server-side; the client selects only a logical identity key. Retrieval filters use exact corpus identity and approved/demo permission state.

## Current state
The backend supports four logical identity keys and separate server-side binding. Investor readiness labels in the inspected repo are Cristian development target, Karen onboarding pending, Demian not onboarded and Marcela not onboarded. These are app labels, not full corpus/consent acceptance.

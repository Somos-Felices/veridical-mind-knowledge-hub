# ChatGPT Project Bootstrap Guide

## 1. Create or update the Project
Recommended name: **Veridical Mind — Project HQ**.

Use the existing project if it is already the correct private workspace; avoid creating duplicate Projects. In Project settings, set its memory mode deliberately. Project-only memory provides isolation from conversations outside the Project but also prevents use of other chats outside the Project. Default memory may allow broader context depending on account settings. For a dedicated institutional workspace, prefer Project-only memory when available and acceptable.

## 2. Add Project instructions
Open the Project → menu (•••) → Project settings → Instructions. Paste the complete contents of CHATGPT_PROJECT_INSTRUCTIONS.md. Project instructions apply to conversations in that Project and override global custom instructions there.

## 3. Connect the repository
Connect the official GitHub app/integration through ChatGPT Settings → Apps/Plugins (labels can vary by UI), authorise only Somos-Felices/veridical-mind-knowledge-hub, and confirm it is available in a Project conversation.

The GitHub integration retrieves permitted repository files on demand. It does not create a continuously synced GitHub index, and it is not the same as the local STDIO MCP server. When doing substantive work, explicitly ask the assistant to inspect the current branch head and retrieve the relevant paths. If GitHub retrieval is unavailable in a given chat surface, upload only permitted reference documents or provide a reviewed export; do not pretend the repository was accessed.

## 4. Add a small, durable set of Project sources
Upload the latest committed versions of these files from the local checkout, after checking their contents and classification:

1. START_HERE.md
2. CONTEXT.md
3. KNOWLEDGE_SOURCE_OF_TRUTH.md
4. AI_AGENT_PROTOCOL.md
5. SECURITY.md
6. DOCUMENTATION_INDEX.md
7. REPOSITORY_MAP.md
8. 00_PROJECT_OVERVIEW/PROJECT_OVERVIEW.md
9. 00_PROJECT_OVERVIEW/CURRENT_STATUS.md
10. 02_FOUNDER_COMMUNICATIONS/FOUNDER_INSTRUCTION_REGISTER.md
11. 08_DECISIONS/MASTER_DECISION_LOG.md
12. 09_TRACKING/BLOCKER_AND_RISK_REGISTER.md
13. 07_MILESTONES/MASTER_MILESTONE_REGISTER.md
14. 11_SOURCE_REGISTRY/SOURCE_COVERAGE_AND_GAPS.md
15. 19_REPORTS/REMOTE_KNOWLEDGE_RECONSTRUCTION_REPORT.md

If the Project's file limit or source size becomes a constraint, prioritise items 1–7, 8–9, and the workstream dossier relevant to the current task. Do not upload all 92 preprocessed files or every workstream file by default. Retrieve them from GitHub on demand instead.

Do not upload 17_STRUCTURED_MEMORY/records/master_records.json if it contains any private details that are not approved for ChatGPT processing. Prefer a redacted/current status export if required. Never upload the FTS5 database, raw original archives, P01–P10, ADMIN_PRIVADO record contents or unapproved participant media.

## 5. Establish the Master Context conversation
Create a new chat inside the Project named **00 — Master Context & Project Control**. Paste CHATGPT_PROJECT_KICKOFF_PROMPT.md as its first message. It will establish the source hierarchy, current baseline, current blockers and rules for subsequent work.

Move the older Veridical Mind master conversation into the Project only if the Move to project option is available. Keep it as historical context; do not assume it is fully indexed or that every attachment is available to every future conversation.

## 6. Organise later conversations by outcome
Use distinct conversations for substantial deliverables: Core, Data Governance/Real Corpus, Retrieval/MCG, Investor Application, Voice/Avatar, Four Identities, Research, Legal/IP, Commercial and Release/Execution. Start a new conversation when the deliverable or evidence set is materially different; keep follow-ups in the same thread when they extend the same work.

## 7. GitHub / write-access limitation
A connected GitHub repository integration may provide read/search access without commit or push capability. Never claim to have edited or pushed files unless an explicitly available write-capable tool completed the action. Otherwise, provide reviewable patches/commits or commands for the local checkout. The Project's files are not a substitute for the repository source of truth.

## 8. Update cadence
At the beginning of substantial work: fetch current CONTEXT, CURRENT_STATUS, LATEST_UPDATES, and the relevant workstream's OVERVIEW, CURRENT_STATUS, DECISIONS, BLOCKERS and EVIDENCE_INDEX; confirm branch and commit SHA.

At the end: summarise decisions, implementation, tests, evidence, risks and pending approvals; propose exact memory-file changes. Human approval is required for source permissions, participant rights, identity/corpus changes, external sharing, legal/IP and release acceptance. Once approved, update GitHub and rebuild local FTS5 through the documented workflow. Project uploads are snapshots and must be refreshed deliberately.

## 9. Success criteria
The Project is correctly configured when:
- Instructions are installed and the kickoff conversation can cite the right hierarchy.
- The repository connector can retrieve the current master files.
- The Master Context chat distinguishes implemented/tested/live-verified/accepted.
- The Project does not contain unapproved private or excluded source material.
- A test query can identify the 8 Dec staging report as engineering-reported and the owner approval blocker as still open in the 8 Dec baseline.

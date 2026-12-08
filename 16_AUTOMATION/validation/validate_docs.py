import sys
from pathlib import Path

HUB = Path(__file__).resolve().parent.parent.parent
REQUIRED_ROOT = [
    "README.md", "START_HERE.md", "CONTEXT.md", "PROJECT_OVERVIEW.md",
    "CURRENT_STATUS.md", "LATEST_UPDATES.md", "REPOSITORY_MAP.md",
    "DOCUMENTATION_INDEX.md", "KNOWLEDGE_SOURCE_OF_TRUTH.md",
    "AI_AGENT_PROTOCOL.md", "CHATGPT_PROJECT_INSTRUCTIONS.md",
    "CLAUDE_PROJECT_INSTRUCTIONS.md", "AGENTS.md", "CLAUDE.md",
    "CONTRIBUTING.md", "SECURITY.md", "MCP_CONNECTION_GUIDE.md",
    "MEMORY_ARCHITECTURE.md", "MEMORY_DATA_DICTIONARY.md",
    "MEMORY_UPDATE_LIFECYCLE.md", "MEMORY_RETRIEVAL_GUIDE.md",
    "DATABASE_SCHEMA_REFERENCE.md", "SEARCH_AND_INDEXING_GUIDE.md",
    "INCREMENTAL_INGESTION_GUIDE.md", ".github/copilot-instructions.md",
    "MCP/README.md", "MCP/MCP_TOOL_REFERENCE.md",
]
missing = [f for f in REQUIRED_ROOT if not (HUB / f).exists()]
if missing:
    print("MISSING DOCS:", missing)
    sys.exit(1)
print(f"DOC VALIDATION PASSED: {len(REQUIRED_ROOT)}/{len(REQUIRED_ROOT)} required files present.")

"""Print matched Git commands with surrounding context, for manual reading.

Run from the repository root:
    python3 scripts/inspect_matches.py
"""
import re
import sqlite3

DB = "data/raw/sample/agent_skills_sample.db"
CONTEXT = 60  

GIT_CMD = re.compile(
    r"\bgit\s+(add|commit|push|pull|fetch|clone|checkout|switch|branch|"
    r"merge|rebase|reset|restore|revert|stash|status|diff|log|tag|"
    r"cherry-pick|clean)\b",
    re.IGNORECASE,
)

con = sqlite3.connect(DB)
rows = con.execute(
    "SELECT name, content FROM artifacts "
    "WHERE dedup_primary = 1 ORDER BY file_sha"
).fetchall()

shown = 0
for name, content in rows:
    match = GIT_CMD.search(content or "")
    if not match:
        continue
    start = max(0, match.start() - CONTEXT)
    end = min(len(content), match.end() + CONTEXT)
    snippet = content[start:end].replace("\n", " ").replace("\r", " ")
    print(f"[{name}] ...{snippet}...\n")
    shown += 1
    if shown == 30:
        break
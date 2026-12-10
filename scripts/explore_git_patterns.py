"""Compare word-boundary regex matching against SQL LIKE counts.

Run from the repository root:
    python3 scripts/01_explore_git_patterns.py
"""
import re
import sqlite3

DB = "data/raw/sample/agent_skills_sample.db"

# "git" as a whole word. Excludes "digital", "GitHub", ".gitignore"
GIT_WORD = re.compile(r"\bgit\b", re.IGNORECASE)

# List of subcommands. It must be validated manually.
GIT_CMD = re.compile(
    r"\bgit\s+(add|commit|push|pull|fetch|clone|checkout|switch|branch|"
    r"merge|rebase|reset|restore|revert|stash|status|diff|log|tag|"
    r"cherry-pick|clean)\b",
    re.IGNORECASE,
)

con = sqlite3.connect(DB)
rows = con.execute(
    "SELECT name, description, content FROM artifacts WHERE dedup_primary = 1"
).fetchall()

total = len(rows)
word_in_content = 0
cmd_in_content = 0
word_in_name_desc = 0

for name, description, content in rows:
    content = content or ""
    meta = f"{name or ''} {description or ''}"
    word_in_content += bool(GIT_WORD.search(content))
    cmd_in_content += bool(GIT_CMD.search(content))
    word_in_name_desc += bool(GIT_WORD.search(meta))

print(f"distinct contents:            {total}")
print(f"word 'git' in content:        {word_in_content}")
print(f"git command in content:       {cmd_in_content}")
print(f"word 'git' in name/desc:      {word_in_name_desc}")
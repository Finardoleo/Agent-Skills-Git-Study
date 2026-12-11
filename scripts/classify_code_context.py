"""Classify Git command matches by context: fenced code, inline code, prose.

Each skill is assigned the "strongest" context among its matches:
fenced > inline > prose.

Run from the repository root:
    python3 scripts/classify_code_context.py
"""
import re
import sqlite3
from collections import Counter

DB = "data/raw/sample/agent_skills_sample.db"

GIT_CMD = re.compile(
    r"\bgit\s+(add|commit|push|pull|fetch|clone|checkout|switch|branch|"
    r"merge|rebase|reset|restore|revert|stash|status|diff|log|tag|"
    r"cherry-pick|clean)\b"
)
FENCE = re.compile(r"```.*?```", re.DOTALL)
INLINE = re.compile(r"`[^`\n]+`")


def spans(pattern, text):
    return [(m.start(), m.end()) for m in pattern.finditer(text)]


def inside(pos, span_list):
    return any(start <= pos < end for start, end in span_list)


def classify(content):
    """Return 'fenced', 'inline', 'prose', or None (no Git command)."""
    text = content.replace("\r\n", "\n").replace("\r", "\n")
    matches = list(GIT_CMD.finditer(text))
    if not matches:
        return None

    fenced = spans(FENCE, text)
    masked = FENCE.sub(lambda m: " " * len(m.group()), text)
    inline = spans(INLINE, masked)

    contexts = set()
    for m in matches:
        if inside(m.start(), fenced):
            contexts.add("fenced")
        elif inside(m.start(), inline):
            contexts.add("inline")
        else:
            contexts.add("prose")

    for level in ("fenced", "inline", "prose"):
        if level in contexts:
            return level


con = sqlite3.connect(DB)
rows = con.execute(
    "SELECT content FROM artifacts WHERE dedup_primary = 1"
).fetchall()

counts = Counter(classify(content or "") for (content,) in rows)

total_git = counts["fenced"] + counts["inline"] + counts["prose"]
print(f"skills with a Git command:   {total_git}")
print(f"  in fenced code block:      {counts['fenced']}")
print(f"  only in inline code:       {counts['inline']}")
print(f"  only in prose:             {counts['prose']}")
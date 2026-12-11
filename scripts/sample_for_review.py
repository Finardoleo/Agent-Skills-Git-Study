"""Print Git command lines from a sample of skills, for manual review.

Run from the repository root:
    python3 scripts/sample_for_review.py
"""
import re
import sqlite3

DB = "data/raw/sample/agent_skills_sample.db"
PER_GROUP = 10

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


def classify(text):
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
    "SELECT name, content FROM artifacts "
    "WHERE dedup_primary = 1 ORDER BY file_sha"
).fetchall()

shown = {"fenced": 0, "inline": 0}

for name, content in rows:
    text = (content or "").replace("\r\n", "\n").replace("\r", "\n")
    group = classify(text)
    if group not in shown or shown[group] >= PER_GROUP:
        continue
    shown[group] += 1
    print(f"=== [{group}] {name}")
    lines = [l.strip() for l in text.split("\n") if GIT_CMD.search(l)]
    for line in lines[:5]:
        print(f"    {line[:150]}")
    print()
    if all(count >= PER_GROUP for count in shown.values()):
        break
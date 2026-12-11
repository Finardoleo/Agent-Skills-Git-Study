"""Draw a reproducible random sample of Git-core skills for manual labeling.

Writes:
  data/derived/labeling_sample.csv    metadata + empty label columns
  data/interim/labeling_texts/NNN.md  full text of each sampled skill

Run from the repository root:
    python3 scripts/draw_labeling_sample.py
"""
import csv
import os
import random
import re
import sqlite3
from collections import Counter

DB = "data/raw/sample/agent_skills_sample.db"
OUT_CSV = "data/derived/labeling_sample.csv"
TEXT_DIR = "data/interim/labeling_texts"
SEED = 2027
N = 100
MAX_LINES = 5
MAX_LINE_CHARS = 200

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
    """Strongest context among the matches: fenced > inline > prose."""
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


if os.path.exists(OUT_CSV):
    raise SystemExit(f"{OUT_CSV} already exists; refusing to overwrite labels.")

con = sqlite3.connect(DB)
rows = con.execute(
    "SELECT file_sha, name, location_class, content FROM artifacts "
    "WHERE dedup_primary = 1 ORDER BY file_sha"
).fetchall()

candidates = []
for file_sha, name, location_class, content in rows:
    text = (content or "").replace("\r\n", "\n").replace("\r", "\n")
    context = classify(text)
    if context in ("fenced", "inline"):
        candidates.append((file_sha, name, location_class, context, text))

print(f"candidate pool (Git core):  {len(candidates)}")

rng = random.Random(SEED)
sample = rng.sample(candidates, N)

os.makedirs(TEXT_DIR, exist_ok=True)
os.makedirs(os.path.dirname(OUT_CSV), exist_ok=True)

fields = [
    "id", "file_sha", "name", "location_class", "context", "git_lines",
    "usage", "risk", "confirmation", "notes",
]
with open(OUT_CSV, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    for i, (file_sha, name, location_class, context, text) in enumerate(sample, 1):
        lines = [l.strip()[:MAX_LINE_CHARS]
                 for l in text.split("\n") if GIT_CMD.search(l)]
        writer.writerow({
            "id": i,
            "file_sha": file_sha,
            "name": name or "",
            "location_class": location_class,
            "context": context,
            "git_lines": " | ".join(lines[:MAX_LINES]),
            "usage": "", "risk": "", "confirmation": "", "notes": "",
        })
        with open(f"{TEXT_DIR}/{i:03d}.md", "w", encoding="utf-8") as t:
            t.write(text)

print(f"sample size:                {len(sample)}")
print("context in sample:          "
      f"{dict(Counter(row[3] for row in sample))}")
print(f"wrote {OUT_CSV} and {TEXT_DIR}/")
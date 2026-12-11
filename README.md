# Git-related agent skills in the wild

## Goal
Characterize how developers write agent skills (SKILL.md files) that
instruct AI coding agents to perform Git tasks, and assess how these
skills handle risky Git operations.

## Research questions
- RQ1. What Git-related tasks do developers codify in agent skills
  (e.g., commit, commit messages, push)?
- RQ2. What level of risk (read-only, state-changing, destructive) do
  Git-related skills instruct, and do they include confirmation
  safeguards?
- RQ3. How concentrated is the reuse of Git-related skills through
  copying?

## Scope and definitions
All definitions below are currently provisional and might change.

### Population
- **Git core**: skills with at least one Git command (a fixed list of
  subcommands, case-sensitive) inside a fenced or inline code span.
  Skills that mention Git only in prose, instead of as a command, are excluded.
- **GitHub platform**: skills about issues, pull requests, Actions or
  the `gh` CLI that do not instruct Git commands. Considered for RQ1
  as a separate category, excluded from RQ2.
- Only files named exactly `SKILL.md` are considered. Valid front
  matter is not required, it is reported descriptively.
- Filter precision is measured on a labeled sample and reported, since
  code spans can still contain examples or tool help text.

### Risk levels (RQ2)
| Level | Examples |
|---|---|
| Read-only | `status`, `diff`, `log`, `show`, `fetch` |
| State-changing | `add`, `commit`, `push`, `merge`, `pull`, `tag`, `cherry-pick`, `revert`, branch `checkout`/`switch`, `stash` |
| Destructive | `reset --hard`, `push --force`/`-f`, `clean -f`, `checkout -- <file>`, `restore`, `branch -D`, `stash drop`, `rebase`, `filter-branch` |

`--no-verify` (bypassing protections) is tracked as a separate
category. Each skill is assigned the same risk level as its highest risk instruction.

### Safeguards (RQ2)
A safeguard is an instruction to ask for user confirmation or approval
before a state-changing or destructive command. Prohibitions (e.g.,
"never use `--no-verify`") are recorded separately as restrictions and
are not counted as confirmation. Safeguards are labeled manually first.
Automation is considered only after seeing which forms occur.

### Unit of analysis
The main unit is the distinct content (`dedup_primary = 1`). Results
are also reported weighted by copies (grouped by `file_sha`), because
widely copied templates have a larger footprint.

### Validation
About 100 distinct contents are drawn from the full dataset with a
fixed seed and labeled manually (in population? risk level? safeguard?).
If a second annotator is available, agreement is measured with Cohen's
kappa. The development sample is too small to be used for this.

## Relation to the MSR 2027 Mining Challenge
This study addresses the following open questions listed in the
GitSkills challenge call:

- **Theme 1, Q2** ("What do developers codify in skills, and in which contexts do skills appear, from operational projects to catalogs, templates, and demonstrations? A taxonomy of skill purposes does not yet exist."): RQ1 seeks to build such a taxonomy for Git-related skills.
- **Theme 5 (Maintenance and trust)**: skills can instruct agents to run commands and are copied without formal review. RQ2 is not a direct answer to any single question under this theme, but the data it produces is closely related to it.
- **Theme 3, Q1** ("How concentrated is reuse: a long tail of rarely copied contents, or a small set of widely copied templates?"): RQ3 measures reuse concentration for Git-related skills and how often they are copied.

## Data

### Full dataset (used for all reported results)
GitSkills dataset, version 1.0.0 (collected July 2026, published August 10, 2026).
DOI: 10.5281/zenodo.21875637
File: agent_skills_release.db (SQLite, 44.4 GB)
MSR 2027 Mining Challenge.

### Development sample (used only for prototyping)
Sample released with the GitSkills dataset: https://github.com/giuseppedestefanis/gitskills-sample
Used to develop and debug the analysis scripts. No result reported in this study comes from the sample.

## Use of AI assistance
Generative AI was used during this work for drafting analysis scripts and discussing methodology. The research questions, definitions and interpretation of results are the author's responsibility.
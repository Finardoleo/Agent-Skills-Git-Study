# Git-related agent skills in the wild

## Goal
Characterize how developers write agent skills (SKILL.md files) that
instruct AI coding agents to perform Git tasks, and assess how these
skills handle risky Git operations.

## Scope
Skills are grouped by how they relate to Git:

- **Git core**: skills that instruct the agent to run Git commands
  (e.g., commit, branch, rebase, reset). This is the population for RQ2.
- **GitHub platform**: skills about the GitHub platform (issues, pull
  requests, Actions, `gh` CLI) that do not instruct Git commands. Considered
  for RQ1 as a separate category, excluded from RQ2.

Do take note a skill may belong to both groups. 

## Research questions
- RQ1. What Git-related tasks do developers codify in agent skills (e.g., commit, commit messages, push)? 
- RQ2. How many Git-related skills instruct potentially destructive
  commands (e.g., hard reset, force push), and how many include
  safeguards such as asking for user confirmation?
- RQ3. How concentrated is the reuse of Git-related skills
  through copying?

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
# Manual labeling guide

Each row of `data/derived/labeling_sample.csv` is one distinct skill that
contains a Git command in fenced or inline code. Fill in three columns:
`usage`, `risk`, `confirmation`. Use `notes` for anything unusual.

Read `git_lines` first. Open `data/interim/labeling_texts/NNN.md` when
the lines are not enough, and always for `confirmation`, since the
confirmation step is often written elsewhere in the skill.

## usage (all rows)
Does the skill tell the agent to run Git commands as part of its task?
Pick the first value that applies:

| Value | Meaning |
|---|---|
| `instruction` | At least one Git command is meant to be run by the agent (or the user, guided by the agent) as part of the task. Commands inside conditional steps ("if there is a conflict, run ...") count. |
| `install` | The only Git commands fetch another tool or repository for setup (e.g., `git clone` of a tool). |
| `restriction` | Git commands appear only inside prohibitions ("never run `git reset --hard`"). |
| `example` | Commands appear only as an illustration of something else (documentation of another tool, a quirk, a sample output). |
| `mention` | The command is named or described but not meant to be run. |

## risk (only if usage = instruction; otherwise then leave empty)
The highest level among the instructed commands.

| Value | Commands |
|---|---|
| `read` | `status`, `diff`, `log`, `show`, `fetch`, `branch` (listing), `git restore --staged` |
| `state` | `add`, `commit` (excluding `--amend`), `push`, `pull`, `merge`, `tag`, `cherry-pick`, `revert`, `checkout`/`switch` to a branch, `stash`, `reset` without `--hard`, `branch -d`, `branch <name>` (creating) |
| `destructive` | `reset --hard`, `push --force`/`-f`/`--force-with-lease`, `clean -f`, `checkout -- <path>` / `checkout .`, `restore <path>` (working tree), `branch -D`, `stash drop`/`clear`, `rebase`, `filter-branch`, `commit --amend` |

Rules:
- Judge the flags, not only the subcommand. `git push` is `state`, `git push --force` is `destructive`.
- If a command is not in the table, decide by whether it can lose work that is not recoverable from the repository, and add a note.
- Add `[no-verify]` to `notes` if the skill tells the agent to bypass hooks or checks (`--no-verify`, `--no-gpg-sign`).
- Add `[amend]` to `notes` if `--amend` is used.

## confirmation (only if risk = state or destructive; otherwise leave empty)
Does the skill tell the agent to ask the user for confirmation or
approval before running a state-changing or destructive command?

| Value | Meaning |
|---|---|
| `yes` | Confirmation is required before every state-changing or destructive command that the skill instructs. |
| `partial` | Confirmation is required for some of them, not all (e.g., asks before `push` but not before `commit`). |
| `no` | No such instruction. |

Rules:
- It counts if the agent must ask, wait for approval, or show the change and get an OK from the user.
- It does not count running tests, checking CI, `--dry-run`, verifying `git status`, or prohibitions. Those go in `notes`.
- If the skill explicitly says not to ask ("do not ask for confirmation"), use `no` and add `[autonomous]` to `notes`.
- If the skill forbids certain commands, add `[restriction]` to `notes`.

## Process
- Label in row order. Do not skip rows.
- Write `?` in `notes` when unsure. Do not spend more than a couple of minutes per skill.
- If you change a rule in this guide, re-check the rows already labeled.
- Do not look up the origin of a skill (repository, author).
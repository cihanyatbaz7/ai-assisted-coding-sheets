# AI-Assisted Coding: the exercise sheets

Xebia Academy, one day. You work on one small project all day: a model
that predicts whether a Dutch train disruption lasts longer than 60 minutes.

## Before the day

You need git, [uv](https://docs.astral.sh/uv/getting-started/installation/)
and [Claude Code](https://code.claude.com/docs/en/setup) with a paid Claude
plan. Then run these four commands, one at a time:

```
git clone https://github.com/cihanyatbaz7/ai-assisted-coding
```

```
cd ai-assisted-coding
```

```
uv sync
```

```
uv run python scripts/check_setup.py
```

The last command checks your laptop. It ends with *Your setup works.* If it
does not, send its output to your trainer.

On Windows, also install [Git for Windows](https://git-scm.com/downloads/win).

A laptop that blocks installs can use a GitHub Codespace instead: on the
repository page, choose *Code → Codespaces → Create codespace on main*.

## The sheets

| | Sheet | Block | Time |
|---|---|---|---|
| 1 | [First conversations](exercise-1.md) | Foundations | 25 min |
| 2 | [Prompts that do not guess](exercise-2.md) | Prompting that does not guess | 35 min |
| 3 | [Give Claude your team's decisions](exercise-3.md) | Context engineering | 45 min |
| 4 | [A skill and a guard](exercise-4.md) | Making it work your way | 40 min |
| | [Your own repository](take-home.md) | Close | 15 min |
| | [Cheat sheet](cheat-sheet.md) | | |

## Why the sheets are not in your project folder

Claude reads the files in the folder it works in. A sheet in that folder
would tell it the answers. So the sheets live here, in their own
repository, and you read them in your browser.

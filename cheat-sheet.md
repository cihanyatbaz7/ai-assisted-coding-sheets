# Cheat sheet

## In the Claude chat box

| You type | What it does |
|---|---|
| `/clear` | Starts a new conversation. Claude forgets this one. |
| `/exit` | Closes Claude. |
| `@` and a file path | Puts that file into the conversation. |
| `/` and a skill name | Starts that skill. |
| `ctrl+o` | Shows every step in full. Press it again to go back. |
| `shift+tab` | Switches the mode. In plan mode, Claude shows its plan and waits for your yes. |
| `Esc` | Stops Claude while it works. |

## A prompt that does not guess

| Part | The question it answers |
|---|---|
| Scope | Which files may change, and which may not? |
| Criteria | What must be true afterwards? |
| Tests first, or plan first | How does Claude show its thinking before it changes code? |
| Done when | Which result can I check myself? |

## Where Claude reads your decisions

| File | When Claude reads it | Use it for |
|---|---|---|
| `CLAUDE.md` | At the start of every session | What counts for the whole project |
| `.claude/rules/<name>.md` with `paths:` | When Claude works on the files it names | What counts for one part of the code |
| `.claude/skills/<name>/SKILL.md` | When you type its name, or when its description fits | A job with fixed steps |
| `.claude/settings.json`, `hooks` | Claude Code runs the script by itself | A check that must always happen |
| `.claude/settings.json`, `permissions` | Before Claude opens or changes a file | What Claude may never touch |

The first three are advice: Claude reads them and usually follows them.
The last two are enforced by Claude Code itself.

## Commands in your own terminal

| Command | What it does |
|---|---|
| `uv run pytest` | Runs the tests. |
| `uv run python -m disruptions.model` | Trains the model and prints its accuracy. |
| `git status` | Lists the files that changed or are new. |
| `git diff` | Shows each changed line. `-` is removed, `+` is added. Press `q` to close. |
| `git restore .` | Puts changed files back. |
| `git clean -fd src tests` | Deletes new files in `src` and `tests`. |
| `uv run python scripts/start.py 2` | Saves your work and goes to the start of exercise 2. |

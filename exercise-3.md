# Exercise 3: Give Claude your team's decisions

**Block 3:** Context engineering\
**Time:** 45 minutes

## Goal

Claude copies what the code shows. A decision that lives only in your team's
heads gets broken, until you write it where Claude reads it. You write a
`CLAUDE.md` and a rule file, and you check in the diff whether Claude
followed them.

## Your team's decisions

Your team made three decisions. The older code does not follow all of them
yet.

1. **Logging.** New code logs with the project logger. It never uses
   `print()`.
2. **Feature functions.** A new feature function takes a pandas Series and
   returns a new Series. It never takes or changes the whole DataFrame.
3. **Tests.** Every new feature gets a test that uses the `disruptions`
   fixture from `tests/conftest.py` and `pandas.testing.assert_series_equal`.

## Start here

1. **Go to the start of this exercise.** In terminal 2, in the project
   folder, run:

   ```
   uv run python scripts/start.py 3
   ```

   This saves your work so far as a commit. Then it gets the start of this
   exercise, so that everyone works on the same code. It ends with
   *You are at the start of exercise 3.*

   If it ends with *Could not get the start*, nothing was changed. Check
   that you are online, then run the same command again. If it fails
   again, do this exercise together with your neighbour, on their laptop.

2. **Start a fresh Claude.** Terminal 1 is where Claude runs. Type `/exit`
   there. Then type `claude`.

3. **Make a table in your notes,** on paper or in a file outside the
   project folder. You fill it in during the exercise, one column at a
   time, and compare the columns in task 4:

   ```
   Decision               My guess   Run 1   Run 2
   1 Logging
   2 Feature functions
   3 Tests
   ```

## Task 1: Run the task without the decisions

1. **Guess first.** Will Claude follow each decision without being told?
   Write yes or no in the column *my guess*.

2. **Run the task.** Paste this into the chat box:

   ```
   Add a feature is_night: True when the disruption started between 00:00 and 05:59. Add it to add_features and write a test for it. Change only features.py and the test files. When you are done, run uv run pytest and show me the output.
   ```

3. **Read the change.** In terminal 2, run `git diff`. Look only at the
   lines that start with `+`: those were added. Press `q` if the output
   does not close by itself.

4. **Check each decision,** and write yes or no in the column *run 1* of
   your table:

   - Decision 1: no added line contains `print(`.
   - Decision 2: find the new function, usually `def is_night(...)`. The
     part between `(` and `)` holds a Series, not `df`.
   - Decision 3: the new test has `disruptions` between `(` and `)`, and it
     uses `assert_series_equal`. It needs both for a yes.

5. **Throw the change away.** In terminal 2, run these two commands:

   ```
   git restore .
   ```

   ```
   git clean -fd src tests
   ```

6. **Close Claude.** In terminal 1, type `/exit`.

**Done when** the column *run 1* is filled in, and `git status` says
*nothing to commit*.

## Task 2: Write the decisions where Claude reads them

You create two files in your editor. Copy the content exactly.

1. **Create the rule file.** Make a new file with this path and name:
   `.claude/rules/features.md`. The folder `rules` is new. In VS Code:
   click the *New File* icon above the file list, and type
   `.claude/rules/features.md`. VS Code creates the folder. Give the file
   this content:

   ```
   ---
   paths:
     - "src/disruptions/features.py"
     - "tests/test_features.py"
   ---
   # Feature conventions (team decisions)

   - New code logs with the project logger, the way data.py does. Never use print(). Existing prints are removed in a separate change.
   - A new feature function takes a pandas Series and returns a new Series. It never takes or changes the whole DataFrame. Older functions are converted in a separate change.
   - Every new feature gets a test in tests/test_features.py that uses the disruptions fixture from tests/conftest.py and pandas.testing.assert_series_equal. Do not rewrite existing tests.
   ```

   The lines between the two `---` lines are settings. `paths:` names the
   files that this rule is for. Claude loads the rule only when it reads or
   changes one of those two files, not at the start of a session.

   <details>
   <summary>Prefer the terminal? On Mac or Linux, in terminal 2:</summary>

   ```
   mkdir -p .claude/rules
   ```

   ```
   cat > .claude/rules/features.md <<'EOF'
   ---
   paths:
     - "src/disruptions/features.py"
     - "tests/test_features.py"
   ---
   # Feature conventions (team decisions)

   - New code logs with the project logger, the way data.py does. Never use print(). Existing prints are removed in a separate change.
   - A new feature function takes a pandas Series and returns a new Series. It never takes or changes the whole DataFrame. Older functions are converted in a separate change.
   - Every new feature gets a test in tests/test_features.py that uses the disruptions fixture from tests/conftest.py and pandas.testing.assert_series_equal. Do not rewrite existing tests.
   EOF
   ```

   The first command makes the folder. The second writes the file.

   </details>

2. **Create `CLAUDE.md`.** Make a new file called `CLAUDE.md` in the
   project folder, next to `README.md`. Give it this content:

   ```
   # Train disruptions

   Predicts whether a Dutch train disruption lasts longer than 60 minutes.

   - Run the tests with: uv run pytest
   - Before you write or edit a file under src/disruptions/ or tests/, read the matching file in .claude/rules/.
   ```

   Claude reads `CLAUDE.md` at the start of every session. The last line
   points Claude to your rule file.

3. **Check your two files.** In terminal 2, run `git status`. It lists
   `.claude/rules/` and `CLAUDE.md` as new, and nothing else. If it also
   lists a file in `src` or `tests`, task 1 was not thrown away: run the
   two commands of task 1, step 5 again. Any other new file does not
   belong here: delete it, or move it out of the project folder.

**Done when** `git status` lists exactly those two.

## Task 3: Run the same task with the decisions

1. **Start a fresh Claude.** In terminal 1, type `claude`. A fresh session
   remembers nothing from run 1.

2. **Ask what Claude will read.** Paste this:

   ```
   Which files in .claude/rules will you read before you change src/disruptions/features.py? Answer in one line and change nothing.
   ```

   The answer names your rule file. If it does not, check the path and the
   name of the file from task 2. Then type `/exit` and start `claude` again.

3. **Run the same task.** Paste this:

   ```
   Add a feature is_night: True when the disruption started between 00:00 and 05:59. Add it to add_features and write a test for it. Change only features.py and the test files. When you are done, run uv run pytest and show me the output.
   ```

4. **Read the change.** In terminal 2, run `git diff`.

5. **Check each decision** as in task 1, step 4. Write yes or no in the
   column *run 2*.

**Done when** the column *run 2* of your table is filled in.

## Task 4: Compare the two runs

Look at your table and write three lines in your notes:

1. Which decision did Claude follow in run 1 without being told? Where in
   the code could it see that decision?
2. Which decisions changed between run 1 and run 2?
3. Which decision of your own team would you write down first?

**Done when** you have three lines.

## Bonus (only if time remains)

Look at the first changed line of run 1 or run 2. Claude may have added
`is_night` to `NUMERIC_FEATURES`. Then the model starts to use the feature,
and nobody asked for that.

Add a fourth decision to your rule file that covers this. For example:
*A new feature is not added to NUMERIC_FEATURES unless the task says so.*
Throw the change away as in task 1, step 5. Then run the task again in a
fresh session.

## Closing round

Claude follows a decision only when it can read the decision. `CLAUDE.md`
is read in every session. A rule file is read when Claude works on the
files that the rule names. The diff shows whether Claude followed a
decision. Passing tests do not show it.

For the closing round: name one decision of your own team that is not
written down anywhere.

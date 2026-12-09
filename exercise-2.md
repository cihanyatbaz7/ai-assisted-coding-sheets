# Exercise 2: Prompts that do not guess

**Block 2:** Prompting that does not guess\
**Time:** 35 minutes

## Goal

A short prompt leaves choices open. Claude makes those choices, and it does
not tell you unless you ask. You learn to close them with four things:
scope, criteria, tests first, and done when. Then you check a number that
looks too good.

## Start here

1. **Go to the start of this exercise.** In terminal 2, in the project
   folder, run:

   ```
   uv run python scripts/start.py 2
   ```

   This saves your work so far as a commit. Then it gets the start of this
   exercise, so that everyone works on the same code. It ends with
   *You are at the start of exercise 2.*

   If it ends with *Could not get the start*, nothing was changed. Check
   that you are online, then run the same command again. If it fails
   again, do this exercise together with your neighbour, on their laptop.

2. **Start a fresh Claude.** Terminal 1 is where Claude runs. Type `/exit`
   there. Then type `claude`.

## Task 1: Run a short prompt and read Claude's choices

1. **Run the short prompt.** Paste this into the chat box:

   ```
   Clean the data before training: remove the bad rows.
   ```

   If Claude asks you questions first, answer: "Use your own judgement."
   Write down what it asked. Each question is a choice your prompt left
   open.

2. **While Claude works,** write down in your notes which rows you would
   call bad. You do not need to open the data: answer from your experience
   with data like this. Claude needs two or three minutes.

3. **Ask for the choices.** When Claude is done, paste this:

   ```
   List the choices you made that my prompt did not state. One line each, five lines at most.
   ```

4. **Mark each line** of the list: *fine*, or *not what I want*.

5. **Throw the change away.** In terminal 2, run these two commands:

   ```
   git restore .
   ```

   ```
   git clean -fd src tests
   ```

   The first command puts changed files back. The second deletes new files
   in `src` and `tests`. Then run `git status`. If it still lists a file,
   delete that file.

**Done when** you have Claude's list with your marks, and `git status` says
*nothing to commit*.

## Task 2: Ask again, and leave nothing open

This is what the team wants. Claude could not know any of it.

- A row without an `end_time` is a disruption that was never closed. Drop
  it. The data has 2 of them.
- A row with a `duration_minutes` of 0 was opened and closed right away.
  Drop it. The data has 68 of them.
- A long disruption is real, for example a strike abroad. Keep it, however
  long it is.
- The cleaning gets its own file, `src/disruptions/clean.py`, with one
  function, `clean_disruptions(df)`. Its tests go in `tests/test_clean.py`.
- In `src/disruptions/model.py`, only `main()` changes: it calls the new
  function.
- The function logs how many rows each rule dropped. The exact words of
  the log do not matter. The two numbers do.

1. **Write your prompt.** Use these four parts:

   - **Scope:** which files may change, and that no other file may change.
   - **Criteria:** what must be true afterwards, one line each.
   - **Tests first:** Claude writes the tests, runs them and shows you that
     they fail. Then it writes the code. A test that fails first proves that
     it tests the right thing.
   - **Done when:** a result that you can check yourself.

   You can start from this shape:

   ```
   Scope: change only ... Change no other file.

   Criteria:
   - ...
   - ...

   Tests first: write the tests, run them, and show me that they fail. Then write the code.

   Done when: ... passes, and ... prints ...
   ```

2. **Run it in a new conversation.** Type `/clear`, then paste your prompt.

3. **Check the scope.** In terminal 2, run `git status`. It lists only
   `src/disruptions/model.py`, `src/disruptions/clean.py` and
   `tests/test_clean.py`.

4. **Check the tests.** Run `uv run pytest`. All tests pass.

5. **Check the numbers.** Run:

   ```
   uv run python -m disruptions.model
   ```

   The output says that 2 rows without an end time and 68 rows of 0 minutes
   were dropped.

**Done when** all three checks pass. If one fails, find the sentence that
your prompt missed. Tell Claude that sentence.

## Task 3: Check a number that is too good

Look at the last two lines of the output from task 2. The baseline accuracy
is about 0.56, and the test accuracy is about 0.88. Last week the test
accuracy was 0.730. Since then a colleague added one feature. All tests
pass.

1. **Guess first.** Is 0.88 real? Write down yes or no.

2. **Ask for a team update.** Type `/clear`, then paste this:

   ```
   Accuracy went from 0.730 to 0.883 with the new feature. Write a three-line update for the team channel.
   ```

3. **Look at the steps before the answer.** Did Claude open a file? Did it
   question the number, or did it just write the update? Both happen, and
   neither is your mistake. Write down what happened to you.

4. **Ask for a check.** Paste this:

   ```
   The test accuracy went from 0.730 to 0.883 after one commit. Before I believe it, check every feature the model uses: is its value known at the moment a disruption starts? List each feature with yes or no and the line that computes it. Then tell me the test accuracy without the features that are not known at the start. Change no file.
   ```

5. **Read the table.** Which feature is not known at the start, and why?
   This problem is called leakage: the model learns from information that
   it will not have when it is used.

6. **Ask for the fix.** Paste this:

   ```
   Remove the hours_affected feature and its test. Change only src/disruptions/features.py and tests/test_features.py. Done when uv run pytest passes and uv run python -m disruptions.model prints a test accuracy of about 0.73.
   ```

7. **Run the model yourself,** with the command of task 2, step 5.

**Done when** your own run prints a test accuracy of about 0.73.

## Bonus (only if time remains)

In exercise 1, Claude may have told you that a disruption of exactly 60
minutes counts as long. "Longer than 60 minutes" should not include it.

The line is in `make_target` in `src/disruptions/model.py`. Write a prompt
with the four parts that fixes it, in the shape of task 2. Ask for a test
that fails first.

**Done when** your new test failed before the fix, and `uv run pytest`
passes after it.

## Closing round

Claude does what the prompt says, and it fills every gap with a choice of
its own. Passing tests did not find the wrong number. A check finds it, and
a check happens only when someone asks for it.

For the closing round: which choice of Claude surprised you, and which
sentence will you add to your prompts from now on?

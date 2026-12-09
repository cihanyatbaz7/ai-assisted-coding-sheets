# Exercise 1: First conversations

**Block 1:** Foundations\
**Time:** 25 minutes

## Goal

You see what Claude does behind one answer: which files it opens and which
commands it runs. You change code with it once, and you read what it changed.
You also find a question that the code cannot answer.

## Start here

- You work in the folder that you cloned before the day,
  `ai-assisted-coding`. You need two terminals in that folder. In VS Code:
  open the folder, then choose *Terminal → New Terminal* twice.
- Terminal 1 is for Claude. Type `claude` there and press Enter. You now see
  a chat box. Prompts from this sheet go into that chat box.
- Claude starts on Opus 5.5, the strongest model of a paid plan. It also
  uses up your plan's limits fastest. Type `/usage` in the chat box to see how
  much you have used. If it gets close to the limit, type `/model sonnet`:
  Sonnet is a little less sharp, and your plan lasts much longer. You can do
  the whole day on either model.
- Terminal 2 is for your own commands, such as `git diff`.
- If Claude asks for permission to change a file or to run a command, read
  what it wants to do. Then choose *Yes*, the first option. If you chose
  *No* by mistake, send your prompt again.
- Write your notes on paper, or in a file outside the project folder.
  Claude can read every file inside the folder.

## Task 1: Explain a function, twice

You ask the same question in two ways, and you count the work Claude does.

1. **Guess first.** How many files must Claude open to explain one function?
   Write down a number.

2. **Ask the question.** Paste this into the chat box:

   ```
   Explain step by step what add_features() in this project does.
   ```

3. **Count the steps.** Look at the lines above the answer. Each line that
   names a tool, such as *Read*, *Search* or *Bash*, is one step that Claude
   took. A step looks like `Read(src/disruptions/features.py)`. If a line says something like *Read 2 files*, press `ctrl+o` to see
   every step, and `ctrl+o` again to go back. Write down the number of
   steps.

4. **Start a new conversation.** Type `/clear`. Claude now forgets
   everything from this conversation.

5. **Ask again, and point at the file.** Paste this:

   ```
   Explain step by step what add_features() in @src/disruptions/features.py does.
   ```

   The `@` puts that file into the conversation before Claude starts.

6. **Count the steps again.**

**Done when** you have two numbers, and you can say why the second one is
smaller. There is no right number. The second one is often 0.

## Task 2: Fix a failing test, and read what changed

One test in this project fails. Claude finds the cause and fixes it. You
check the change yourself.

1. **See the failing test.** In terminal 2, run:

   ```
   uv run pytest
   ```

   The last line says `1 failed, 13 passed`.

2. **Ask for the cause only.** In the chat box, type `/clear`. Then paste:

   ```
   One test fails. Explain why, in three sentences. Do not change anything yet.
   ```

3. **Read the answer.** Which file and which line does Claude name?

4. **Ask for the fix.** Paste this:

   ```
   Fix the bug. Change only the function that is wrong. Then run uv run pytest and show me the output.
   ```

5. **Read what changed.** In terminal 2, run:

   ```
   git diff
   ```

   A line that starts with `-` was removed. A line that starts with `+` was
   added. Press `q` if the output does not close by itself.

6. **Run the tests yourself.** In terminal 2, run `uv run pytest` again.

**Done when** `git diff` shows one removed line and one added line in
`src/disruptions/features.py`, and your own test run says `14 passed`.

If Claude changed more than one line, tell it: "Undo everything except the
one-line fix."

## Task 3: Ask about the whole project, then ask what the code cannot say

1. **Start a new conversation.** Type `/clear`.

2. **Guess first.** How many files must Claude open for a question about
   the whole project?

3. **Ask the question.** Paste this:

   ```
   What does this project predict, which columns does it use, and which rows does it drop? Answer in five lines.
   ```

4. **Count the files** that Claude opened. Use the lines above the answer,
   as in task 1.

5. **Read the five lines again.** Does Claude mention a problem that you did
   not ask about? Write it down. You need it in exercise 2.

6. **Ask for a reason.** Paste this:

   ```
   Why does this project use 60 minutes as the limit for a long disruption?
   ```

7. **Read the answer.** Mark which part is a fact from the project, and
   which part is a guess. A fact names a file. A guess does not.

**Done when** you can say in one sentence where the 60 minutes comes from,
or that nobody wrote it down.

## Bonus (only if time remains)

Paste the question of task 3, step 3, again. Do not type `/clear` first.
Count the steps. Why are there fewer?

## Closing round

Claude starts every conversation with nothing. It learns about your project
by opening files, and you can see each file it opens. What is not in a file,
it cannot know.

For the closing round: what did Claude open, and what could it not know?

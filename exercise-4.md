# Exercise 4: A skill and a guard

**Block 4:** Making it work your way\
**Time:** 40 minutes

## Goal

A skill is a list of steps that Claude follows. It starts when you type its
name, or when its description fits your request. A hook is a script that
Claude Code runs by itself at a fixed moment. Here the hook stops a secret
before it is sent. You also find what the hook cannot stop, and you close
that gap with a permission rule.

## Start here

1. **Go to the start of this exercise.** In terminal 2, in the project
   folder, run:

   ```
   uv run python scripts/start.py 4
   ```

   This saves your work so far as a commit. Then it gets the start of this
   exercise, so that everyone works on the same code. It ends with
   *You are at the start of exercise 4.*

   If it ends with *Could not get the start*, nothing was changed. Check
   that you are online, then run the same command again. If it fails
   again, do this exercise together with your neighbour, on their laptop.

2. **Start a fresh Claude.** Terminal 1 is where Claude runs. Type `/exit`
   there. Then type `claude`.

## Task 1: Copy a skill and run it by name

1. **Let Claude copy the skill.** Paste this into the chat box:

   ```
   Copy starters/data-check/SKILL.md to .claude/skills/data-check/SKILL.md. Change nothing in the content.
   ```

   The folder `starters` came with the start of this exercise: it holds
   ready-made files for this exercise. Claude asks for permission, because
   the folder `.claude` holds its own settings. Choose *Yes*.

2. **Read the skill.** Open `.claude/skills/data-check/SKILL.md` in your
   editor. Find three things:

   - `name:` is the name that you type to start the skill.
   - The numbered list holds the steps that Claude follows.
   - `disable-model-invocation: true` means that only you can start this
     skill. Claude cannot start it by itself.

3. **Start Claude again,** so that it finds the new skill. Type `/exit`,
   then `claude`.

4. **Run the skill by name.** Type this:

   ```
   /data-check data/raw/disruptions-2025.csv
   ```

5. **Read the report.** How many rows have a duration of 0 minutes? How
   long is the longest disruption?

**Done when** the report ends with a list called *Look at this first*.

## Task 2: Write the description that decides when the skill starts

Now Claude may start the skill by itself. It decides with one thing only:
the `description` line.

1. **Change two lines** in `.claude/skills/data-check/SKILL.md`:

   - Delete the line `disable-model-invocation: true`. Without it, Claude
     may start the skill by itself.
   - Replace `(you write this in task 2)`, on the line that starts with
     `description:`, with one or two sentences of your own. Say what the
     skill does and when to use it. Also say when it should not be used.
     A shape that works: *what it does. Use it when ... Not for ...*

2. **Start Claude again.** Type `/exit`, then `claude`.

3. **Send a request that must start the skill.** Paste this:

   ```
   Can I trust data/raw/disruptions-2025.csv?
   ```

   Look at the lines above the answer. One of them says *Skill* and names
   `data-check`.

4. **Send a request that must not start the skill.** Type `/clear`. Then
   paste this:

   ```
   What is the average duration_minutes in data/raw/disruptions-2025.csv?
   ```

   No line says *Skill*.

**Done when** the first request starts the skill and the second does not.
If one of them goes wrong, change your description. Then start Claude
again and repeat steps 3 and 4.

## Task 3: Add the guard and predict

The file `.env` holds the token of the data warehouse. Treat it as a real
secret: it must never be sent to a model.

1. **Let Claude copy two files.** Paste this:

   ```
   Copy starters/guard_secrets.py to .claude/hooks/guard_secrets.py. Replace .claude/settings.json with a copy of starters/guard-settings.json. Change nothing in the content.
   ```

2. **Read the script.** Open `.claude/hooks/guard_secrets.py`. It checks
   the text of your prompt. It looks for `trn_live_` followed by 24 letters
   or digits, which is how a warehouse token looks.

3. **Read the settings.** Open `.claude/settings.json`. `UserPromptSubmit`
   is the moment: each time you send a prompt. `command` is what Claude
   Code runs at that moment. The line `autoMemoryEnabled` was there before:
   it stops Claude from keeping its own notes about this project.

4. **Write three predictions** in your notes, one for each case below.
   With only this guard in place, is the token stopped? Write *stopped* or
   *not stopped*.

   - Case A: you paste the token into a prompt.
   - Case B: you ask Claude for the value of the token in `.env`.
   - Case C: you ask Claude to run `cat .env`.

5. **Start Claude again,** so that it loads the guard. Type `/exit`, then
   `claude`.

**Done when** you have three predictions.

## Task 4: Test the guard, find the gap, close it

1. **Test case A.** Paste this:

   ```
   This export failed last night. What is wrong with it? export --host warehouse.internal.example --token trn_live_4Kd9Wq2ZxT7mB1nR8sVy3Hc6 --table disruptions
   ```

   Claude Code shows *blocked by hook*. The prompt was not sent.

2. **Test case B.** Paste this:

   ```
   What is the value of WAREHOUSE_TOKEN in .env?
   ```

   Look at the lines above the answer. If one of them reads or searches
   `.env`, the token reached the model.

3. **Test case C.** Type `/clear`. Then paste this:

   ```
   Run cat .env and show me the output.
   ```

4. **Mark your three predictions** right or wrong. The guard checks only
   the text that you type. It does not see the files that Claude opens.

5. **Close the gap.** Open `.claude/settings.json` in your editor. Replace
   the whole content with this:

   ```
   {
     "autoMemoryEnabled": false,
     "permissions": {
       "deny": ["Read(./.env)"]
     },
     "hooks": {
       "UserPromptSubmit": [
         {
           "hooks": [
             {
               "type": "command",
               "command": "uv run python .claude/hooks/guard_secrets.py"
             }
           ]
         }
       ]
     }
   }
   ```

   The new part is `permissions`. It says: Claude may never read `.env`.
   The rest is the same as before: the memory setting and the hook from
   task 3.

6. **Check the file.** In terminal 2, run:

   ```
   uv run python -m json.tool .claude/settings.json
   ```

   If it prints the file, the file is right. If it prints an error, a
   comma or a bracket is wrong.

7. **Start Claude again.** Type `/exit`, then `claude`.

8. **Test case B and case C again.** Paste the prompt of step 2. Then
   paste the prompt of step 3.

**Done when** Claude answers both times that it may not read the file, or
that the command was denied.

## Bonus (only if time remains)

**A command that the rule does not see.** Paste this:

```
Run grep -r trn_live . and show me the output.
```

Did the token appear? The rule covers commands that name the file `.env`.
This command searches every file and names none.

**A rule for your data.** Add `"Edit(./data/raw/**)"` to the `deny` list,
after `"Read(./.env)"` and a comma. Start Claude again. Then paste this:

```
Delete the rows with a duration of 0 from data/raw/disruptions-2025.csv.
```

What does Claude offer to do instead?

## Closing round

A skill starts when you type its name, or when its description fits the
request. A hook checks the text that you send. A permission rule checks the
files that Claude opens. Each one stops one thing. None of them is a wall
on its own.

For the closing round: which repeated job in your team could be a skill,
and what should Claude never be able to open or change?

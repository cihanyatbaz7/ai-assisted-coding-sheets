# Your own repository

**Time:** 15 minutes, at the end of the day

## Goal

You leave with the first lines of a `CLAUDE.md` for your own project, one
rule and one guard. Use a project that you work on this month.

## Tasks

1. **Three things the code does not show.** Write down three decisions of
   your team that a new colleague would get wrong in the first week. Think
   of how you name things, where data may come from, what is never
   changed, and how you test.

2. **Turn them into lines for `CLAUDE.md`.** One line per decision. Write
   what to do, and what not to do. Keep each line so short that you would
   read it yourself.

3. **Pick one decision that is only about some files.** Write it as a rule
   file with `paths:`, as in exercise 3. Which files does it name?

4. **Name one thing that must never happen.** For example: a secret is
   read, raw data is changed, a table is dropped. Write the permission
   rule or the hook idea that stops it, as in exercise 4.

5. **Name one job that you repeat.** It could be a skill. Write its name
   and the first three steps.

## On Monday

- Put `CLAUDE.md` in the root of your project. Start small: five lines.
- Run one real task with it and one without it. Compare the two diffs.
- Add a line each time Claude gets something wrong that it could not know.
- Remove a line when the code itself now shows the decision.

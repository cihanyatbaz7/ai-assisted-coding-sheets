---
name: data-check
description: (you write this in task 2)
disable-model-invocation: true
---

Check one CSV file before anyone uses it. Only read the file: never change it.

The file to check: $ARGUMENTS
If no file is named, check data/raw/disruptions-2025.csv.

1. Load the file with pandas. Run Python with `uv run python`.
2. Report, in this order:
   - the number of rows and the number of columns;
   - for every column: its type and how many values are missing;
   - the number of rows that are complete duplicates of another row;
   - for every date column: the earliest and the latest value;
   - for every numeric column: the minimum, the median and the maximum.
3. End with a list called "Look at this first": at most five findings that could make a model or a report wrong. Give the number of rows for each finding.
4. Fix nothing and write no file.

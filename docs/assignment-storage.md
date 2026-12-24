# Assignment persistence • Pilot Day 2

A trainee must be able to close the app and resume by ID, even when Groq is unavailable. Use Python’s built-in sqlite3 and a single local table. This is a proposed implementation contract.

## File responsibilities

- `studybuddy/database.py` resolves a default file path, opens connections and initializes the table. Derive the root from `Path(__file__).resolve().parents[1]`. Append `local_data/studybuddy.db`. Create the parent folder with parents=True and exist_ok=True. Never rely on the terminal’s working directory.
- `studybuddy/assignment.py` validates fields and implements insert and read. Accept an optional keyword argument `db_path` in both functions for tests. Initialize the table on first use, including an empty database read. No model imports or calls in either module.
- `tests/test_assignment.py` uses pytest’s tmp_path fixture and a fresh file for each test. A separate in-memory connection will lose the previous schema.

## Table contract

Use CREATE TABLE IF NOT EXISTS assignments. Use fixed SQL statements with ? placeholders and pass a separate tuple of values. For a single ID the tuple is `(assignment_id,)`.

| Column | SQLite definition | Application rule |
| --- | --- | --- |
| id | INTEGER PRIMARY KEY | Return the generated cursor.lastrowid after a successful commit. |
| title | TEXT NOT NULL | Trim and reject blanks. |
| description | TEXT NOT NULL | Trim and preserve the task wording. |
| learner_level | TEXT NOT NULL | Accept school, college or professional to match the learning templates. |
| status | TEXT NOT NULL DEFAULT 'pending' | Allowed values are pending, in_progress and completed. A failed AI call must never complete a task. |
| created_at | TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP | Store UTC. |
| updated_at | TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP | Explicitly set on later edits. The default only applies at insertion. |

Use CHECK constraints for allowed levels and statuses. Reject invalid input with ValueError before writing. Return a dictionary for a found row and None for an unknown ID. Set sqlite3.Row as the row factory before querying if using dict(row).

## Write first, analyze separately

1. Validate → insert → commit → close → return the ID. Roll back on write errors. A connection context manager handles commit and rollback, but close the connection explicitly in a finally block or use contextlib.closing.
2. Reopen → fetch by ID → close → display the original assignment.
3. Only on an explicit analysis request, send approved task fields to the model. Never hold a database transaction open while awaiting a network response. When the call fails, retry analysis by ID. Never insert a second assignment for a retry.

## Restart test from the repository root

Use a synthetic task. These commands start separate Python processes. Replace 1 in the second command with the number printed by the first.

```bash
python -c "from studybuddy.assignment import create_assignment; print(create_assignment('Employee API', 'Retrieve ten employees per page', 'college'))"
python -c "from studybuddy.assignment import get_assignment; print(get_assignment(1))"
git check-ignore local_data/studybuddy.db
python -m pytest -q tests/test_assignment.py
```

Expect the same ID, title, description, level and pending status after reopening. Git should print the ignored database path. No API key is needed. Check a title containing an apostrophe, a blank description, an invalid level and a missing ID. For Day 3, simulate a timeout after saving and confirm retry preserves the same row and count.

Keep this file local. Do not store company code, personal information, raw chat transcripts or credentials. The pilot assumes a single local user and does not provide tenant isolation.

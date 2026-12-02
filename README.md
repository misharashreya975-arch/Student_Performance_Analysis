# Student Performance Tracking and Analysis System

A beginner-friendly console project using Python's standard library. It stores student data in CSV and provides student management, marks entry, performance reports, class summaries, rankings and report saving.

## Run

1. Install Python 3.10 or later.
2. Open a terminal in this folder.
3. Run `python main.py` (or `python3 main.py`).
4. Choose a menu option and follow the prompts. `students.csv` is saved beside the program.

Run the tests with `python -m unittest -v tests.py`.

## Features and assumptions

- Add, rename, delete, and search students; enter or update marks.
- Five proposal subjects: Mathematics, Physics, Chemistry, English, Python. “Maths” in the proposal example means Mathematics.
- Marks are whole numbers from 0 through 100. Averages use subjects with entered marks.
- Proposal grade bands: A+ ≥90, A ≥80, B ≥70, C ≥60, otherwise D. No marks means “Not graded.”
- Reports show strongest/weakest subjects and advise focusing on subjects below 70.
- Class summary gives each subject's mean and the mean of available student averages. Equal ranking averages share competition rank (1, 1, 3).
- `Person` is a base class; `StudentRecord` inherits it and encapsulates marks behind methods. No ML or external packages are used.

## Evidence and privacy

`students.csv` contains only its header. Use sample or approved data for demonstrations. `ACTIVITY_EVIDENCE.md` maps the implementation to Activities 3–7; `activity_diagrams/` contains report and presentation diagrams. Capture real screenshots from your own run and replace the marked placeholders in the report.

The proposal shows Suman's individual marks averaging 83.6 and a separate class example listing Suman at 87. They are kept as separate reference examples pending clarification.

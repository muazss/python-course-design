# Student Attendance Tracker

This command line Python project helps a class keep a daily attendance register. It stores the student roster and attendance in a local JSON file.

## Features

- Add students with automatically assigned IDs.
- Mark a student present, absent or late for a date.
- Correct a mark by entering it again for the same student and date.
- View the roster and a daily report with totals, including unmarked students.

## Requirements

Python 3.8 or newer. No additional packages are needed.

## Run

From the project folder, run

```bash
python3 main.py
```

Choose an option from the menu. Enter dates as `YYYY-MM-DD`. Records are saved in `attendance.json` beside the program and are available when it starts again.

## Run the tests

```bash
python3 -m unittest discover -s tests
```

The tests cover adding students, recording and correcting attendance, invalid input, and saving and loading data.

## Group roles

| Member | Role |
| --- | --- |
| To be confirmed | Program development |
| To be confirmed | Testing and review |
| To be confirmed | Documentation and demo |

Update the names and roles to match the actual group contributions.

## Demo outline

1. Add two sample students.
2. Mark their attendance for one date.
3. Show the daily report and correct one mark.
4. Restart the program and show that the records remain.

## Project inspiration

The student management menu in [Python Design](https://github.com/rajj008/Python-design) inspired this project. This version focuses on daily attendance and uses its own implementation.

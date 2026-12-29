# Student Attendance Tracker

A command line Python project for recording and reviewing daily student attendance. A teacher or class representative can add students, mark each student as present, absent or late, and view a report for a chosen date. Records are saved locally in JSON so they remain available after the program closes.

This project was developed for the Python Course Design assignment. It applies functions, lists and dictionaries, file handling, input validation and error handling to a small classroom problem.

## Project features

- **Student roster** — Add a student by name. The program assigns an ID automatically.
- **Daily attendance** — Select a student ID, enter a date and mark the student present, absent or late.
- **Corrections** — Enter another mark for the same student and date to replace the previous mark.
- **Daily report** — View each student's status and totals for present, absent, late and unmarked students.
- **Local storage** — The program saves changes in `attendance.json` beside `main.py`.
- **Input handling** — The program reports invalid dates, unknown IDs and unsupported attendance statuses.

## Project files

| File | Purpose |
| --- | --- |
| `main.py` | Starts the program and contains the menu, attendance functions and JSON storage functions. |
| `README.md` | Explains the project, setup, course requirements and demonstration plan. |
| `tests/test_attendance.py` | Contains four automated test cases using Python's `unittest` module. |
| `.gitignore` | Excludes generated Python files and local attendance data from Git. |

The program creates `attendance.json` when it first saves data. Keep real student records local and use fictional names in screenshots and demonstrations.

## Setup and run

Install Python 3.8 or newer. The project uses only the Python standard library.

1. Download or clone the repository.
2. Open a terminal in the project folder.
3. Start the program.

```bash
python3 main.py
```

On Windows, use `python main.py` if `python3` is unavailable.

### Using the menu

| Option | Action |
| --- | --- |
| 1 | Add a student by entering a name. |
| 2 | Select a student ID, enter a date in `YYYY-MM-DD` format and enter `present`, `absent` or `late`. |
| 3 | Enter a date to view the attendance report and totals. |
| 4 | View the student roster and IDs. |
| 0 | Exit the program. |

To correct an attendance mark, choose option 2 again and use the same student ID and date.

### Example session

The following example uses a fictional student.

```text
Choose an option: 1
Student name: Alex
Student added with ID 1.

Choose an option: 2
1. Alex
Student ID: 1
Date (YYYY-MM-DD): 2026-12-01
Status (present/absent/late): present
Attendance saved.

Choose an option: 3
Date (YYYY-MM-DD): 2026-12-01
1. Alex - present
Summary: present: 1, absent: 0, late: 0, unmarked: 0
```

The menu appears between actions. The example shows the main prompts and responses.

## How the code works

| Function | Responsibility |
| --- | --- |
| `load_data` and `save_data` | Read and write the roster and attendance in JSON. |
| `add_student` | Validate the name and assign a student ID. |
| `check_date` | Check and normalize the date. |
| `mark_attendance` | Validate the student and status, then store the mark for that date. |
| `daily_report` | Build the list of student statuses for a date. |
| `show_students` | Display student IDs and names. |
| `main` | Run the menu and handle user actions. |

The JSON data contains a student roster and attendance grouped by date. Each attendance entry connects a student ID to a status.

## Testing and test record

Run the automated tests from the project folder.

```bash
python3 -m unittest discover -s tests
```

| Test case | What it checks |
| --- | --- |
| Add student | A name is cleaned and a student ID is assigned. |
| Mark and correct attendance | A new mark replaces an earlier mark for the same student and date. |
| Reject invalid input | Invalid dates, statuses and student IDs raise errors. |
| Save and load | Data can be saved to a temporary JSON file and loaded again. |

The test cases are written. Record the actual test results here after running them and fixing any failures.

## Group roles

The course asks groups of 3–4 students to contribute and rotate responsibilities. Replace the placeholders with the members' names and actual contributions.

| Member | Initial responsibility |
| --- | --- |
| To be confirmed | Program development |
| To be confirmed | Testing and code review |
| To be confirmed | Documentation and demo |
| To be confirmed, if applicable | Additional development and review |

## Course schedule

| Day | Course activity | Project work |
| --- | --- | --- |
| 1 | Set up Python, VS Code and Git, then review basics. | Prepare the environment and run a small script. |
| 2 | Practice functions, file handling and error handling. | Plan the roster and attendance data and practice reading and writing JSON. |
| 3 | Choose the topic and build a working prototype. | Define the menu and implement student registration and attendance marking. |
| 4 | Finish features, write tests and README, and exchange code for review. | Complete reports and validation, run tests and review the code with another group. |
| 5 | Present the project and submit the work. | Record the demo, prepare the presentation and answer questions. |

Push genuine progress to GitHub each day as the course requires. Rotate tasks so every member can explain their contribution.

## Submission checklist

- [x] Python source with `main.py` as the entry point
- [x] English README with setup instructions and role placeholders
- [x] At least three written test cases
- [ ] Confirm group names and roles
- [ ] Run tests and record the results
- [ ] Complete peer code review
- [ ] Record a 2–3 minute screen video with English narration
- [ ] Prepare the 5-minute presentation and 2-minute Q&A
- [ ] Push progress to GitHub each working day and submit the repository link

## Demo and presentation plan

For the 2–3 minute recording, introduce the problem, add two fictional students, mark attendance, show the daily report and correct one mark. Restart the program to demonstrate that records are saved. Explain the actions in English.

For the 5-minute presentation, cover the problem, main features, code structure and test results. Leave time for each member to explain their contribution. Prepare for the 2-minute Q&A by reviewing how the program stores data and handles invalid input.

## Grading criteria

| Criterion | Weight |
| --- | --- |
| Functionality | 40% |
| Code quality | 20% |
| README and tests | 15% |
| Demo and Q&A | 15% |
| Peer evaluation | 10% |

## Project inspiration

The menu in [Python Design](https://github.com/rajj008/Python-design) inspired this project. This implementation focuses on attendance by date and daily reports.

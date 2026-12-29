# Student Management System V10.0

**Author** Muaz · [GitHub @muazss](https://github.com/muazss)

## Project overview

This Python Course Design project provides a terminal menu for managing student records during a session. A user can register a student, find a record by ID, change its details, remove it or view the full list.

The program uses functions, a class, lists, dictionaries and exception handling. Records are held in memory until the program exits.

## Start the program

Use Python 3.8 or newer. No additional packages are required.

```bash
git clone https://github.com/muazss/python-course-design.git
cd python-course-design
python3 main.py
```

On Windows, use `python main.py` if `python3` is unavailable.

## Menu guide

| Choice | What happens |
| --- | --- |
| 1 | Enter a name, gender and phone number. The program assigns a new ID. |
| 2 | Enter an ID and confirm to delete that student. |
| 3 | Enter an ID and provide the student's updated details. |
| 4 | Display the current student records in a table. |
| 0 | Confirm that you want to exit. |

### Sample walkthrough

This example uses the name Muaz and a sample phone number. The menu appears between actions.

```text
Choose an option: 1
Name: Muaz
Gender: Not specified
Phone: 012345
Student added with ID 1.

Choose an option: 4
ID     Name                     Gender         Phone
-------------------------------------------------------
1      Muaz                     Not specified  012345

Choose an option: 0
Exit the system? (yes/no): yes
Thank you for using the system!
```

## Program design

Each student is represented by a dictionary. Phone numbers are text so leading zeros are preserved.

```python
{"id": 1, "name": "Muaz", "gender": "Not specified", "phone": "012345"}
```

The `StudentManager` class keeps the records and assigns IDs. IDs remain stable when another student is deleted. The menu in `main()` reads input and calls the appropriate operation.

| File | Responsibility |
| --- | --- |
| `main.py` | Student manager, menu and input handling |
| `tests/test_students.py` | Automated tests of student operations |
| `README.md` | Setup, usage and course documentation |
| `.gitignore` | Excludes generated Python files and local data files |

## Test plan

From the project folder, run

```bash
python3 -m unittest discover -s tests
```

The five written cases cover adding, modifying and deleting students, rejecting empty details and keeping IDs unique within a session. Record the actual results after running the tests.

## Course milestones

The course asks groups of 3–4 students to share and rotate responsibilities. Replace these placeholders with the group's names and actual contributions.

| Member | Initial responsibility |
| --- | --- |
| To be confirmed | Program development |
| To be confirmed | Testing and code review |
| To be confirmed | Documentation and demo |
| To be confirmed, if applicable | Additional development and review |

| Day | Course activity | Project task |
| --- | --- | --- |
| 1 | Set up Python, VS Code and Git. | Review Python basics and run a starter script. |
| 2 | Practice functions, file handling and errors. | Plan the student record structure and input checks. |
| 3 | Choose a topic and build a prototype. | Implement the menu and student operations. |
| 4 | Finish features, tests and documentation. Exchange code for review. | Review input handling, run tests and arrange peer review. |
| 5 | Present and submit the project. | Record the demo, explain the code and answer questions. |

Push genuine progress to GitHub each working day. Each member should be able to explain their contribution.

### Submission checklist

- [x] Source code with `main.py` as the entry point
- [x] English README with setup instructions and role placeholders
- [x] At least three written test cases
- [ ] Confirm group names and roles
- [ ] Run tests and record results
- [ ] Complete peer code review
- [ ] Record a 2–3 minute screen demo with English narration
- [ ] Prepare the 5-minute presentation and 2-minute Q&A
- [ ] Push daily progress and submit the repository link

### Demo and grading

For the video, introduce the classroom problem, add two fictional students, modify one record, view the table and delete a record. Show the exit confirmation and explain the session storage. During the presentation, explain the menu, record structure and input handling. Share test results when available.

| Criterion | Weight |
| --- | --- |
| Functionality | 40% |
| Code quality | 20% |
| README and tests | 15% |
| Demo and Q&A | 15% |
| Peer evaluation | 10% |

## Limitations and next steps

Records are lost when the program exits. Empty fields and missing IDs are rejected. Phone formats and duplicate names are not checked. The interface runs in the terminal.

Possible improvements include saving records to JSON or CSV, searching by name, sorting the list, and checking phone formats and duplicates.

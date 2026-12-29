# Student Management System (V10.0)

A beginner friendly Python command line program for managing a classroom's student records during a session. Users can add, delete, modify and view students through a menu. Each record contains an ID, name, gender and phone number.

This project is for the Python Course Design assignment. It uses functions, a class, lists, dictionaries, input validation and exception handling.

## Features

- **Add student** — Enter a name, gender and phone number. The program assigns a unique ID for the session.
- **Delete student** — Enter an ID and confirm the deletion.
- **Modify student** — Enter an ID and replace the student's name, gender and phone number.
- **View all students** — Display the current records in a table.
- **Safe exit** — Confirm before leaving the menu.

## Requirements

Python 3.8 or newer is recommended. The program uses the Python standard library and needs no additional packages.

## Getting started

Download the repository from [Python Course Design](https://github.com/muazss/python-course-design), or clone it with

```bash
git clone https://github.com/muazss/python-course-design.git
cd python-course-design
python3 main.py
```

On Windows, use `python main.py` if `python3` is unavailable.

## Using the menu

| Option | Action |
| --- | --- |
| 1 | Add a student. |
| 2 | Delete a student by ID after confirmation. |
| 3 | Modify a student's details by ID. |
| 4 | View all students. |
| 0 | Exit after confirmation. |

Records exist only while the program is running. Use fictional student information when demonstrating the project.

### Example session

The following example shows selected prompts and responses. The menu appears between actions.

```text
Choose an option: 1
Name: Alice
Gender: F
Phone: 012345
Student added with ID 1.

Choose an option: 4
ID     Name                     Gender         Phone
-------------------------------------------------------
1      Alice                    F              012345

Choose an option: 0
Exit the system? (yes/no): yes
Thank you for using the system!
```

## Code structure

| File | Purpose |
| --- | --- |
| `main.py` | Contains the student manager, menu and input functions. |
| `tests/test_students.py` | Contains automated tests for the student manager. |
| `README.md` | Explains setup, usage and course requirements. |
| `.gitignore` | Excludes generated Python files and local data files from Git. |

The `StudentManager` class keeps a list of student dictionaries and assigns IDs. Its methods add, find, delete and modify records. The menu in `main()` calls these methods after reading user input.

A record has this structure

```python
{"id": 1, "name": "Alice", "gender": "F", "phone": "012345"}
```

Phone numbers are stored as text to preserve leading zeros. IDs remain stable when other records are deleted.

## Tests

Run the tests from the project folder with

```bash
python3 -m unittest discover -s tests
```

The five written cases cover adding, modifying and deleting students, rejecting empty details and avoiding reuse of IDs during a session. Run the tests and record the actual results before submission.

## Known limitations

- Records are stored in memory and are lost when the program exits.
- Empty fields and missing student IDs are rejected. Phone number formats and duplicate names are not checked.
- The program has a terminal menu and does not include a graphical interface.

## Possible improvements

- [ ] Save and load records using JSON or CSV.
- [ ] Search for students by name.
- [ ] Sort the student list.
- [ ] Add phone format validation and duplicate detection.

## Course requirements

### Group roles

The course asks groups of 3–4 students to share and rotate responsibilities. Replace the placeholders with names and actual contributions.

| Member | Initial responsibility |
| --- | --- |
| To be confirmed | Program development |
| To be confirmed | Testing and code review |
| To be confirmed | Documentation and demo |
| To be confirmed, if applicable | Additional development and review |

### Weekly schedule

| Day | Course activity | Project work |
| --- | --- | --- |
| 1 | Set up Python, VS Code and Git. | Run a starter script and review Python basics. |
| 2 | Practice functions, file handling and error handling. | Practice input validation and plan the student record structure. |
| 3 | Choose the topic and build a prototype. | Implement the menu and student operations. |
| 4 | Finish features, tests and README, and exchange code for review. | Review input handling, run tests and arrange peer review. |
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

### Demo and presentation

For the video, introduce the classroom problem, add two fictional students, modify one record, view the table and delete a record. Show the exit confirmation and explain that records are held in memory for the session.

For the presentation, explain the menu, the student record structure and input handling. Share the test results once available. Each member should explain their contribution and be ready for questions.

### Grading criteria

| Criterion | Weight |
| --- | --- |
| Functionality | 40% |
| Code quality | 20% |
| README and tests | 15% |
| Demo and Q&A | 15% |
| Peer evaluation | 10% |

## Inspiration

The menu and feature ideas follow the [Python Design](https://github.com/rajj008/Python-design) example. The program and tests in this repository were written for this project.

# Student Management System

**Author** Muaz · [GitHub @muazss](https://github.com/muazss)

## Project overview

This Python Course Design project provides a terminal menu for managing student records during a session. It uses functions, a class, lists, dictionaries and exception handling. Records stay in memory until the program exits.

## Requirements and getting started

### Requirements

- Python 3.8 or newer
- A terminal
- No additional Python packages

### Getting started

Clone the repository and start the program.

```bash
git clone https://github.com/muazss/python-course-design.git
cd python-course-design
python3 main.py
```

On Windows, use `python main.py` if `python3` is unavailable.

## Features

| Operation | Result |
| --- | --- |
| Add | Create a student with a name, gender and phone number. The program assigns an ID. |
| Delete | Remove a student by ID after confirmation. |
| Modify | Update a student's details using their ID. |
| View | Display the current records in a table. |
| Exit | Ask for confirmation before closing the program. |

## Usage

Choose an option at the menu. Enter a student ID when deleting or modifying a record.

| Key | Action |
| --- | --- |
| `1` | Add student |
| `2` | Delete student |
| `3` | Modify student |
| `4` | View all students |
| `0` | Exit |

### Example session

The example uses a sample phone number. The menu appears between actions.

```text
Choose an option: 3
Student ID: 1
Name: Muaz Ahmed
Gender: M
Phone: 098765
------------------------------------------------------------
Student updated.
------------------------------------------------------------
Delete a student

Choose an option: 2
Student ID: 1
Delete Muaz Ahmed? (yes/no): 
yes
Student deleted.
------------------------------------------------------------
View after deletion
Choose an option: 4
No students recorded yet.
This assumes only one student was added. These outputs match your GitHub code.


## Code structure

| Component | Responsibility |
| --- | --- |
| `main()` | Runs the menu and dispatches actions. |
| `print_menu()` | Displays the available choices. |
| `read_student_id()` | Reads and checks a numeric ID. |
| `read_details()` | Prompts for the student's details. |
| `show_students()` | Prints the current records. |
| `StudentManager` | Adds, finds, modifies and deletes records. |

The implementation is in `main.py`. Automated cases are in `tests/test_students.py`. The `.gitignore` file excludes generated Python files and local data files.

### Data model

`StudentManager` stores a list of dictionaries. Each dictionary represents one student.

```python
{"id": 1, "name": "Muaz", "gender": "Not specified", "phone": "012345"}
```

The phone number is text to preserve leading zeros. IDs remain stable when another student is deleted.

## Test plan

From the project folder, run

```bash
python3 -m unittest discover -s tests
```

The five cases cover adding, modifying and deleting students, rejecting empty details and keeping IDs unique within a session. The local run on December 29, 2026 passed all five cases.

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
- [x] Run tests and record results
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

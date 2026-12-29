"""Track daily student attendance from a command line menu."""

import json
from datetime import date
from pathlib import Path


DATA_FILE = Path(__file__).with_name("attendance.json")
STATUSES = ("present", "absent", "late")


def load_data(path=DATA_FILE):
    if not path.exists():
        return {"students": {}, "attendance": {}}
    with path.open(encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(key), dict) for key in ("students", "attendance")
    ):
        raise ValueError("Invalid attendance data format.")
    return data


def save_data(data, path=DATA_FILE):
    temporary_path = path.with_suffix(path.suffix + ".tmp")
    with temporary_path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)
        file.write("\n")
    temporary_path.replace(path)


def add_student(data, name):
    name = name.strip()
    if not name:
        raise ValueError("Student name cannot be empty.")
    student_id = str(max((int(key) for key in data["students"]), default=0) + 1)
    data["students"][student_id] = name
    return student_id


def check_date(value):
    try:
        return date.fromisoformat(value).isoformat()
    except ValueError:
        raise ValueError("Enter a valid date in YYYY-MM-DD format.") from None


def mark_attendance(data, day, student_id, status):
    day = check_date(day)
    status = status.strip().lower()
    if student_id not in data["students"]:
        raise ValueError("Student ID not found.")
    if status not in STATUSES:
        raise ValueError("Status must be present, absent or late.")
    data["attendance"].setdefault(day, {})[student_id] = status


def daily_report(data, day):
    day = check_date(day)
    records = data["attendance"].get(day, {})
    return [
        (student_id, name, records.get(student_id, "unmarked"))
        for student_id, name in data["students"].items()
    ]


def show_students(data):
    if not data["students"]:
        print("No students added yet.")
    for student_id, name in data["students"].items():
        print(f"{student_id}. {name}")


def main():
    try:
        data = load_data()
    except (OSError, ValueError) as error:
        print(f"Could not load attendance data: {error}")
        return

    while True:
        print("\nStudent Attendance Tracker")
        print("1. Add student\n2. Mark attendance\n3. View daily report")
        print("4. View student roster\n0. Exit")
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                student_id = add_student(data, input("Student name: "))
                save_data(data)
                print(f"Student added with ID {student_id}.")
            elif choice == "2":
                if not data["students"]:
                    print("Add a student first.")
                    continue
                show_students(data)
                student_id = input("Student ID: ").strip()
                day = input("Date (YYYY-MM-DD): ").strip()
                status = input("Status (present/absent/late): ")
                mark_attendance(data, day, student_id, status)
                save_data(data)
                print("Attendance saved.")
            elif choice == "3":
                day = input("Date (YYYY-MM-DD): ").strip()
                rows = daily_report(data, day)
                counts = {status: 0 for status in (*STATUSES, "unmarked")}
                for student_id, name, status in rows:
                    print(f"{student_id}. {name} - {status}")
                    counts[status] += 1
                print("Summary:", ", ".join(f"{key}: {value}" for key, value in counts.items()))
            elif choice == "4":
                show_students(data)
            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("Choose a number from the menu.")
        except ValueError as error:
            print(error)
        except OSError as error:
            print(f"Could not save attendance data: {error}. Exiting.")
            break


if __name__ == "__main__":
    main()

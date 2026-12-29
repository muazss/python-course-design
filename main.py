"""Manage student records during a command line session."""

VERSION = "10.0"


class StudentManager:
    """Keep student records in memory while the program is running."""

    def __init__(self):
        self.students = []
        self.next_id = 1

    @staticmethod
    def clean_details(name, gender, phone):
        details = {
            "name": name.strip(),
            "gender": gender.strip(),
            "phone": phone.strip(),
        }
        if not all(details.values()):
            raise ValueError("Name, gender and phone are required.")
        return details

    def add_student(self, name, gender, phone):
        details = self.clean_details(name, gender, phone)
        student = {"id": self.next_id, **details}
        self.students.append(student)
        self.next_id += 1
        return student

    def find_student(self, student_id):
        for student in self.students:
            if student["id"] == student_id:
                return student
        raise ValueError("Student ID not found.")

    def delete_student(self, student_id):
        student = self.find_student(student_id)
        self.students.remove(student)

    def modify_student(self, student_id, name, gender, phone):
        student = self.find_student(student_id)
        details = self.clean_details(name, gender, phone)
        student.update(details)


def print_menu():
    print("=" * 40)
    print(f"Student Management System V{VERSION}")
    print("1. Add student")
    print("2. Delete student")
    print("3. Modify student")
    print("4. View all students")
    print("0. Exit")
    print("=" * 40)


def read_student_id():
    try:
        student_id = int(input("Student ID: ").strip())
    except ValueError:
        raise ValueError("Enter a numeric student ID.") from None
    if student_id < 1:
        raise ValueError("Student ID must be positive.")
    return student_id


def read_details():
    return input("Name: "), input("Gender: "), input("Phone: ")


def show_students(students):
    if not students:
        print("No students recorded yet.")
        return
    print(f"{'ID':<6} {'Name':<24} {'Gender':<14} Phone")
    print("-" * 55)
    for student in students:
        print(
            f"{student['id']:<6} {student['name']:<24} "
            f"{student['gender']:<14} {student['phone']}"
        )


def main():
    manager = StudentManager()
    try:
        while True:
            print_menu()
            choice = input("Choose an option: ").strip()
            try:
                if choice == "1":
                    student = manager.add_student(*read_details())
                    print(f"Student added with ID {student['id']}.")
                elif choice == "2":
                    student_id = read_student_id()
                    student = manager.find_student(student_id)
                    if input(f"Delete {student['name']}? (yes/no): ").strip().lower() == "yes":
                        manager.delete_student(student_id)
                        print("Student deleted.")
                    else:
                        print("Deletion cancelled.")
                elif choice == "3":
                    student_id = read_student_id()
                    manager.find_student(student_id)
                    manager.modify_student(student_id, *read_details())
                    print("Student updated.")
                elif choice == "4":
                    show_students(manager.students)
                elif choice == "0":
                    answer = input("Exit the system? (yes/no): ").strip().lower()
                    if answer == "yes":
                        print("Thank you for using the system!")
                        break
                    if answer != "no":
                        print("Enter yes or no.")
                else:
                    print("Choose a number from the menu.")
            except ValueError as error:
                print(error)
    except (EOFError, KeyboardInterrupt):
        print("\nExiting the system.")


if __name__ == "__main__":
    main()

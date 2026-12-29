import unittest

from main import StudentManager


class StudentManagerTests(unittest.TestCase):
    def setUp(self):
        self.manager = StudentManager()

    def test_add_student(self):
        student = self.manager.add_student(" Alice ", " F ", " 012345 ")
        self.assertEqual(student, {"id": 1, "name": "Alice", "gender": "F", "phone": "012345"})

    def test_modify_student(self):
        student = self.manager.add_student("Alice", "F", "012345")
        self.manager.modify_student(student["id"], "Alice Lee", "F", "098765")
        self.assertEqual(self.manager.find_student(1)["name"], "Alice Lee")
        self.assertEqual(self.manager.find_student(1)["phone"], "098765")

    def test_delete_student(self):
        self.manager.add_student("Alice", "F", "012345")
        self.manager.delete_student(1)
        self.assertEqual(self.manager.students, [])
        with self.assertRaises(ValueError):
            self.manager.find_student(1)

    def test_reject_empty_details(self):
        with self.assertRaises(ValueError):
            self.manager.add_student(" ", "F", "012345")
        self.assertEqual(self.manager.students, [])

    def test_ids_are_not_reused(self):
        self.manager.add_student("Alice", "F", "012345")
        self.manager.delete_student(1)
        student = self.manager.add_student("Bob", "M", "098765")
        self.assertEqual(student["id"], 2)


if __name__ == "__main__":
    unittest.main()

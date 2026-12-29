import tempfile
import unittest
from pathlib import Path

from main import add_student, daily_report, load_data, mark_attendance, save_data


class AttendanceTests(unittest.TestCase):
    def setUp(self):
        self.data = {"students": {}, "attendance": {}}

    def test_add_student(self):
        student_id = add_student(self.data, " Alice ")
        self.assertEqual(student_id, "1")
        self.assertEqual(self.data["students"][student_id], "Alice")

    def test_mark_and_correct_attendance(self):
        student_id = add_student(self.data, "Alice")
        mark_attendance(self.data, "2026-12-01", student_id, "present")
        mark_attendance(self.data, "2026-12-01", student_id, "late")
        self.assertEqual(daily_report(self.data, "2026-12-01"), [("1", "Alice", "late")])

    def test_reject_invalid_input(self):
        student_id = add_student(self.data, "Alice")
        with self.assertRaises(ValueError):
            mark_attendance(self.data, "2026-02-30", student_id, "present")
        with self.assertRaises(ValueError):
            mark_attendance(self.data, "2026-12-01", student_id, "unknown")
        with self.assertRaises(ValueError):
            mark_attendance(self.data, "2026-12-01", "99", "present")

    def test_save_and_load(self):
        add_student(self.data, "Alice")
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "attendance.json"
            save_data(self.data, path)
            self.assertEqual(load_data(path), self.data)


if __name__ == "__main__":
    unittest.main()

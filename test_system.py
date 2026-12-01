import unittest
from main import SUBJECTS, add_student, find_student, update_marks, delete_student, calculate_total, calculate_percentage, calculate_grade, class_statistics

class StudentMarksTests(unittest.TestCase):
    def setUp(self):
        self.students = []
        self.marks = {subject: 80 for subject in SUBJECTS}

    def test_add_and_search(self):
        add_student(self.students, "Test Student", "T01", self.marks)
        self.assertIsNotNone(find_student(self.students, "t01"))

    def test_duplicate_roll_rejected(self):
        add_student(self.students, "Test Student", "T01", self.marks)
        with self.assertRaises(ValueError):
            add_student(self.students, "Another", "T01", self.marks)

    def test_invalid_marks_rejected(self):
        bad = dict(self.marks)
        bad["Python"] = 101
        with self.assertRaises(ValueError):
            add_student(self.students, "Test", "T02", bad)

    def test_calculations(self):
        self.assertEqual(calculate_total(self.marks), 400)
        self.assertAlmostEqual(calculate_percentage(self.marks), 80.0)
        self.assertEqual(calculate_grade(80), "A")

    def test_update_and_delete(self):
        add_student(self.students, "Test Student", "T01", self.marks)
        update_marks(self.students, "T01", "Python", 95)
        self.assertEqual(find_student(self.students, "T01")["marks"]["Python"], 95)
        self.assertTrue(delete_student(self.students, "T01"))
        self.assertIsNone(find_student(self.students, "T01"))

    def test_class_statistics_empty(self):
        self.assertEqual(class_statistics([])["count"], 0)

if __name__ == "__main__":
    unittest.main()
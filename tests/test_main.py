"""main.py модулінің count_students функциясының тесті."""

import io
import os
import sys
import unittest
from contextlib import redirect_stdout

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import main  # noqa: E402
from student import Student  # noqa: E402


class TestCountStudents(unittest.TestCase):

    def setUp(self):
        main.students.clear()

    def test_count_students(self):
        main.students.append(Student("101", "Ali", "IS-23", 3.5))
        main.students.append(Student("102", "Dana", "IS-24", 3.8))
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            main.count_students()
        self.assertIn("Total students: 2", buffer.getvalue())


if __name__ == "__main__":
    unittest.main()

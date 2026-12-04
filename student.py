"""student.py — студент туралы ақпаратты сақтайтын класс."""


class Student:
    """Студенттің ID, аты, тобы және GPA мәндерін сақтайды."""

    def __init__(self, student_id, name, group, gpa):
        self.student_id = student_id
        self.name = name
        self.group = group
        self.gpa = gpa

    def display(self):
        """Студент туралы ақпаратты бір жол түрінде қайтарады."""
        return (
            f"ID: {self.student_id}, "
            f"Name: {self.name}, "
            f"Group: {self.group}, "
            f"GPA: {self.gpa}"
        )

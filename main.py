"""main.py — Student Management System негізгі бағдарламасы."""

from student import Student

students = []


def add_student():
    """Жаңа студент қосады."""
    student_id = input("Student ID: ").strip()
    name = input("Student name: ").strip()
    group = input("Group: ").strip()
    try:
        gpa = float(input("GPA: "))
    except ValueError:
        print("GPA must be a number!")
        return

    if any(s.student_id == student_id for s in students):
        print("This ID already exists!")
        return

    if not 0 <= gpa <= 4:
        print("GPA must be between 0 and 4!")
        return

    student = Student(student_id, name, group, gpa)
    students.append(student)
    print("Student added successfully!")


def show_students():
    """Барлық студенттерді көрсетеді."""
    if not students:
        print("Student list is empty!")
        return
    for student in students:
        print(student.display())


def search_student():
    """Студентті ID бойынша іздейді."""
    student_id = input("Enter Student ID: ").strip()
    found = False
    for student in students:
        if student.student_id == student_id:
            print(student.display())
            found = True
            break
    if not found:
        print("Student not found!")


def calculate_average_gpa():
    """Студенттердің орташа GPA көрсеткішін есептейді."""
    if not students:
        print("No students available!")
        return
    average = sum(s.gpa for s in students) / len(students)
    print(f"Average GPA: {average:.2f}")


def count_students():
    """Студенттердің жалпы санын көрсетеді."""
    print(f"Total students: {len(students)}")


def menu():
    """Бағдарлама мәзірі."""
    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add student")
        print("2. Show students")
        print("3. Search student")
        print("4. Calculate average GPA")
        print("5. Count students")
        print("0. Exit")
        choice = input("Choose option: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            show_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            calculate_average_gpa()
        elif choice == "5":
            count_students()
        elif choice == "0":
            print("Program finished.")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    menu()

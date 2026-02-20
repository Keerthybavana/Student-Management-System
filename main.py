import json
import sqlite3  # <-- Needed for IntegrityError
from models import Student, Course, Enrollment
from db_functions import (
    insert_student,
    insert_course,
    insert_enrollment,
    get_students_by_department,
    close_connection
)
from exceptions import DepartmentNotFoundError

students_backup = []
courses_backup = []

# ----------------------- Add Student -----------------------
def add_student():
    try:
        student_id = int(input("Student ID: "))
        name = input("Name: ")
        age = int(input("Age: "))
        department = input("Department: ")

        student = Student(student_id, name, age, department)
        insert_student(student)

        students_backup.append(student.__dict__)
        print(f"Student {name} added successfully.")

    except ValueError:
        print("Invalid input. Please enter correct data types.")
    except sqlite3.IntegrityError:
        print(f"Error: Student ID {student_id} already exists. Use a different ID.")

# ----------------------- Add Course -----------------------
def add_course():
    try:
        course_id = int(input("Course ID: "))
        name = input("Name: ")
        credits = input("Credits: ")

        if not credits:
            raise ValueError("Credits cannot be empty.")

        credits = int(credits)
        course = Course(course_id, name, credits)
        insert_course(course)

        courses_backup.append(course.__dict__)
        print(f"Course {name} added successfully.")

    except ValueError as e:
        print(f"Error: {e}")
    except sqlite3.IntegrityError:
        print(f"Error: Course ID {course_id} already exists. Use a different ID.")

# ----------------------- Enroll Student -----------------------
def enroll_student():
    try:
        student_id = int(input("Student ID: "))
        course_id = int(input("Course ID: "))

        insert_enrollment(student_id, course_id)
        print(f"Student {student_id} enrolled in course {course_id}.")

    except Exception as e:
        print("Enrollment failed:", e)

# ----------------------- View Students by Department -----------------------
def view_by_department():
    dept = input("Enter Department: ")
    students = get_students_by_department(dept)

    if not students:
        raise DepartmentNotFoundError(f"The department {dept} has no students.")

    for s in students:
        student_id, name, age, department = s
        print(f"ID:{student_id}, Name:{name}, Age:{age}, Dept:{department}")

# ----------------------- Save Backup to JSON -----------------------
def save_to_file():
    with open("students.json", "w") as f:
        json.dump(students_backup, f, indent=4)

# ----------------------- Main Menu -----------------------
def menu():
    while True:
        print("\n1. Add Student")
        print("2. View Students by Department")
        print("3. Add Course")
        print("4. Enroll Student")
        print("5. Exit")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                add_student()
            elif choice == "2":
                view_by_department()
            elif choice == "3":
                add_course()
            elif choice == "4":
                enroll_student()
            elif choice == "5":
                save_to_file()
                close_connection()
                print("Exiting the menu. Goodbye!")
                break
            else:
                print("Invalid option.")

        except DepartmentNotFoundError as e:
            print("Error:", e)

# ----------------------- Run Program -----------------------
if __name__ == "__main__":
    menu()
import sqlite3

conn = sqlite3.connect("appdb.db")  
cursor = conn.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS Students (
                    id INTEGER PRIMARY KEY,
                    name TEXT,
                    age INTEGER,
                    department TEXT
                 )""")
cursor.execute("""CREATE TABLE IF NOT EXISTS Courses (
                    id INTEGER PRIMARY KEY,
                    name TEXT,
                    credits INTEGER
                 )""")
cursor.execute("""CREATE TABLE IF NOT EXISTS Enrollments (
                    student_id INTEGER,
                    course_id INTEGER,
                    FOREIGN KEY(student_id) REFERENCES Students(id),
                    FOREIGN KEY(course_id) REFERENCES Courses(id)
                 )""")
conn.commit()


def insert_student(student):
    cursor.execute(
        "INSERT INTO Students (id, name, age, department) VALUES (?, ?, ?, ?)",
        (student.student_id, student.name, student.age, student.department)
    )
    conn.commit()


def insert_course(course):
    cursor.execute(
        "INSERT INTO Courses (id, name, credits) VALUES (?, ?, ?)",
        (course.course_id, course.name, course.credits)
    )
    conn.commit()


def insert_enrollment(student_id, course_id):
    cursor.execute(
        "INSERT INTO Enrollments (student_id, course_id) VALUES (?, ?)",
        (student_id, course_id)
    )
    conn.commit()


def get_students_by_department(dept):
    cursor.execute("SELECT * FROM Students WHERE department = ?", (dept,))
    return cursor.fetchall()


def close_connection():
    conn.close()
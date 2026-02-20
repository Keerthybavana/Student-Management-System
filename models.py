class Student:
    def __init__(self, student_id, name, age, department):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.department = department


class Course:
    def __init__(self, course_id, name, credits):
        self.course_id = course_id
        self.name = name
        self.credits = credits


class Enrollment:
    def __init__(self, student, course):
        self.student = student
        self.course = course

    def get_info(self):
        return f"Student: {self.student.name}, Course: {self.course.name}"
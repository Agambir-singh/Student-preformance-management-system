import json
import os
from models.student import Student

class DataStore:
    """
    Handles all JSON file interactions.
    Stores students, their marks, passwords, and grade visibility.
    Demonstrates abstraction + encapsulation.
    """

    def __init__(self, filename="database.json"):
        self.filename = filename
        if not os.path.exists(self.filename):
            self._initialize_file()

    def _initialize_file(self):  # private method
        data = {
            "students": []  # only student data is stored; teacher login is hardcoded
        }
        self._write(data)

    # ---------------------- Internal Helpers ----------------------

    def _read(self):
        with open(self.filename, "r") as f:
            return json.load(f)

    def _write(self, data):
        with open(self.filename, "w") as f:
            json.dump(data, f, indent=4)

    # ---------------------- Student Operations ----------------------

    def get_all_students(self):
        data = self._read()
        return [Student.from_dict(s) for s in data.get("students", [])]

    def save_all_students(self, student_list):
        data = {"students": [s.to_dict() for s in student_list]}
        self._write(data)

    def add_student(self, student_obj):
        students = self.get_all_students()

        # Prevent duplicate roll numbers
        for s in students:
            if s.roll_number == student_obj.roll_number:
                raise Exception("Student with this roll number already exists!")

        students.append(student_obj)
        self.save_all_students(students)

    def remove_student(self, roll_number):
        students = self.get_all_students()
        new_list = [s for s in students if s.roll_number != roll_number]
        self.save_all_students(new_list)

    def update_student(self, updated_student):
        students = self.get_all_students()

        for i, s in enumerate(students):
            if s.roll_number == updated_student.roll_number:
                students[i] = updated_student
                self.save_all_students(students)
                return

        raise Exception("Student not found!")

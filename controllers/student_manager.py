import json
import os
from models.student import Student


class StudentManager:
    def __init__(self):
        self.file_path = "database.json"
        self.students = self.load_all_students()

    # ---------------- LOAD ----------------
    def load_all_students(self):
        if not os.path.exists(self.file_path):
            return []

        with open(self.file_path, "r") as f:
            data = json.load(f)

        # SUPPORT BOTH FORMATS:
        # 1. New format:  { "students": [ ... ] }
        # 2. Old format:  [ ... ]
        if isinstance(data, dict) and "students" in data:
            raw_students = data["students"]
        else:
            raw_students = data

        students = []
        for item in raw_students:
            students.append(Student.from_dict(item))

        return students

    # ---------------- SAVE ----------------
    def save_all_students(self, students=None):
        if students is None:
            students = self.students

        json_data = []
        for s in students:
            json_data.append(s.to_dict())

        # ALWAYS save in wrapped format
        final = {"students": json_data}

        with open(self.file_path, "w") as f:
            json.dump(final, f, indent=4)

    # ---------------- ADD STUDENT ----------------
    def add_student(self, name, roll, department, password, subjects):
        # Prevent duplicate roll numbers
        for s in self.students:
            if s.roll_number == roll:
                raise Exception("Roll number already exists!")

        new_student = Student(
            name=name,
            roll_number=roll,
            department=department,
            password=password,
            subjects=subjects,
            subject_marks=None  # auto-create empty subject_marks
        )

        self.students.append(new_student)
        self.save_all_students()

    # ---------------- REMOVE STUDENT ----------------
    def remove_student(self, roll):
        self.students = [s for s in self.students if s.roll_number != roll]
        self.save_all_students()

    # ---------------- GET ALL ----------------
    def get_all_students(self):
        return self.students

class Student:
    def __init__(self, name, roll_number, department, password, subjects, subject_marks=None, marks=None, show_grade=False):
        self.name = name
        self.roll_number = roll_number
        self.department = department
        self._password = password
        self.subjects = subjects

        # NEW system for multi-subject marks
        if subject_marks is not None:
            # Already in new format
            self.subject_marks = subject_marks
        else:
            # Convert old single-mark format into the new dict format
            self.subject_marks = {}
            if marks is not None:
                # Old format: one set of marks only
                for subject in subjects:
                    self.subject_marks[subject] = {
                        "mst": marks.get("mst"),
                        "lab_eval": marks.get("lab_eval"),
                        "est": marks.get("est")
                    }
            else:
                for subject in subjects:
                    self.subject_marks[subject] = {
                        "mst": None,
                        "lab_eval": None,
                        "est": None
                    }

        self.show_grade = show_grade

    # Password check
    def check_password(self, pw):
        return pw == self._password
    def change_password(self, new_password):
        """Updates the student's password."""
        self._password = new_password

    # For saving to JSON
    def to_dict(self):
        return {
            "name": self.name,
            "roll_number": self.roll_number,
            "department": self.department,
            "password": self._password,
            "subjects": self.subjects,
            "subject_marks": self.subject_marks,
            "show_grade": self.show_grade
        }

    @staticmethod
    def from_dict(data):
        return Student(
            name=data["name"],
            roll_number=data["roll_number"],
            department=data["department"],
            password=data["password"],
            subjects=data["subjects"],
            subject_marks=data.get("subject_marks"),
            marks=data.get("marks"),  # backward compatibility
            show_grade=data.get("show_grade", False)
        )

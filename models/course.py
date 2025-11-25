from models.subject import Subject

class Course:
    """
    Represents a Course containing multiple subjects.
    Demonstrates aggregation (Course has many Subjects).
    """

    def __init__(self, course_name, subjects=None):
        self.course_name = course_name
        self.subjects = subjects if subjects else []  # list of Subject objects

    def add_subject(self, subject_name, subject_code=None):
        subject = Subject(subject_name, subject_code)
        self.subjects.append(subject)

    def get_details(self):
        subject_list = ", ".join([sub.get_info() for sub in self.subjects])
        return f"Course: {self.course_name} | Subjects: {subject_list}"

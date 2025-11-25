from models.student import Student
from controllers.student_manager import StudentManager

class MarksManager:
    def __init__(self):
        self.std_manager = StudentManager()

    def update_marks(self, roll_number, subject, mst, lab_eval, est):
        students = self.std_manager.get_all_students()
        for s in students:
            if s.roll_number == roll_number:
                # Ensure subject exists
                if subject not in s.subject_marks:
                    s.subject_marks[subject] = {"mst": None, "lab_eval": None, "est": None}

                # Update values
                s.subject_marks[subject]["mst"] = mst
                s.subject_marks[subject]["lab_eval"] = lab_eval
                s.subject_marks[subject]["est"] = est

                self.std_manager.save_all_students(students)
                return True

        return False

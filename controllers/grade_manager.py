from controllers.data_store import DataStore

class GradeManager:
    """
    Controls grade visibility.
    Now supports enabling grade visibility for ALL STUDENTS at once.
    """

    def __init__(self):
        self.store = DataStore()

    # ---------------------- OLD FUNCTION (keep for safety) ----------------------
    def set_grade_visibility(self, roll_number, visible: bool):
        students = self.store.get_all_students()

        for s in students:
            if s.roll_number == roll_number:
                s.show_grade = visible
                self.store.update_student(s)
                return True

        return False

    # ---------------------- NEW FUNCTION ----------------------
    def set_grade_visibility_for_all(self):
        """
        Makes grade visible for ALL students if their marks are complete.
        If any student's marks are incomplete, grade remains hidden for them.
        """
        students = self.store.get_all_students()
        updated = False

        for s in students:
            if s.marks.is_complete():
                s.show_grade = True
            else:
                s.show_grade = False

            self.store.update_student(s)
            updated = True

        return updated

    # ---------------------- Check visibility ----------------------
    def can_view_grade(self, roll_number):
        students = self.store.get_all_students()
        for s in students:
            if s.roll_number == roll_number:
                return s.show_grade
        return False

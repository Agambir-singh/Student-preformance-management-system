from controllers.data_store import DataStore
from models.teacher import Teacher

class LoginManager:
    """
    Handles login for both Teacher and Student.
    Teacher login is hardcoded.
    Student login is validated from database.json.
    """

    def __init__(self):
        self.store = DataStore()
        # Hardcoded teacher
        self.teacher = Teacher(username="admin", password="admin123")

    # ---------------------- Teacher Login ----------------------
    def teacher_login(self, username, password):
        if username == self.teacher.username and password == self.teacher._password:
            return True
        return False

    # ---------------------- Student Login ----------------------
    def student_login(self, roll_number, password):
        students = self.store.get_all_students()
        for s in students:
            if s.roll_number == roll_number and s.check_password(password):
                return s  # return student object
        return None

    # ---------------------- Student Password Change ----------------------
    def change_student_password(self, roll_number, new_password):
        students = self.store.get_all_students()
        for s in students:
            if s.roll_number == roll_number:
                s.change_password(new_password)
                self.store.update_student(s)
                return True
        return False

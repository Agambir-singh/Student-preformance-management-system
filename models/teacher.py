from models.user import User

class Teacher(User):
    """
    Teacher inherits from User.
    Hardcoded login will be handled in LoginManager,
    but this class represents a teacher entity if needed.

    Demonstrates inheritance + polymorphism.
    """

    def __init__(self, username="admin", password="admin123", department="General"): 
        super().__init__(username, password)
        self.department = department

    def get_details(self):  # polymorphic method
        return f"Teacher Username: {self.username}, Department: {self.department}"

class User:
    """
    Base User class.
    Parent of Student and Teacher.
    Demonstrates: Inheritance, Encapsulation.
    """

    def __init__(self, username, password):
        self._username = username          # protected attribute
        self._password = password          # protected (plain-text for simplicity)

    @property
    def username(self):
        return self._username

    def check_password(self, pwd):
        return self._password == pwd

    def change_password(self, new_pwd):
        if not new_pwd:
            raise ValueError("Password cannot be empty")
        self._password = new_pwd

    def get_details(self):
        """Polymorphic method to be overridden by Student/Teacher"""
        return f"Username: {self._username}"

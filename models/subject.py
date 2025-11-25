class Subject:
    """
    Represents a school/college subject.
    Simple model used when assigning subjects to students.
    """

    def __init__(self, name, code=None):
        self.name = name
        self.code = code if code else name[:3].upper()

    def get_info(self):
        return f"{self.name} ({self.code})"

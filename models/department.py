class Department:
    """
    Simple Department model.
    Used to categorize students/teachers logically.
    """

    def __init__(self, name, hod=None):
        self.name = name
        self.hod = hod  # Head of Department (optional)

    def get_info(self):
        return f"Department: {self.name}, HOD: {self.hod if self.hod else 'Not Assigned'}"

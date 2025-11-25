class Grade:
    """
    Calculates grade based on total score (out of 100).
    Demonstrates simple abstraction.
    """

    def __init__(self, total_score):
        self.total_score = total_score

    def get_grade(self):
        if self.total_score is None:
            return "Marks incomplete"

        if self.total_score >= 90:
            return "A+"
        elif self.total_score >= 80:
            return "A"
        elif self.total_score >= 70:
            return "B"
        elif self.total_score >= 60:
            return "C"
        elif self.total_score >= 50:
            return "D"
        else:
            return "F"

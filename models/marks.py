class Marks:
    """
    Represents MST, LAB EVAL, and EST marks.
    Demonstrates encapsulation and clean data handling.
    """

    def __init__(self, mst=None, lab_eval=None, est=None):
        # None means "not assigned yet"
        self.mst = mst
        self.lab_eval = lab_eval
        self.est = est

    def is_complete(self):
        """Returns True only if all three marks are filled."""
        return self.mst is not None and self.lab_eval is not None and self.est is not None

    def total_score(self):
        """Returns total score out of 100 if all marks exist."""
        if not self.is_complete():
            return None
        return self.mst + self.lab_eval + self.est

    def to_dict(self):
        return {
            "mst": self.mst,
            "lab_eval": self.lab_eval,
            "est": self.est
        }

    @staticmethod
    def from_dict(data):
        if not data:
            return Marks()
        return Marks(
            mst=data.get("mst"),
            lab_eval=data.get("lab_eval"),
            est=data.get("est")
        )

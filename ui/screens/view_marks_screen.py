import tkinter as tk
from tkinter import font as tkfont

class ViewMarksScreen(tk.Frame):
    """
    Displays marks in a table:
    Subject | MST | LAB EVAL | EST
    """

    def __init__(self, parent, controller):
        super().__init__(parent, bg=controller.BACKGROUND)
        self.controller = controller
        self.student = None

        PRIMARY = "#2E7D32"
        CARD = "#FFFFFF"

        self.title_font = tkfont.Font(family="Arial", size=28, weight="bold")
        self.label_font = tkfont.Font(family="Arial", size=14)
        self.value_font = tkfont.Font(family="Arial", size=14)
        self.button_font = tkfont.Font(family="Arial", size=14)

        header = tk.Frame(self, bg=PRIMARY, height=80)
        header.pack(fill="x")

        self.header_label = tk.Label(header, text="View Marks", fg="white", bg=PRIMARY, font=self.title_font)
        self.header_label.pack(pady=15)

        self.card = tk.Frame(self, bg=CARD, bd=2, relief="groove")
        self.card.place(relx=0.5, rely=0.52, anchor="center", width=780, height=540)

        tk.Button(
            self.card, text="Back",
            bg="#cccccc", fg="black",
            font=self.button_font, bd=0,
            width=20, pady=6,
            command=lambda: controller.show_frame("StudentDashboard")
        ).pack(side="bottom", pady=10)

    # ---------------------------------------------------
    def refresh(self):
        dashboard = self.controller.frames["StudentDashboard"]
        self.student = dashboard.student

        # Clear everything except back button
        for widget in list(self.card.winfo_children()):
            if isinstance(widget, tk.Button):
                continue
            widget.destroy()

        # Title
        tk.Label(
            self.card,
            text=f"Marks for {self.student.name}",
            bg=self.card["bg"],
            font=("Arial", 20, "bold")
        ).pack(pady=20)

        # Table Header
        table = tk.Frame(self.card, bg=self.card["bg"])
        table.pack(pady=10)

        headers = ["Subject", "MST", "LAB EVAL", "EST"]
        for h in headers:
            tk.Label(table, text=h, font=("Arial", 14, "bold"), bg=self.card["bg"], width=15).grid(row=0, column=headers.index(h), padx=5, pady=5)

        # Table Rows
        row_i = 1
        for subject, marks in self.student.subject_marks.items():
            mst = marks.get("mst", "Not Assigned")
            lab = marks.get("lab_eval", "Not Assigned")
            est = marks.get("est", "Not Assigned")

            values = [subject, mst, lab, est]
            for col_i, val in enumerate(values):
                tk.Label(
                    table, text=val, font=("Arial", 14),
                    bg=self.card["bg"], width=15
                ).grid(row=row_i, column=col_i, padx=5, pady=5)

            row_i += 1

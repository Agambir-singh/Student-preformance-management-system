import tkinter as tk
from tkinter import font as tkfont
from controllers.student_manager import StudentManager

class TeacherDashboard(tk.Frame):
    """
    Material Green themed Teacher Dashboard.
    Grade system removed. Buttons resized.
    """

    def __init__(self, parent, controller):
        super().__init__(parent, bg=controller.BACKGROUND)
        self.controller = controller
        self.manager = StudentManager()

        # Theme
        PRIMARY = "#2E7D32"
        CARD = "#FFFFFF"

        # Fonts
        self.title_font = tkfont.Font(family="Arial", size=28, weight="bold")
        self.button_font = tkfont.Font(family="Arial", size=14)

        # ================= HEADER =================
        header = tk.Frame(self, bg=PRIMARY, height=80)
        header.pack(fill="x")

        tk.Label(
            header,
            text="Teacher Dashboard",
            fg="white",
            bg=PRIMARY,
            font=self.title_font
        ).pack(pady=15)

        # ================= MAIN CONTENT =================
        content = tk.Frame(self, bg=controller.BACKGROUND)
        content.pack(fill="both", expand=True)

        # Center Card
        card = tk.Frame(content, bg=CARD, bd=2, relief="groove")
        card.place(relx=0.5, rely=0.5, anchor="center", width=650, height=520)

        # Buttons — reduced size
        tk.Button(
            card, text="Add Student",
            bg=PRIMARY, fg="white",
            font=self.button_font, bd=0,
            width=18, pady=6,
            command=lambda: controller.show_frame("AddStudentScreen")
        ).pack(pady=25)

        tk.Button(
            card, text="Remove Student",
            bg=PRIMARY, fg="white",
            font=self.button_font, bd=0,
            width=18, pady=6,
            command=lambda: controller.show_frame("RemoveStudentScreen")
        ).pack(pady=25)

        tk.Button(
            card, text="Edit Marks",
            bg=PRIMARY, fg="white",
            font=self.button_font, bd=0,
            width=18, pady=6,
            command=lambda: controller.show_frame("EditMarksScreen")
        ).pack(pady=25)

        tk.Button(
            card, text="Back to Login",
            bg="#cccccc", fg="black",
            font=self.button_font, bd=0,
            width=18, pady=6,
            command=lambda: controller.show_frame("LoginScreen")
        ).pack(pady=25)

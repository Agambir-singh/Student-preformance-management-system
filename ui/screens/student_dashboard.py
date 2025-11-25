import tkinter as tk
from tkinter import font as tkfont
from controllers.login_manager import LoginManager

class StudentDashboard(tk.Frame):
    """
    Student Dashboard (Grades removed, buttons resized)
    """

    def __init__(self, parent, controller):
        super().__init__(parent, bg=controller.BACKGROUND)
        self.controller = controller
        self.student = None

        self.login_manager = LoginManager()

        # Theme
        PRIMARY = "#2E7D32"
        CARD = "#FFFFFF"

        # Fonts
        self.title_font = tkfont.Font(family="Arial", size=28, weight="bold")
        self.button_font = tkfont.Font(family="Arial", size=14)
        self.label_font = tkfont.Font(family="Arial", size=13)

        # HEADER
        header = tk.Frame(self, bg=PRIMARY, height=80)
        header.pack(fill="x")
        self.header_label = tk.Label(
            header, text="Student Dashboard",
            fg="white", bg=PRIMARY, font=self.title_font
        )
        self.header_label.pack(pady=15)

        # MAIN AREA
        content = tk.Frame(self, bg=controller.BACKGROUND)
        content.pack(fill="both", expand=True)

        # Center Card
        self.card = tk.Frame(content, bg=CARD, bd=2, relief="groove")
        self.card.place(relx=0.5, rely=0.5, anchor="center", width=650, height=520)

        self.show_main_buttons()

    # ---------------------------------------------------
    def set_student(self, student_obj):
        self.student = student_obj
        self.header_label.config(text=f"Welcome, {self.student.name}")

    # ---------------------------------------------------
    def show_main_buttons(self):
        self.clear_card()

        PRIMARY = "#2E7D32"

        tk.Button(
            self.card, text="View Marks",
            bg=PRIMARY, fg="white",
            font=self.button_font, bd=0,
            width=18, pady=6,
            command=lambda: self.controller.show_frame("ViewMarksScreen")
        ).pack(pady=25)

        tk.Button(
            self.card, text="Change Password",
            bg=PRIMARY, fg="white",
            font=self.button_font, bd=0,
            width=18, pady=6,
            command=self.show_change_password
        ).pack(pady=25)

        tk.Button(
            self.card, text="Back to Login",
            bg="#cccccc", fg="black",
            font=self.button_font, bd=0,
            width=18, pady=6,
            command=lambda: self.controller.show_frame("LoginScreen")
        ).pack(pady=25)

        self.message_label = tk.Label(self.card, text="", fg="red", bg=self.controller.CARD)
        self.message_label.pack()

    # ---------------------------------------------------
    def show_change_password(self):
        self.clear_card()

        tk.Label(
            self.card,
            text="Change Password",
            bg=self.controller.CARD,
            font=("Arial", 20, "bold")
        ).pack(pady=20)

        tk.Label(self.card, text="New Password:", bg=self.controller.CARD).pack(pady=10)
        new_pwd_entry = tk.Entry(self.card, show="*")
        new_pwd_entry.pack(pady=5)

        def save_pwd():
            new_pwd = new_pwd_entry.get()
            if not new_pwd:
                self.message_label.config(text="Password cannot be empty", fg="red")
                return
            self.login_manager.change_student_password(self.student.roll_number, new_pwd)
            self.message_label.config(text="Password Updated ✔", fg="green")
            self.student._password = new_pwd
            self.show_main_buttons()

        tk.Button(
            self.card, text="Save",
            bg="#66BB6A", fg="white",
            font=self.button_font, bd=0,
            width=18, pady=6,
            command=save_pwd
        ).pack(pady=15)

        tk.Button(
            self.card, text="Back",
            bg="#cccccc", fg="black",
            font=self.button_font, bd=0,
            width=18, pady=6,
            command=self.show_main_buttons
        ).pack()

    # ---------------------------------------------------
    def clear_card(self):
        for widget in self.card.winfo_children():
            widget.destroy()

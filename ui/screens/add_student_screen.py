import tkinter as tk
from tkinter import font as tkfont
from controllers.student_manager import StudentManager

class AddStudentScreen(tk.Frame):
    """
    Material Green Add Student Screen
    (Buttons resized, layout preserved)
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
        self.label_font = tkfont.Font(family="Arial", size=14)
        self.button_font = tkfont.Font(family="Arial", size=14)

        # ---------- HEADER ----------
        header = tk.Frame(self, bg=PRIMARY, height=80)
        header.pack(fill="x")

        tk.Label(
            header,
            text="Add Student",
            fg="white",
            bg=PRIMARY,
            font=self.title_font
        ).pack(pady=15)

        # ---------- CARD ----------
        card = tk.Frame(self, bg=CARD, bd=2, relief="groove")
        card.place(relx=0.5, rely=0.52, anchor="center", width=650, height=540)

        # Name
        tk.Label(card, text="Student Name:", bg=CARD, font=self.label_font).pack(pady=10)
        self.name_entry = tk.Entry(card, font=self.label_font, width=30)
        self.name_entry.pack(pady=5)

        # Roll Number
        tk.Label(card, text="Roll Number:", bg=CARD, font=self.label_font).pack(pady=10)
        self.roll_entry = tk.Entry(card, font=self.label_font, width=30)
        self.roll_entry.pack(pady=5)

        # Department
        tk.Label(card, text="Department:", bg=CARD, font=self.label_font).pack(pady=10)
        self.dept_entry = tk.Entry(card, font=self.label_font, width=30)
        self.dept_entry.pack(pady=5)

        # Subjects
        tk.Label(card, text="Subjects (comma separated):", bg=CARD, font=self.label_font).pack(pady=10)
        self.subjects_entry = tk.Entry(card, font=self.label_font, width=30)
        self.subjects_entry.pack(pady=5)

        # Password
        tk.Label(card, text="Password:", bg=CARD, font=self.label_font).pack(pady=10)
        self.password_entry = tk.Entry(card, show="*", font=self.label_font, width=30)
        self.password_entry.pack(pady=5)

        # Save Button (smaller)
        tk.Button(
            card,
            text="Save Student",
            bg=PRIMARY,
            fg="white",
            font=self.button_font,
            bd=0,
            width=18,
            pady=6,
            command=self.save_student
        ).pack(pady=20)

        # Back Button (smaller)
        tk.Button(
            card,
            text="Back",
            bg="#cccccc",
            fg="black",
            font=self.button_font,
            bd=0,
            width=18,
            pady=6,
            command=lambda: controller.show_frame("TeacherDashboard")
        ).pack()

        # Message Label
        self.message_label = tk.Label(card, text="", fg="red", bg=CARD, font=self.label_font)
        self.message_label.pack(pady=10)

    # ---------- SAVE ----------
    def save_student(self):
        name = self.name_entry.get()
        roll = self.roll_entry.get()
        dept = self.dept_entry.get()
        subjects = [s.strip() for s in self.subjects_entry.get().split(',') if s.strip()]
        password = self.password_entry.get()

        if not (name and roll and dept and subjects and password):
            self.message_label.config(text="All fields are required!", fg="red")
            return

        try:
            self.manager.add_student(name, roll, dept, password, subjects)
            self.message_label.config(text="Student added successfully!", fg="green")

            # Reset fields
            self.name_entry.delete(0, tk.END)
            self.roll_entry.delete(0, tk.END)
            self.dept_entry.delete(0, tk.END)
            self.subjects_entry.delete(0, tk.END)
            self.password_entry.delete(0, tk.END)

        except Exception as e:
            self.message_label.config(text=str(e), fg="red")

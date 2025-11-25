import tkinter as tk
from controllers.login_manager import LoginManager


class LoginScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.manager = LoginManager()

        self.configure(bg="#E8F5E9")   # same background as dashboard

        self.build_ui()

    def build_ui(self):
        # ==== HEADER BAR ====
        header = tk.Frame(self, bg="#2E7D32", height=80)
        header.pack(fill="x")

        tk.Label(
            header,
            bg="#2E7D32",
            fg="white",
            font=("Arial", 26, "bold")
        ).pack(pady=15)

        # ==== MAIN CARD ====
        card = tk.Frame(self, bg="white", bd=2, relief="groove")
        card.place(relx=0.5, rely=0.55, anchor="center", width=600, height=400)

        tk.Label(card, text="Login", bg="white", font=("Arial", 24, "bold")).pack(pady=25)

        # Buttons in card
        btn_student = tk.Button(
            card,
            text="Login as Student",
            bg="#2E7D32",
            fg="white",
            width=20,
            font=("Arial", 14),
            command=self.student_page
        )
        btn_student.pack(pady=15)

        btn_teacher = tk.Button(
            card,
            text="Login as Teacher",
            bg="#2E7D32",
            fg="white",
            width=20,
            font=("Arial", 14),
            command=self.teacher_page
        )
        btn_teacher.pack(pady=5)

        # For showing error messages later
        self.msg = tk.Label(card, text="", bg="white", fg="red", font=("Arial", 12))
        self.msg.pack(pady=10)

        self.card = card

    # ========================== STUDENT LOGIN FORM ==========================

    def student_page(self):
        self.clear_card()
        tk.Label(self.card, text="Student Login", bg="white", font=("Arial", 22, "bold")).pack(pady=20)

        tk.Label(self.card, text="Roll No", bg="white").pack()
        self.roll_entry = tk.Entry(self.card, font=("Arial", 14))
        self.roll_entry.pack(pady=5)

        tk.Label(self.card, text="Password", bg="white").pack()
        self.pw_entry = tk.Entry(self.card, show="*", font=("Arial", 14))
        self.pw_entry.pack(pady=5)

        tk.Button(self.card, text="Login", bg="#2E7D32", fg="white", width=20,
                  font=("Arial", 14), command=self.login_student).pack(pady=15)

        tk.Button(self.card, text="Back", bg="lightgray", width=20,
                  font=("Arial", 12), command=self.build_ui).pack()

        self.msg = tk.Label(self.card, text="", bg="white", fg="red")
        self.msg.pack(pady=10)

    def login_student(self):
        roll = self.roll_entry.get()
        pw = self.pw_entry.get()

        student = self.manager.student_login(roll, pw)
        if student:
            self.controller.frames["StudentDashboard"].student = student
            self.controller.show_frame("StudentDashboard")
        else:
            self.msg.config(text="Invalid credentials")

    # ========================== TEACHER LOGIN FORM ==========================

    def teacher_page(self):
        self.clear_card()
        tk.Label(self.card, text="Teacher Login", bg="white", font=("Arial", 22, "bold")).pack(pady=20)

        tk.Label(self.card, text="Username", bg="white").pack()
        self.u_entry = tk.Entry(self.card, font=("Arial", 14))
        self.u_entry.pack(pady=5)

        tk.Label(self.card, text="Password", bg="white").pack()
        self.p_entry = tk.Entry(self.card, show="*", font=("Arial", 14))
        self.p_entry.pack(pady=5)

        tk.Button(self.card, text="Login", bg="#2E7D32", fg="white", width=20,
                  font=("Arial", 14), command=self.login_teacher).pack(pady=15)

        tk.Button(self.card, text="Back", bg="lightgray", width=20,
                  font=("Arial", 12), command=self.build_ui).pack()

        self.msg = tk.Label(self.card, text="", bg="white", fg="red")
        self.msg.pack(pady=10)

    def login_teacher(self):
        u = self.u_entry.get()
        p = self.p_entry.get()

        if self.manager.teacher_login(u, p):
            self.controller.show_frame("TeacherDashboard")
        else:
            self.msg.config(text="Invalid credentials")

    # ========================== UTILITY ==========================

    def clear_card(self):
        for w in self.card.winfo_children():
            w.destroy()

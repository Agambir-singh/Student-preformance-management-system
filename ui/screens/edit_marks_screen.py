import tkinter as tk
from tkinter import font as tkfont
from controllers.student_manager import StudentManager
from controllers.marks_manager import MarksManager


class EditMarksScreen(tk.Frame):
    """
    Material Green themed Edit Marks screen.
    Auto-fills existing stored marks for the selected subject.
    """

    def __init__(self, parent, controller):
        super().__init__(parent, bg=controller.BACKGROUND)

        self.controller = controller
        self.student_manager = StudentManager()
        self.marks_manager = MarksManager()

        self.selected_student = None
        self.selected_subject = None

        # Theme
        PRIMARY = "#2E7D32"
        CARD = "#FFFFFF"

        # Fonts
        self.title_font = tkfont.Font(family="Arial", size=28, weight="bold")
        self.label_font = tkfont.Font(family="Arial", size=14)
        self.button_font = tkfont.Font(family="Arial", size=14)

        # ================= HEADER =================
        header = tk.Frame(self, bg=PRIMARY, height=80)
        header.pack(fill="x")

        tk.Label(
            header,
            text="Edit Marks",
            fg="white",
            bg=PRIMARY,
            font=self.title_font
        ).pack(pady=15)

        # ================= MAIN CONTENT =================
        content = tk.Frame(self, bg=controller.BACKGROUND)
        content.pack(fill="both", expand=True)

        # LEFT PANEL
        self.left_frame = tk.Frame(content, bg=CARD, bd=2, relief="groove")
        self.left_frame.place(relx=0.23, rely=0.5, anchor="center", width=420, height=550)

        tk.Label(
            self.left_frame,
            text="Select Student",
            bg=CARD,
            font=("Arial", 20, "bold")
        ).pack(pady=10)

        # Scrollable student list
        list_container = tk.Frame(self.left_frame, bg=CARD)
        list_container.pack(fill="both", expand=True, pady=5)

        canvas = tk.Canvas(list_container, bg=CARD, highlightthickness=0)
        scrollbar = tk.Scrollbar(list_container, orient="vertical", command=canvas.yview)

        self.student_list_frame = tk.Frame(canvas, bg=CARD)
        self.student_list_frame.bind(
            "<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=self.student_list_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # RIGHT PANEL
        self.right_frame = tk.Frame(content, bg=CARD, bd=2, relief="groove")
        self.right_frame.place(relx=0.72, rely=0.5, anchor="center", width=500, height=550)

        # Initially blank right panel
        self.build_initial_right_panel()

    # ---------------------------------------------------
    def build_initial_right_panel(self):
        for w in self.right_frame.winfo_children():
            w.destroy()

        tk.Label(
            self.right_frame,
            text="Select a student from the left",
            bg="#FFFFFF",
            font=("Arial", 18, "bold")
        ).pack(pady=40)

        tk.Button(
            self.right_frame, text="Back",
            bg="#cccccc", fg="black",
            font=self.button_font, bd=0,
            width=18, pady=6,
            command=lambda: self.controller.show_frame("TeacherDashboard")
        ).pack(pady=20)

    # ---------------------------------------------------
    def select_student(self, student_obj):
        self.selected_student = student_obj
        self.show_subject_buttons()

    # ---------------------------------------------------
    def show_subject_buttons(self):
        for w in self.right_frame.winfo_children():
            w.destroy()

        tk.Label(
            self.right_frame,
            text=f"Subjects of {self.selected_student.name}",
            bg="#FFFFFF",
            font=("Arial", 18, "bold")
        ).pack(pady=20)

        PRIMARY = "#2E7D32"

        for subject in self.selected_student.subjects:
            tk.Button(
                self.right_frame, text=subject,
                bg=PRIMARY, fg="white",
                font=self.button_font, bd=0,
                width=18, pady=6,
                command=lambda s=subject: self.show_mark_inputs(s)
            ).pack(pady=8)

        tk.Button(
            self.right_frame, text="Back",
            bg="#cccccc", fg="black",
            font=self.button_font, bd=0,
            width=18, pady=6,
            command=self.build_initial_right_panel
        ).pack(pady=20)

    # ---------------------------------------------------
    def show_mark_inputs(self, subject):
        self.selected_subject = subject

        # Get existing saved marks for autofill
        marks = self.selected_student.subject_marks.get(subject, {})
        mst_value = marks.get("mst")
        lab_value = marks.get("lab_eval")
        est_value = marks.get("est")

        for w in self.right_frame.winfo_children():
            w.destroy()

        tk.Label(
            self.right_frame,
            text=f"Enter Marks for {subject}",
            bg="#FFFFFF",
            font=("Arial", 20, "bold")
        ).pack(pady=20)

        # ---------- MST ----------
        tk.Label(self.right_frame, text="MST (30):", bg="#FFFFFF", font=self.label_font).pack()
        self.mst_entry = tk.Entry(self.right_frame, font=self.label_font)
        self.mst_entry.pack(pady=5)
        if mst_value is not None:
            self.mst_entry.insert(0, mst_value)

        # ---------- LAB EVAL ----------
        tk.Label(self.right_frame, text="LAB EVAL (30):", bg="#FFFFFF", font=self.label_font).pack()
        self.lab_entry = tk.Entry(self.right_frame, font=self.label_font)
        self.lab_entry.pack(pady=5)
        if lab_value is not None:
            self.lab_entry.insert(0, lab_value)

        # ---------- EST ----------
        tk.Label(self.right_frame, text="EST (40):", bg="#FFFFFF", font=self.label_font).pack()
        self.est_entry = tk.Entry(self.right_frame, font=self.label_font)
        self.est_entry.pack(pady=5)
        if est_value is not None:
            self.est_entry.insert(0, est_value)

        # Save button
        tk.Button(
            self.right_frame, text="Save",
            bg="#66BB6A", fg="white",
            font=self.button_font, bd=0,
            width=18, pady=6,
            command=self.save_marks
        ).pack(pady=15)

        tk.Button(
            self.right_frame, text="Back",
            bg="#cccccc", fg="black",
            font=self.button_font, bd=0,
            width=18, pady=6,
            command=self.show_subject_buttons
        ).pack()

        self.message_label = tk.Label(
            self.right_frame,
            text="", fg="red",
            bg="#FFFFFF",
            font=self.label_font
        )
        self.message_label.pack(pady=10)

    # ---------------------------------------------------
    def save_marks(self):
        try:
            mst = float(self.mst_entry.get()) if self.mst_entry.get() else None
            lab = float(self.lab_entry.get()) if self.lab_entry.get() else None
            est = float(self.est_entry.get()) if self.est_entry.get() else None
        except ValueError:
            self.message_label.config(text="Marks must be integers or decimals", fg="red")
            return

        if mst is not None and not (0 <= mst <= 30):
            self.message_label.config(text="MST must be 0–30", fg="red")
            return
        if lab is not None and not (0 <= lab <= 30):
            self.message_label.config(text="LAB must be 0–30", fg="red")
            return
        if est is not None and not (0 <= est <= 40):
            self.message_label.config(text="EST must be 0–40", fg="red")
            return

        self.marks_manager.update_marks(
            self.selected_student.roll_number,
            self.selected_subject,
            mst, lab, est
        )

        self.message_label.config(text="Marks updated ✔", fg="green")

    # ---------------------------------------------------
    def refresh(self):
        for w in self.student_list_frame.winfo_children():
            w.destroy()

        students = self.student_manager.get_all_students()

        for s in students:
            info = f"{s.roll_number} - {s.name}"
            tk.Button(
                self.student_list_frame,
                text=info,
                bg="#FFFFFF", fg="black",
                font=self.button_font,
                bd=0,
                width=30, pady=4,
                anchor="w",
                command=lambda st=s: self.select_student(st)
            ).pack(fill="x", pady=4)

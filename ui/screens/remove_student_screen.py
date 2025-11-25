import tkinter as tk
from tkinter import font as tkfont
from controllers.student_manager import StudentManager


class RemoveStudentScreen(tk.Frame):
    """
    Updated Remove Student Screen:
    - MULTI-SELECTION of students
    - Toggle student selection on left list
    - Right panel shows selected count
    - Remove all selected at once
    """

    def __init__(self, parent, controller):
        super().__init__(parent, bg=controller.BACKGROUND)

        self.controller = controller
        self.manager = StudentManager()

        # Stores selected student objects
        self.selected_students = []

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
            text="Remove Students",
            fg="white",
            bg=PRIMARY,
            font=self.title_font
        ).pack(pady=15)

        # ================= MAIN CONTENT =================
        content = tk.Frame(self, bg=controller.BACKGROUND)
        content.pack(fill="both", expand=True)

        # LEFT PANEL — Student List
        self.left_frame = tk.Frame(content, bg=CARD, bd=2, relief="groove")
        self.left_frame.place(relx=0.28, rely=0.5, anchor="center", width=450, height=540)

        tk.Label(
            self.left_frame,
            text="Select Students",
            bg=CARD,
            font=("Arial", 20, "bold")
        ).pack(pady=15)

        list_container = tk.Frame(self.left_frame, bg=CARD)
        list_container.pack(fill="both", expand=True, pady=10)

        canvas = tk.Canvas(list_container, bg=CARD, highlightthickness=0)
        scrollbar = tk.Scrollbar(list_container, orient="vertical", command=canvas.yview)

        self.list_frame = tk.Frame(canvas, bg=CARD)
        self.list_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

        canvas.create_window((0, 0), window=self.list_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # RIGHT PANEL — Actions
        self.right_frame = tk.Frame(content, bg=CARD, bd=2, relief="groove")
        self.right_frame.place(relx=0.72, rely=0.5, anchor="center", width=450, height=540)

        self.build_right_initial()

    # ---------------------------------------------------
    def build_right_initial(self):
        """Initial right panel state."""
        for w in self.right_frame.winfo_children():
            w.destroy()

        tk.Label(
            self.right_frame,
            text="No students selected",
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
    def toggle_student(self, student, button):
        """Add/remove a student from the selection list."""
        if student in self.selected_students:
            # deselect
            self.selected_students.remove(student)
            button.config(bg="#FFFFFF", fg="black")
        else:
            # select
            self.selected_students.append(student)
            button.config(bg="#A5D6A7", fg="black")  # light green highlight

        self.update_right_panel()

    # ---------------------------------------------------
    def update_right_panel(self):
        """Refresh right panel based on selected students."""
        for w in self.right_frame.winfo_children():
            w.destroy()

        if not self.selected_students:
            self.build_right_initial()
            return

        # Header
        tk.Label(
            self.right_frame,
            text=f"{len(self.selected_students)} Selected",
            bg="#FFFFFF",
            font=("Arial", 22, "bold")
        ).pack(pady=20)

        # Show list of selected students
        for student in self.selected_students:
            tk.Label(
                self.right_frame,
                text=f"{student.roll_number} - {student.name}",
                bg="#FFFFFF",
                font=self.label_font
            ).pack(pady=2)

        # Remove All Button
        tk.Button(
            self.right_frame,
            text="Remove Selected Students",
            bg="#D32F2F",
            fg="white",
            font=self.button_font,
            bd=0,
            width=22, pady=6,
            command=self.remove_selected
        ).pack(pady=25)

        # Back Button
        tk.Button(
            self.right_frame,
            text="Back",
            bg="#cccccc",
            fg="black",
            font=self.button_font,
            bd=0,
            width=18, pady=6,
            command=self.build_right_initial
        ).pack(pady=10)

    # ---------------------------------------------------
    def remove_selected(self):
        """Remove all selected students at once."""
        for student in self.selected_students:
            try:
                self.manager.remove_student(student.roll_number)
            except Exception:
                pass

        # Reset selection
        self.selected_students = []

        # Refresh UI
        self.refresh()
        self.build_right_initial()

    # ---------------------------------------------------
    def refresh(self):
        """Reload student list on left panel."""
        for w in self.list_frame.winfo_children():
            w.destroy()

        students = self.manager.get_all_students()

        if not students:
            tk.Label(
                self.list_frame,
                text="No students found",
                bg="#FFFFFF",
                font=self.label_font
            ).pack(pady=10)
            return

        # Create toggle buttons for students
        for s in students:
            info = f"{s.roll_number} - {s.name}"
            btn = tk.Button(
                self.list_frame,
                text=info,
                bg="#FFFFFF",
                fg="black",
                bd=0,
                width=30,
                pady=4,
                font=self.button_font,
                anchor="w"
            )
            btn.pack(fill="x", pady=4)

            # bind toggle
            btn.configure(command=lambda st=s, b=btn: self.toggle_student(st, b))

import tkinter as tk
from ui.screens.login_screen import LoginScreen
from ui.screens.student_dashboard import StudentDashboard
from ui.screens.teacher_dashboard import TeacherDashboard
from ui.screens.add_student_screen import AddStudentScreen
from ui.screens.remove_student_screen import RemoveStudentScreen
from ui.screens.edit_marks_screen import EditMarksScreen
from ui.screens.view_marks_screen import ViewMarksScreen


class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Student Performance Management System")
        self.geometry("1200x700")
        self.resizable(False, False)

        # Theme colors
        self.PRIMARY = "#2E7D32"
        self.ACCENT = "#66BB6A"
        self.CARD = "#FFFFFF"
        self.BACKGROUND = "#E8F5E9"
        self.TEXT = "#333333"

        container = tk.Frame(self, bg=self.BACKGROUND)
        container.pack(fill="both", expand=True)

        self.frames = {}

        screens = {
            "LoginScreen": LoginScreen,
            "StudentDashboard": StudentDashboard,
            "TeacherDashboard": TeacherDashboard,
            "AddStudentScreen": AddStudentScreen,
            "RemoveStudentScreen": RemoveStudentScreen,
            "EditMarksScreen": EditMarksScreen,
            "ViewMarksScreen": ViewMarksScreen,
        }

        for name, ScreenClass in screens.items():
            frame = ScreenClass(container, self)
            frame.place(relwidth=1, relheight=1)   # <<< FIX
            self.frames[name] = frame

        self.show_frame("LoginScreen")

    def show_frame(self, name):
        frame = self.frames[name]

        if hasattr(frame, "refresh"):
            frame.refresh()

        frame.tkraise()

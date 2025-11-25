# Student Performance Management System

A complete Python project built using **OOP Principles + Tkinter GUI**, designed for school/college submissions. This system includes **two roles**:

* **Teacher** – manages students, marks, and grade visibility.
* **Student** – logs in to view marks and change password.

This README explains everything needed to understand, run, and present the project.

---

# 📁 Folder Structure

```
StudentPerformanceSystem/
│
├── models/
│   ├── user.py
│   ├── student.py
│   ├── teacher.py
│   ├── marks.py
│   ├── grade.py
│   ├── department.py
│   ├── subject.py
│   ├── course.py
│
├── controllers/
│   ├── data_store.py
│   ├── login_manager.py
│   ├── student_manager.py
│   ├── marks_manager.py
│   ├── grade_manager.py
│
├── ui/
│   ├── login_ui.py
│   ├── teacher_dashboard.py
│   ├── student_dashboard.py
│   ├── add_student_ui.py
│   ├── remove_student_ui.py
│   ├── edit_marks_ui.py
│   ├── view_marks_ui.py
│   ├── toggle_grade_ui.py
│
├── database.json
├── main.py
└── README.md
```

---

# 🔐 Login System

## **Teacher Login (Hardcoded)**

```
Username: admin
Password: admin123
```

## **Student Login**

When a teacher adds a student, they set a password.
Student logs in using:

```
Username = Roll Number
Password = Assigned Password
```

---

# 👨‍🏫 Teacher Features

* Add Student (with password + subjects)
* Remove Student
* Edit Marks (MST, LAB EVAL, EST)
* Toggle Grade Visibility (Show / Hide)
* View all students

### Marks Format

* MST → 30 marks
* LAB EVAL → 30 marks
* EST → 40 marks
* Total → 100 marks

---

# 👨‍🎓 Student Features

* Login using Roll No + Password
* View updated marks
* View grade **only when teacher enables it**
* Change password

---

# 🧠 OOP Concepts Used

## **1. Inheritance**

* `Student` and `Teacher` inherit from `User`.
* Code reuse + shared login structure.

## **2. Encapsulation**

* Student passwords stored in protected attributes.
* Marks stored and updated only through managers.

## **3. Polymorphism**

* `get_details()` behaves differently in each class.
* Score + Grade calculation uses overridden logic.

## **4. Abstraction**

* Managers hide internal logic (login, data storage, mark editing).
* UI interacts only via managers.

---

# 📝 How to Run the Project

### Step 1 — Install Python 3

### Step 2 — Open Terminal in Project Folder

```
python main.py
```

The **Login Portal** will appear.

---

# 🧪 Testing the System

### 1. Login as Teacher

* Username: admin
* Password: admin123

Try adding a student.

### 2. Login as Student

Use roll number + password set during creation.

### 3. Edit Marks

Go to:
Teacher Dashboard → Edit Marks

### 4. Show/Hide Grade

Teacher Dashboard → Toggle Grade

---

# 📚 Viva Questions & Answers

### **Q1. What OOP concepts did you use?**

I used all four pillars: inheritance, encapsulation, abstraction, and polymorphism.

### **Q2. How is inheritance implemented?**

`Student` and `Teacher` inherit from the base class `User`.

### **Q3. What is encapsulation? How is it used here?**

Passwords are stored as protected attributes and can only be changed via methods.

### **Q4. What is polymorphism in your project?**

`get_details()` method behaves differently for Student and Teacher.

### **Q5. What does abstraction mean?**

Complex operations (login, file storage, marks update) are hidden in manager classes.

### **Q6. Why did you use Tkinter?**

It is a built-in Python GUI library — simple, reliable, and perfect for small projects.

---

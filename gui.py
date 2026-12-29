import tkinter as tk
from tkinter import ttk, messagebox

from main import Address, Professor, Student, Course


# --- Test Data ---
addr = Address("42 Oak St", "Boston", "02116")
prof = Professor("Dr. Smith", "smith@uni.edu", addr, "P101")
student = Student("Jane Doe", "jane@uni.edu", addr, "S001")

courses = [
    Course("CS101", "Intro to Python", prof),
    Course("CS102", "OOP Basics", prof),
    Course("CS103", "Data Structures", prof),
]


def find_course(code):
    for course in courses:
        if course.code == code:
            return course
    return None


def update_table():
    table.delete(*table.get_children())
    for course, grade in student.grades.items():
        if grade is None:
            grade = "-"
        row = (course.code, course.title, course.professor.name, grade)
        table.insert("", tk.END, iid=course.code, values=row)
    average_label.config(text=f"Average Grade: {student.get_average():.1f}")


def enroll():
    course = find_course(course_box.get())
    if course is None:
        messagebox.showwarning("Oops", "Please choose a course first.")
    elif course in student.grades:
        # enrolling again would reset the grade to None
        messagebox.showinfo("Info", "Already enrolled in this course.")
    else:
        student.enroll(course)
        update_table()


def save_grade():
    selected = table.selection()
    if not selected:
        messagebox.showwarning("Oops", "Select a course in the table first.")
        return

    try:
        grade = float(grade_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Grade must be a number.")
        return

    if not 0 <= grade <= 100:
        messagebox.showerror("Error", "Grade must be between 0 and 100.")
        return

    student.set_grade(find_course(selected[0]), grade)
    grade_entry.delete(0, tk.END)
    update_table()


# --- Window ---
root = tk.Tk()
root.title("Student Management")

# student info
info = tk.LabelFrame(root, text="Student", padx=10, pady=5)
info.pack(fill="x", padx=10, pady=5)
tk.Label(info, text=f"Name: {student.name}").pack(anchor="w")
tk.Label(info, text=f"ID: {student.student_id}").pack(anchor="w")
tk.Label(info, text=f"Email: {student.email}").pack(anchor="w")
tk.Label(info, text=f"Address: {student.address}").pack(anchor="w")

# enroll
enroll_frame = tk.Frame(root)
enroll_frame.pack(fill="x", padx=10, pady=5)
tk.Label(enroll_frame, text="Course:").pack(side="left")
course_box = ttk.Combobox(enroll_frame, values=[c.code for c in courses], state="readonly")
course_box.pack(side="left", padx=5)
tk.Button(enroll_frame, text="Enroll", command=enroll).pack(side="left")

# course table
columns = ("code", "title", "professor", "grade")
table = ttk.Treeview(root, columns=columns, show="headings", height=6)
for col in columns:
    table.heading(col, text=col.title())
    table.column(col, width=120)
table.pack(fill="both", expand=True, padx=10, pady=5)

# grade input
grade_frame = tk.Frame(root)
grade_frame.pack(fill="x", padx=10, pady=5)
tk.Label(grade_frame, text="Grade:").pack(side="left")
grade_entry = tk.Entry(grade_frame, width=8)
grade_entry.pack(side="left", padx=5)
tk.Button(grade_frame, text="Save Grade", command=save_grade).pack(side="left")

average_label = tk.Label(root, font=("Arial", 12, "bold"))
average_label.pack(pady=10)

update_table()
root.mainloop()

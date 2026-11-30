import tkinter as tk
from PIL import Image, ImageTk
from tkinter import simpledialog, messagebox

root = tk.Tk()
root.geometry('500x500')
root.resizable(0, 0)
root.title('Student Marks Management System')


bg_image = Image.open("emo.jpg")
bg_image = bg_image.resize((500, 500))
bg_photo = ImageTk.PhotoImage(bg_image)


background = tk.Label(root, image=bg_photo)
background.place(x=0, y=0, relwidth=1, relheight=1)

students = []


def load_students():
    with open("resources/studentMarks.txt", "r") as file:
        number = int(file.readline())

        for line in file:
            data = line.strip().split(",")

            student = {
                "number": data[0],
                "name": data[1],
                "course1": int(data[2]),
                "course2": int(data[3]),
                "course3": int(data[4]),
                "exam": int(data[5])
            }

            students.append(student)



def delete_pages():
    for widget in root.winfo_children():
        if widget != background:
            widget.destroy()



def calculate_result(student):
    coursework = (
        student["course1"] +
        student["course2"] +
        student["course3"]
    )

    total = coursework + student["exam"]
    percentage = (total / 160) * 100

    if percentage >= 70:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    return coursework, total, percentage, grade



def display_student(student):
    coursework, total, percentage, grade = calculate_result(student)

    result = (
        "Student Name: " + student["name"] + "\n\n"
        "Student Number: " + student["number"] + "\n\n"
        "Coursework: " + str(coursework) + "/60\n\n"
        "Exam Mark: " + str(student["exam"]) + "/100\n\n"
        "Total Mark: " + str(total) + "/160\n\n"
        "Percentage: " + str(round(percentage, 2)) + "%\n\n"
        "Grade: " + grade
    )

    return result



def show_output(title, result):
    delete_pages()

    tk.Label(root, text=title,
             font=('Arial', 18, 'bold'),
             bg='#000000', fg='white').place(
                 x=80, y=20)

    output = tk.Text(root,
                     font=('Arial', 11),
                     width=43,
                     height=17)

    output.place(x=25, y=80)
    output.insert(tk.END, result)
    output.config(state='disabled')

    tk.Button(root, text="Back",
              font=('Arial', 11),
              command=welcome_page).place(
                  x=210, y=445)



def view_all():
    result = ""
    total_percentage = 0

    for student in students:
        coursework, total, percentage, grade = calculate_result(student)

        result += display_student(student)
        result += "\n------------------------------\n\n"

        total_percentage += percentage

    if students:
        average = total_percentage / len(students)

        result += "Number of Students: " + str(len(students))
        result += "\nClass Average: " + str(round(average, 2)) + "%"

    show_output("All Student Records", result)



def view_individual():
    student_number = simpledialog.askstring(
        "Student Search",
        "Enter Student Number:"
    )

    if student_number is None:
        return

    for student in students:
        if student["number"] == student_number:
            show_output(
                "Individual Student",
                display_student(student)
            )
            return

    messagebox.showerror("Error", "Student not found!")



def highest_student():
    if not students:
        return

    highest = students[0]

    for student in students:
        if calculate_result(student)[1] > calculate_result(highest)[1]:
            highest = student

    show_output(
        "Highest Student Mark",
        display_student(highest)
    )



def lowest_student():
    if not students:
        return

    lowest = students[0]

    for student in students:
        if calculate_result(student)[1] < calculate_result(lowest)[1]:
            lowest = student

    show_output(
        "Lowest Student Mark",
        display_student(lowest)
    )



def exit_program():
    root.destroy()



def welcome_page():
    delete_pages()

    tk.Label(root,
             text="Student Marks System",
             font=('Arial', 20, 'bold'),
             bg='#000000', fg='white').place(
                 x=75, y=30)

    tk.Label(root,
             text="Choose an option below",
             font=('Arial', 12),
             bg='#000000', fg='white').place(
                 x=145, y=85)

    tk.Button(root, text="1. View All Students",
              font=('Arial', 12),
              fg='white', bg='#22263d',
              bd=0, width=25,
              command=view_all).place(
                  x=115, y=145)

    tk.Button(root, text="2. View Individual Student",
              font=('Arial', 12),
              fg='white', bg='#22263d',
              bd=0, width=25,
              command=view_individual).place(
                  x=115, y=205)

    tk.Button(root, text="3. Highest Student Mark",
              font=('Arial', 12),
              fg='white', bg='#22263d',
              bd=0, width=25,
              command=highest_student).place(
                  x=115, y=265)

    tk.Button(root, text="4. Lowest Student Mark",
              font=('Arial', 12),
              fg='white', bg='#22263d',
              bd=0, width=25,
              command=lowest_student).place(
                  x=115, y=325)

    tk.Button(root, text="Exit",
              font=('Arial', 12),
              fg='white', bg='#8b2222',
              bd=0, width=25,
              command=exit_program).place(
                  x=115, y=385)



load_students()


welcome_page()

root.mainloop()
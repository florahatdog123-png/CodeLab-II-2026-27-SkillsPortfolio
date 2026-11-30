import tkinter as tk
from PIL import Image, ImageTk

root = tk.Tk()
root.geometry('500x500')
root.resizable(0, 0)
root.title('Tkinter Multiple Frames')


bg_image = Image.open("blue.jpg")
bg_image = bg_image.resize((500, 500))
bg_photo = ImageTk.PhotoImage(bg_image)


background = tk.Label(root, image=bg_photo)
background.place(x=0, y=0, relwidth=1, relheight=1)

questions = {
    "Easy": [
        ("5 + 3", "8"),
        ("10 - 4", "6"),
        ("2 x 3", "6"),
        ("12 - 3", "9"),
        ("7 + 6", "13"),
        ("15 - 5", "10"),
        ("4 x 4", "16"),
        ("20 - 5", "15"),
        ("9 + 8", "17"),
        ("18 - 9", "9")
    ],

    "Medium": [
        ("15 x 4", "60"),
        ("45 - 5", "40"),
        ("25 + 37", "62"),
        ("90 - 46", "44"),
        ("12 x 8", "96"),
        ("144 - 12", "132"),
        ("18 + 29", "47"),
        ("75 - 28", "47"),
        ("9 x 7", "63"),
        ("100 x 4", "400")
    ],

    "Hard": [
        ("-9999 x 1000000", "-9999000000"),
        ("225 - 15", "210"),
        ("45 x 11", "495"),
        ("350 - 175", "175"),
        ("18 x 15", "270"),
        ("625 - 25", "600"),
        ("125 + 378", "503"),
        ("900 - 456", "444"),
        ("188883 x 199999", "37776411117"),
        ("9999+ 9999", "19998")
    ]
}

current_questions = []
question_number = 0
score = 0


def delete_pages():
    for widget in root.winfo_children():
        if widget != background:
            widget.destroy()


def start_quiz(level):
    global current_questions, question_number, score

    current_questions = questions[level]
    question_number = 0
    score = 0

    show_question(level)


def show_question(level):
    global question_number

    delete_pages()

    if question_number == 10:
        show_result()
        return

    tk.Label(root, text=level + " Quiz",
             font=('Bold', 22),
             bg='#000000', fg='white').place(
                 x=180, y=20)

    tk.Label(root,
             text="Question " + str(question_number + 1) + "/10",
             font=('Arial', 12),
             bg='#000000', fg='white').place(
                 x=210, y=75)

    tk.Label(root,
             text=current_questions[question_number][0],
             font=('Arial', 25),
             bg='#000000', fg='white').place(
                 x=170, y=130)

    answer_entry = tk.Entry(root, font=('Arial', 16),
                            justify='center')
    answer_entry.place(x=175, y=200)
    answer_entry.focus()

    tk.Button(root, text="Submit",
              font=('Arial', 12),
              command=lambda: check_answer(level, answer_entry)
              ).place(x=215, y=250)

    answer_entry.bind(
        '<Return>',
        lambda event: check_answer(level, answer_entry)
    )


def check_answer(level, answer_entry):
    global question_number, score

    answer = answer_entry.get().strip()

    if answer == "":
        return

    if answer == current_questions[question_number][1]:
        score += 1

    question_number += 1
    show_question(level)


def show_result():
    delete_pages()

    tk.Label(root, text="Quiz Finished!",
             font=('Bold', 24),
             bg='#000000', fg='white').place(
                 x=145, y=130)

    tk.Label(root,
             text="Your Score: " + str(score) + "/10",
             font=('Arial', 22),
             bg='#000000', fg='white').place(
                 x=150, y=200)

    tk.Button(root, text="Try Again",
              command=lambda: start_quiz("Easy")
              ).place(x=210, y=270)




tk.Button(root, text='Easy',
          font=('Bold', 12), fg='white',
          bg='#22263d', bd=0,
          command=lambda: start_quiz("Easy")
          ).place(x=10, y=50)

tk.Button(root, text='Medium',
          font=('Bold', 12), fg='white',
          bg='#22263d', bd=0,
          command=lambda: start_quiz("Medium")
          ).place(x=10, y=100)

tk.Button(root, text='Hard',
          font=('Bold', 12), fg='white',
          bg='#22263d', bd=0,
          command=lambda: start_quiz("Hard")
          ).place(x=10, y=150)




tk.Label(root, text="Welcome to Math Quiz!",
         font=('Bold', 20),
         bg='#000000', fg='white').place(
             x=100, y=200)

tk.Label(root, text="Choose Easy, Medium or Hard",
         font=('Arial', 12),
         bg='#000000', fg='white').place(
             x=110, y=250)


root.mainloop()
import tkinter as tk
import random
from PIL import Image, ImageTk

root = tk.Tk()
root.title('Jokes Ni Mang Ke Ar')
root.geometry('500x400')
root.resizable(False, False)


bg_image = Image.open("blackspace.jpg")
bg_image = bg_image.resize((500, 400))
bg_photo = ImageTk.PhotoImage(bg_image)


background = tk.Label(root, image=bg_photo)
background.place(x=0, y=0, relwidth=1, relheight=1)


with open('resources/randomJokes.txt', 'r') as file:
    jokes = file.readlines()

current_joke = ""


def tell_joke():
    global current_joke

    current_joke = random.choice(jokes).strip()

    setup, punchline = current_joke.split('?', 1)

    setup_label.config(text=setup + "?")
    punchline_label.config(text="")


def show_punchline():
    if current_joke:
        setup, punchline = current_joke.split('?', 1)
        punchline_label.config(text=punchline)



title = tk.Label(root, text="Jokes Ni Mang Ke Ar",
                 font=('Arial', 25, 'bold'),
                 bg="#000000", fg='white')
title.place(x=70, y=25)


setup_label = tk.Label(root,
                       text="Click the button for a joke!",
                       font=('Arial', 15),
                       bg="#000000", fg='white',
                       wraplength=400)
setup_label.place(x=50, y=110, width=400)


punchline_label = tk.Label(root, text="",
                           font=('Arial', 14),
                           bg="#000000", fg='yellow',
                           wraplength=400)
punchline_label.place(x=50, y=165, width=400)


tk.Button(root, text="Alexa tell me a Joke",
          font=('Arial', 12),
          command=tell_joke).place(x=150, y=220)

tk.Button(root, text="Show Punchline",
          font=('Arial', 12),
          command=show_punchline).place(x=180, y=265)

tk.Button(root, text="Next Joke",
          font=('Arial', 12),
          command=tell_joke).place(x=195, y=310)

tk.Button(root, text="Quit",
          font=('Arial', 12),
          command=root.destroy).place(x=220, y=355)

root.mainloop()
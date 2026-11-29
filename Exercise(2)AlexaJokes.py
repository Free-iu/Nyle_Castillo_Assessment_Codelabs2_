from tkinter import *
from tkinter import messagebox
import random
import os
import sys

root = Tk()
root.title("Alexa tell me a Joke")
root.geometry("500x300")
root.config(bg="#234567")

# Find the jokes file in the same folder as this python file
folder = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(folder, "randomJokes.txt")

# Read all the jokes from the file (one joke on each line)
try:
    with open(file_path, "r", encoding="utf-8") as file:
        lines = file.readlines()
except FileNotFoundError:
    messagebox.showerror("Error", "Could not find randomJokes.txt in:\n" + folder)
    root.destroy()
    sys.exit()

# Keep only the lines that have a question mark (setup ? punchline)
jokes = [line for line in lines if "?" in line]

punchline = ""


def tell_joke():
    global punchline
    line = random.choice(jokes).strip()
    # The setup and punchline are separated by the question mark
    parts = line.split("?", 1)
    setup_label.config(text=parts[0] + "?")
    punchline = parts[1]
    punchline_label.config(text="")


def show_punchline():
    if punchline == "":
        messagebox.showinfo("Oops", "Ask Alexa for a joke first!")
    else:
        punchline_label.config(text=punchline)


Label(root, text="Joke Assistant", font=('Roboto', 20),
      bg="#234567", fg="white").pack(pady=10)

setup_label = Label(root, text="", font=('Roboto', 13), wraplength=450,
                    bg="#234567", fg="white")
setup_label.pack(pady=10)

punchline_label = Label(root, text="", font=('Roboto', 13), wraplength=450,
                        bg="#234567", fg="yellow")
punchline_label.pack(pady=10)

Button(root, text="Alexa tell me a Joke", font=('Roboto', 12),
       command=tell_joke).pack(pady=5)
Button(root, text="Show Punchline", font=('Roboto', 12),
       command=show_punchline).pack(pady=5)
Button(root, text="Next Joke", font=('Roboto', 12),
       command=tell_joke).pack(pady=5)
Button(root, text="Quit", font=('Roboto', 12),
       command=root.destroy).pack(pady=5)

root.mainloop()
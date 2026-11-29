from tkinter import *
from tkinter import messagebox
from PIL import ImageTk, Image
import random
import os
import sys

root = Tk()
root.title("Alexa tell me a Joke")
root.geometry("500x580")
root.config(bg="#0A3D5C")

# Find the jokes file in the same folder as this python file
folder = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(folder, "randomJokes.TXT")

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

# Background image at the top and window icon (the app still works without them)
try:
    bg_image = ImageTk.PhotoImage(Image.open(os.path.join(folder, "Alexa_bg.png")).resize((200, 200)))
    Label(root, image=bg_image, bg="#0A3D5C").pack()
    icon_image = ImageTk.PhotoImage(Image.open(os.path.join(folder, "Alexa_App_Logo.png")))
    root.iconphoto(False, icon_image)
except OSError:
    pass

# Button click sound (winsound is built into Windows, other systems use the Tk beep)
try:
    import winsound
except ImportError:
    winsound = None


def play_click(event):
    # Plays a short sound when any Button is clicked
    if isinstance(event.widget, Button):
        if winsound:
            winsound.Beep(700, 50)
        else:
            root.bell()


root.bind_all("<ButtonPress-1>", play_click)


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
      bg="#0A3D5C", fg="white").pack(pady=10)

setup_label = Label(root, text="", font=('Roboto', 13), wraplength=450,
                    bg="#0A3D5C", fg="white")
setup_label.pack(pady=10)

punchline_label = Label(root, text="", font=('Roboto', 13), wraplength=450,
                        bg="#0A3D5C", fg="#00CBFF")
punchline_label.pack(pady=10)

Button(root, bg="#00CBFF", fg="#0A3D5C", text="Alexa tell me a Joke", font=('Roboto', 12),
       command=tell_joke).pack(pady=5)
Button(root, bg="#00CBFF", fg="#0A3D5C", text="Show Punchline", font=('Roboto', 12),
       command=show_punchline).pack(pady=5)
Button(root, bg="#00CBFF", fg="#0A3D5C", text="Next Joke", font=('Roboto', 12),
       command=tell_joke).pack(pady=5)
Button(root, bg="#00CBFF", fg="#0A3D5C", text="Quit", font=('Roboto', 12),
       command=root.destroy).pack(pady=5)

root.mainloop()

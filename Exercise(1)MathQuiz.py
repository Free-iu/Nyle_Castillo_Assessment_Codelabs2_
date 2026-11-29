from tkinter import *
from tkinter import messagebox
from PIL import ImageTk, Image
import random
import os

root = Tk()
root.title("MATH QUIZ")
root.geometry("500x500")
root.config(bg="#3B138C")

# Find the images in the same folder as this python file
folder = os.path.dirname(os.path.abspath(__file__))

# Background image and window icon (the quiz still works without them)
try:
    bg_image = ImageTk.PhotoImage(Image.open(os.path.join(folder, "mathquiz_bg.png")).resize((500, 500)))
    Label(root, image=bg_image).place(x=0, y=0)
    icon_image = ImageTk.PhotoImage(Image.open(os.path.join(folder, "Mathquiz.png")))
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
            winsound.Beep(1000, 50)
        else:
            root.bell()


root.bind_all("<ButtonPress-1>", play_click)

# Variables that keep track of the quiz
level = 1
score = 0
question_number = 0
attempt = 1
num1 = 0
num2 = 0
op = "+"
answer = 0

main_frame = Frame(root, bg="#7042C7")
main_frame.place(relx=0.5, rely=0.5, anchor=CENTER, width=340, height=300)


def clear_frame():
    for widget in main_frame.winfo_children():
        widget.destroy()


def displayMenu():
    clear_frame()
    Label(main_frame, text="MATH QUIZ", font=('Roboto', 25),
          bg="#7042C7", fg="white").pack(pady=10)
    Label(main_frame, text="DIFFICULTY LEVEL", font=('Roboto', 12),
          bg="#7042C7", fg="white").pack(pady=5)
    Button(main_frame, bg="#FFC83D", fg="#2A0A6E", text="1. Easy", width=15, font=('Roboto', 12),
           command=lambda: startQuiz(1)).pack(pady=5)
    Button(main_frame, bg="#FFC83D", fg="#2A0A6E", text="2. Moderate", width=15, font=('Roboto', 12),
           command=lambda: startQuiz(2)).pack(pady=5)
    Button(main_frame, bg="#FFC83D", fg="#2A0A6E", text="3. Advanced", width=15, font=('Roboto', 12),
           command=lambda: startQuiz(3)).pack(pady=5)


def randomInt(level):
    # The size of the numbers depends on the level
    if level == 1:
        return random.randint(1, 9)
    elif level == 2:
        return random.randint(10, 99)
    else:
        return random.randint(1000, 9999)


def decideOperation():
    return random.choice(["+", "-"])


def startQuiz(chosen_level):
    global level, score, question_number
    level = chosen_level
    score = 0
    question_number = 0
    nextQuestion()


def nextQuestion():
    global question_number, attempt, num1, num2, op, answer
    question_number += 1
    if question_number > 10:
        displayResults()
        return
    attempt = 1
    num1 = randomInt(level)
    num2 = randomInt(level)
    op = decideOperation()
    if op == "+":
        answer = num1 + num2
    else:
        answer = num1 - num2
    displayProblem()


def displayProblem():
    global entry
    clear_frame()
    Label(main_frame, text="Question " + str(question_number) + " of 10     Score: " + str(score),
          font=('Roboto', 10), bg="#7042C7", fg="white").pack(pady=10)
    Label(main_frame, text=str(num1) + " " + op + " " + str(num2) + " =",
          font=('Roboto', 25), bg="#7042C7", fg="white").pack(pady=10)
    entry = Entry(main_frame, font=('Roboto', 15), width=10)
    entry.pack(pady=5)
    entry.focus_set()
    entry.bind("<Return>", lambda event: checkAnswer())
    Button(main_frame, bg="#FFC83D", fg="#2A0A6E", text="Submit", font=('Roboto', 12),
           command=checkAnswer).pack(pady=10)


def isCorrect(user_answer, correct_answer, attempt):
    # Checks the answer and shows a message
    if user_answer == correct_answer:
        messagebox.showinfo("Correct", "Well done, that is correct!")
        return True
    elif attempt == 1:
        messagebox.showinfo("Wrong", "That is wrong. Try one more time!")
        return False
    else:
        messagebox.showinfo("Wrong", "Wrong again. The answer was " + str(correct_answer))
        return False


def checkAnswer():
    global score, attempt
    try:
        user_answer = int(entry.get())
    except ValueError:
        messagebox.showwarning("Error", "Please enter a whole number")
        return

    if isCorrect(user_answer, answer, attempt):
        if attempt == 1:
            score += 10
        else:
            score += 5
        nextQuestion()
    elif attempt == 1:
        attempt = 2
        entry.delete(0, END)
    else:
        nextQuestion()


def displayResults():
    clear_frame()
    if score > 90:
        rank = "A+"
    elif score > 80:
        rank = "A"
    elif score > 70:
        rank = "B"
    elif score > 60:
        rank = "C"
    elif score > 50:
        rank = "D"
    else:
        rank = "F"

    Label(main_frame, text="QUIZ FINISHED", font=('Roboto', 25),
          bg="#7042C7", fg="white").pack(pady=10)
    Label(main_frame, text="Your score: " + str(score) + " / 100", font=('Roboto', 15),
          bg="#7042C7", fg="white").pack(pady=5)
    Label(main_frame, text="Rank: " + rank, font=('Roboto', 20),
          bg="#7042C7", fg="yellow").pack(pady=5)
    Label(main_frame, text="Do you want to play again?", font=('Roboto', 12),
          bg="#7042C7", fg="white").pack(pady=5)
    Button(main_frame, bg="#FFC83D", fg="#2A0A6E", text="Play Again", width=12, command=displayMenu).pack(pady=3)
    Button(main_frame, bg="#FFC83D", fg="#2A0A6E", text="Quit", width=12, command=root.destroy).pack(pady=3)


displayMenu()
root.mainloop()

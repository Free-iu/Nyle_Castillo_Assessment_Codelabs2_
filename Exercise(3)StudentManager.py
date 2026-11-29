from tkinter import *
from tkinter import messagebox, simpledialog
from PIL import ImageTk, Image
import os
import sys

root = Tk()
root.title("Student Manager")
root.geometry("750x640")
root.config(bg="#0C515E")

# Find the marks file in the same folder as this python file
folder = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(folder, "studentMarks.TXT")

# Background image at the top and window icon (the app still works without them)
try:
    bg_picture = Image.open(os.path.join(folder, "student_manager_bg.png"))
    # Keep only the middle part of the picture where the logo is
    bg_picture = bg_picture.crop((0, 212, 630, 412)).resize((750, 238))
    bg_image = ImageTk.PhotoImage(bg_picture)
    Label(root, image=bg_image).pack(side=TOP)
    icon_image = ImageTk.PhotoImage(Image.open(os.path.join(folder, "student_icon.png")))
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
            winsound.Beep(500, 50)
        else:
            root.bell()


root.bind_all("<ButtonPress-1>", play_click)

students = []


def load_students():
    # First line is the number of students so we skip it
    with open(file_path, "r") as file:
        lines = file.read().splitlines()
    for line in lines[1:]:
        if line.strip() == "":
            continue
        p = line.split(",")
        students.append({"code": int(p[0]), "name": p[1],
                         "c1": int(p[2]), "c2": int(p[3]), "c3": int(p[4]),
                         "exam": int(p[5])})


def save_students():
    with open(file_path, "w") as file:
        file.write(str(len(students)) + "\n")
        for s in students:
            file.write(str(s["code"]) + "," + s["name"] + "," + str(s["c1"]) + ","
                       + str(s["c2"]) + "," + str(s["c3"]) + "," + str(s["exam"]) + "\n")


def coursework(s):
    return s["c1"] + s["c2"] + s["c3"]


def percentage(s):
    # Total marks available is 160 (60 coursework + 100 exam)
    return (coursework(s) + s["exam"]) / 160 * 100


def grade(s):
    p = percentage(s)
    if p >= 70:
        return "A"
    elif p >= 60:
        return "B"
    elif p >= 50:
        return "C"
    elif p >= 40:
        return "D"
    else:
        return "F"


def show(student_list, summary=False):
    output.delete("1.0", END)
    output.insert(END, f"{'Name':<20}{'Number':<8}{'Coursework':<12}{'Exam':<6}{'Percent':<9}{'Grade'}\n")
    output.insert(END, "-" * 62 + "\n")
    total = 0
    for s in student_list:
        output.insert(END, f"{s['name']:<20}{s['code']:<8}{coursework(s):<12}{s['exam']:<6}"
                           f"{percentage(s):<9.1f}{grade(s)}\n")
        total += percentage(s)
    if summary and len(student_list) > 0:
        output.insert(END, "\nNumber of students: " + str(len(student_list)))
        output.insert(END, "\nAverage percentage: " + str(round(total / len(student_list), 1)) + "%")


def find_student(text):
    # Search by student number or by name
    text = text.strip().lower()
    for s in students:
        if str(s["code"]) == text or text in s["name"].lower():
            return s
    return None


def ask_student(message):
    text = simpledialog.askstring("Select student", message)
    if text is None:
        return None
    s = find_student(text)
    if s is None:
        messagebox.showinfo("Not found", "No student found")
    return s


# ---- Menu options ----
def view_all():
    show(students, True)


def view_one():
    s = ask_student("Enter student name or number:")
    if s is not None:
        show([s])


def view_highest():
    best = students[0]
    for s in students:
        if coursework(s) + s["exam"] > coursework(best) + best["exam"]:
            best = s
    show([best])


def view_lowest():
    worst = students[0]
    for s in students:
        if coursework(s) + s["exam"] < coursework(worst) + worst["exam"]:
            worst = s
    show([worst])


def sort_records():
    field = simpledialog.askinteger("Sort", "Sort by:\n1. Name\n2. Student number\n3. Percentage",
                                    minvalue=1, maxvalue=3)
    if field is None:
        return
    order = simpledialog.askinteger("Sort", "Order:\n1. Ascending\n2. Descending",
                                    minvalue=1, maxvalue=2)
    if order is None:
        return
    if field == 1:
        sorted_list = sorted(students, key=lambda s: s["name"].lower(), reverse=(order == 2))
    elif field == 2:
        sorted_list = sorted(students, key=lambda s: s["code"], reverse=(order == 2))
    else:
        sorted_list = sorted(students, key=percentage, reverse=(order == 2))
    show(sorted_list, True)


def add_student():
    code = simpledialog.askinteger("Add", "Student number (1000 - 9999):", minvalue=1000, maxvalue=9999)
    if code is None:
        return
    for s in students:
        if s["code"] == code:
            messagebox.showerror("Error", "That student number already exists")
            return
    name = simpledialog.askstring("Add", "Student name:")
    if name is None or name.strip() == "":
        return
    c1 = simpledialog.askinteger("Add", "Coursework mark 1 (out of 20):", minvalue=0, maxvalue=20)
    c2 = simpledialog.askinteger("Add", "Coursework mark 2 (out of 20):", minvalue=0, maxvalue=20)
    c3 = simpledialog.askinteger("Add", "Coursework mark 3 (out of 20):", minvalue=0, maxvalue=20)
    exam = simpledialog.askinteger("Add", "Exam mark (out of 100):", minvalue=0, maxvalue=100)
    if None in (c1, c2, c3, exam):
        return
    new_student = {"code": code, "name": name.strip(), "c1": c1, "c2": c2, "c3": c3, "exam": exam}
    students.append(new_student)
    save_students()
    show([new_student])
    messagebox.showinfo("Added", "Student added")


def delete_student():
    s = ask_student("Enter name or number of the student to delete:")
    if s is None:
        return
    if messagebox.askyesno("Delete", "Delete " + s["name"] + " ?"):
        students.remove(s)
        save_students()
        show(students, True)


def update_student():
    s = ask_student("Enter name or number of the student to update:")
    if s is None:
        return
    # Each box starts with the current value. Press Cancel to keep it.
    name = simpledialog.askstring("Update", "Name:", initialvalue=s["name"])
    if name is not None and name.strip() != "":
        s["name"] = name.strip()
    for key, label, top in [("c1", "Coursework mark 1", 20), ("c2", "Coursework mark 2", 20),
                            ("c3", "Coursework mark 3", 20), ("exam", "Exam mark", 100)]:
        value = simpledialog.askinteger("Update", label + " (0 - " + str(top) + "):",
                                        initialvalue=s[key], minvalue=0, maxvalue=top)
        if value is not None:
            s[key] = value
    save_students()
    show([s])
    messagebox.showinfo("Updated", "Student updated")


# ---- Layout ----
options_frame = Frame(root, bg="#093C46")
options_frame.pack(side=LEFT, fill=Y)

Label(options_frame, text="MENU", font=('Roboto', 14), bg="#093C46", fg="white").pack(pady=10)

menu_items = [("1. View all students", view_all),
              ("2. View one student", view_one),
              ("3. Highest total score", view_highest),
              ("4. Lowest total score", view_lowest),
              ("5. Sort records", sort_records),
              ("6. Add a student", add_student),
              ("7. Delete a student", delete_student),
              ("8. Update a student", update_student)]

for text, command in menu_items:
    Button(options_frame, text=text, width=22, font=('Roboto', 10), fg="white",
           bg="#093C46", bd=0, command=command).pack(pady=3)

Button(options_frame, text="Quit", width=22, font=('Roboto', 10), fg="#85CB5F",
       bg="#093C46", bd=0, command=root.destroy).pack(pady=15)

output = Text(root, font=('Courier', 10), width=70, bg="#F3F7F6", fg="#0C515E")
output.pack(side=LEFT, fill=BOTH, expand=YES, padx=5, pady=5)

try:
    load_students()
except FileNotFoundError:
    messagebox.showerror("Error", "Could not find studentMarks.txt in:\n" + folder)
    root.destroy()
    sys.exit()

# Show all the students as soon as the program opens
view_all()
root.mainloop()

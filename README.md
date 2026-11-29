# Programming Skills Portfolio

This repository contains three Python exercises for my programming skills portfolio. Each exercise is a small desktop app built with **Tkinter**, the GUI library that comes with Python.

| # | Exercise | What it does |
|---|----------|--------------|
| 1 | [Maths Quiz](01-MathsQuiz) | A 10-question addition and subtraction quiz with three difficulty levels |
| 2 | [Alexa Tell Me a Joke](02-AlexaJokes) | A joke assistant that shows a random setup, then the punchline |
| 3 | [Student Manager](03-StudentManager) | A tool to view, sort, add, delete and update student marks |

## Requirements

- Python 3.8 or newer
- Tkinter (included with the standard Python installer on Windows and macOS)
  - On some Linux systems you may need to install it: `sudo apt install python3-tk`

No other packages are needed.

## How to run

1. Clone the repository:
   ```
   git clone <your-repository-url>
   cd <repository-folder>
   ```
2. Run the exercise you want:
   ```
   python 01-MathsQuiz/main.py
   python 02-AlexaJokes/main.py
   python 03-StudentManager/main.py
   ```
   (Use `python3` instead of `python` on macOS or Linux.)

Exercises 2 and 3 read their data files from the same folder as `main.py`, so you can run them from any folder. Keep the `.txt` files next to `main.py`.

## Project structure

```
.
├── 01-MathsQuiz/
│   └── main.py
├── 02-AlexaJokes/
│   ├── main.py
│   └── randomJokes.txt
├── 03-StudentManager/
│   ├── main.py
│   └── studentMarks.txt
├── Programming_Skills_Portfolio_Documentation.docx
└── README.md
```

## Exercise details

### 1. Maths Quiz

- Menu with three levels: Easy (single digit), Moderate (double digit) and Advanced (four digit)
- 10 random addition or subtraction questions per game
- 10 points for a correct first answer, 5 points for a correct second answer
- Final score out of 100 with a rank (for example, A+ for over 90)
- Option to play again or quit
- Functions: `displayMenu`, `randomInt`, `decideOperation`, `displayProblem`, `isCorrect`, `displayResults`

### 2. Alexa Tell Me a Joke

- Reads jokes from `randomJokes.txt` (one joke per line, setup and punchline split by a question mark)
- Buttons: **Alexa tell me a Joke**, **Show Punchline**, **Next Joke** and **Quit**
- Shows an error message if the jokes file is missing

### 3. Student Manager

Loads student marks from `studentMarks.txt` and shows all students when the app opens. The percentage is based on 160 marks (60 coursework and 100 exam), with grades A (70%+), B (60-69%), C (50-59%), D (40-49%) and F (under 40%).

| Menu option | Description |
|-------------|-------------|
| 1. View all students | Name, number, coursework, exam, percentage and grade, plus class count and average |
| 2. View one student | Search by name or student number |
| 3. Highest total score | Shows the top student |
| 4. Lowest total score | Shows the lowest student |
| 5. Sort records | Sort by name, number or percentage, ascending or descending |
| 6. Add a student | Adds a new record with input checks |
| 7. Delete a student | Removes a record after confirmation |
| 8. Update a student | Edits a record's name or marks |

Changes made by options 6, 7 and 8 are saved back to `studentMarks.txt`.

**Data file format**

```
10
8439,Jake Hobbs,10,11,10,43
```

The first line is the number of students. Each other line is: student number, name, three coursework marks (out of 20) and the exam mark (out of 100).

## Documentation

`Programming_Skills_Portfolio_Documentation.docx` explains how each exercise works in simple terms and includes references.

## Built with

- Python 3
- Tkinter (`tkinter`, `messagebox`, `simpledialog`)
- Standard library modules: `random`, `os`, `sys`

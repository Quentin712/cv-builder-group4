<h1 align="center">CV Builder</h1>


A terminal-based Python application that helps job seekers build a professional
CV without needing design skills or expensive software. The user enters their
personal information, education, skills, and work experience through simple
menu prompts. Everything is stored in a local SQLite database, and the finished
CV is generated as a plain text (`.txt`) file ready to use for job applications.

---

## Why This Project??

A lot of job seekers across Africa are qualified for roles they apply to, but
get rejected before an interview simply because their CV is poorly formatted or
doesn't clearly show what they can do. CV Builder gives people a simple,
guided way to turn their information into a CV that actually represents them
well, with no design experience required.

---

## Features

| Feature | Description |
|---|---|
| Create | Enter personal info, education, skills, and work experience |
| Update | Edit any previously saved section without starting over |
| Generate | Export a clean, formatted CV as a `.txt` file |
| Store | All data saved locally in SQLite — no internet required |

---

## Project Structure
```
cv-builder-group4/
├── main.py              # Entry point, runs the menu loop
├── database.py          # SQLite connection handler
├── personal_info.py     # Personal info: create, validate, update, delete
├── education.py         # Education records: create, read, update, delete
├── skills.py             # Skills: create, read, update, delete
├── work_experience.py   # Work experience: create, read, update, delete
├── cv_generator.py      # Reads all stored data and writes the final CV file
├── test_integration.py  # Automated tests covering the full pipeline
└── README.md
```
---

## Requirements

- Python 3.8 or later, already installed on your computer
- Nothing else to install. no pip install, no extra setup

This project only uses two built-in Python tools that come with every Python installation:
- sqlite3. handles the database
- re. checks that email addresses are entered in a valid format

If you already have Python installed, you're ready to run the project as-is.

---

## How to Run
```
git clone https://github.com/Quentin712/cv-builder-group4.git
cd cv-builder-group4
python3 main.py
```
Once running, this is the main menu you'll see:

=======Main Menu=======
1. Create a New CV
2. Update Existing CV
3. Generate and Save CV
4. Exit

Enter the number for whichever option you want, and the program will guide you through it.

---

## Running the Tests

python3 test_integration.py

Runs 12 automated checks covering personal info validation, education, skills,
work experience, updates, deletions, and CV generation. All 12 should print
PASSED.

---

## What Makes It Useful ??

- Works completely offline, no internet connection needed
- Free to use, no subscriptions or paid software required
- Update your CV anytime without rebuilding it from scratch

---

## Team & Contributions

| Member | Component |
|---|---|
| Fatima | database.py, main.py, integration testing, README |
| Quentin | personal_info.py — input validation |
| Lizza | education.py |
| Yannis | skills.py |
| Philbert | work_experience.py |
| Boromeon | cv_generator.py |

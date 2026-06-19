# To-Do List App

A simple desktop to-do list application built with Python's Tkinter library. Add tasks with a priority level (Low, Medium, High), see them color-coded in a list, and remove them when done.

## Features

- Add tasks with a priority level
- Color-coded tasks based on priority (green/yellow/red)
- Remove selected tasks
- Warns you if you try to add an empty task or remove nothing
- Lightweight — no external dependencies, just Python's standard library

## Screenshot

![App screenshot](sc.png)`)*

## Requirements

- Python 3.x
- Tkinter (included with most Python installations)

> **Note:** On some Linux distributions, Tkinter isn't installed by default. Install it with:
> ```bash
> sudo apt-get install python3-tk
> ```

## Getting Started

1. Clone the repo:
   ```bash
   git clone https://github.com/boundless-07/To-do-list-App.git
   cd todo-list-app
   ```

2. Run the app:
   ```bash
   python todoapp.py
   ```

## Usage

1. Type a task into the text box.
2. Choose a priority (Low, Medium, High) from the dropdown.
3. Click **Add Task** — it appears in the list, color-coded by priority.
4. To remove a task, select it in the list and click **Remove Task**.

## Project Structure

```
todo-list-app/
├── README.md
├── LICENSE
├── .gitignore
├── requirements.txt
└── todoapp.py
```

## Possible Improvements

- Persist tasks to a file (JSON or SQLite) so they survive restarts
- Edit existing tasks instead of only add/remove
- Sort tasks by priority automatically
- Add due dates / reminders

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

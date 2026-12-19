Task Tracker CLI

A lightweight, zero-dependency command-line task manager built with Python to track, organize, and manage your daily tasks directly from the terminal.
Project URL: https://roadmap.sh/projects/task-tracker
Sample solution for the Task Tracker challenge from roadmap.sh.

Features

• Add, Update & Delete Tasks: Manage your to-do items using simple positional CLI arguments.
• Status Tracking: Mark tasks as todo, in-progress, or done.
• Smart Filtering: View all tasks or filter them by their current status.
• Automatic Timestamps: Tracks when each task was created and last updated.
• Local JSON Persistence: Automatically saves and loads tasks from data.json with zero external dependencies.

Prerequisites

• Python 3.8 or higher

Installation

1. Clone the repository:bash
git clone https://github.com/Joban1-dev/TaskManager.git
cd TaskManager
Use code with caution.

Usage

Run the script using Python (or use task-cli on Windows via task-cli.bat):
bash
# Add a new task
python main.py add "Buy groceries"

# Update an existing task (by ID)
python main.py update 1 "Buy groceries and cook dinner"

# Delete a task (by ID)
python main.py delete 1

# Mark a task's status (todo, in-progress, or done)
python main.py mark 1 in-progress
python main.py mark 1 done

# List all tasks
python main.py list
python main.py list all

# List tasks by status
python main.py list done
python main.py list todo
python main.py list in-progress
Use code with caution.

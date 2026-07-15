# ✅ To-Do List (Tkinter GUI)

A clean, dark-themed desktop To-Do List application built with
Python's built-in **Tkinter** GUI library. Tasks are saved to a
local JSON file so they persist every time you open the app.

---

## 📋 Internship Submission Details

| Field            | Value                                                              |
|------------------|--------------------------------------------------------------------|
| **Intern ID**    | CITS6383                                                            |
| **Full Name**    | Amit Singh                                             |
| **No. of Weeks** | 4 weeks                                                            |
| **Project Name** | To-Do List (Tkinter GUI)                                           |
| **Project Scope**| Build a desktop GUI application using Python's Tkinter library that lets users add, view, and delete tasks. Tasks are persisted to a local JSON file so they survive application restarts. |

---

## ✨ Features

- ➕ **Add tasks** — type a task title and press Enter or click "+ Add"
- 📋 **View tasks** — scrollable list showing task ID, title, and date added
- 🗑️ **Delete tasks** — select any task and click Delete (or press the Delete key)
- 💾 **Persistent storage** — tasks saved to `tasks.json`, survive app restarts
- 🎨 **Dark theme** — clean Catppuccin-inspired colour palette
- ⌨️ **Keyboard shortcuts** — Enter to add, Delete key to remove, Escape to clear input
- 📊 **Status bar** — live task count shown at the bottom

---

## 🛠️ Tech Stack

- **Language:** Python 3.9+
- **GUI:** Tkinter (Python standard library — no install needed)
- **Storage:** JSON file (`tasks.json`) via Python's built-in `json` module

---

## 📂 Project Structure

```
todo-list-gui/
├── src/
│   ├── main.py       # GUI layout, widgets, event handlers
│   └── storage.py    # Load/save tasks to tasks.json
├── screenshots/
│   ├── 01_tasks_list.png
│   └── 02_empty_state.png
├── docs/
│   └── DOCUMENTATION.md
├── requirements.txt
├── .gitignore
└── README.md
```

> **Note:** `tasks.json` is created automatically on first use and
> is listed in `.gitignore` — it won't be committed to GitHub.

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/todo-list-gui.git
cd todo-list-gui
```

### 2. Run the app
```bash
cd src
python main.py
```

No `pip install` needed — Tkinter is included with Python.

> **Linux users:** If you get a Tkinter error, run:
> `sudo apt install python3-tk`

---

## ⌨️ Keyboard Shortcuts

| Key        | Action                        |
|------------|-------------------------------|
| `Enter`    | Add the typed task            |
| `Delete`   | Delete the selected task      |
| `Escape`   | Clear the input field         |

---

## 📸 Screenshots

See the [`screenshots/`](./screenshots) folder for output images.

---

## 📖 Documentation

See [`docs/DOCUMENTATION.md`](./docs/DOCUMENTATION.md) for full technical documentation.

---

## 🙋 Author

**Amit Singh**  
Intern ID: CITS6383

# To-Do List (Tkinter GUI) — Technical Documentation

## 1. Overview

To-Do List (Tkinter GUI) is a desktop application built using Python's
built-in `tkinter` library. It provides a simple, clean graphical
interface for managing a personal task list. Tasks are automatically
saved to a `tasks.json` file so they persist between sessions.

This project was built as part of a 4-week internship (Intern ID:
`CITS6383`) to demonstrate GUI programming, event-driven design, and
file-based persistence in Python.

## 2. Architecture

The project is split into two modules:

| Module       | Responsibility                                                   |
|--------------|------------------------------------------------------------------|
| `main.py`    | Entire GUI — window config, widget layout, event handlers, list refresh |
| `storage.py` | All file I/O — loading, saving, adding, and deleting tasks in `tasks.json` |

This separation means the GUI layer (`main.py`) never directly touches
the file system — it only calls functions from `storage.py`. This
makes both modules easier to read, test, and modify independently.

## 3. GUI Design

### 3.1 Widget Hierarchy

```
Tk (root window)
├── Frame  — Header (title + subtitle)
├── Frame  — separator line
├── Frame  — Input row
│   ├── Label  "New Task:"
│   ├── Entry  (text input)
│   └── Button "+ Add"
├── Frame  — Task list area
│   ├── Label  "YOUR TASKS"
│   └── Frame  (border container)
│       ├── Scrollbar
│       └── Listbox  (task items)
├── Frame  — Delete button row
│   ├── Label  (hint text)
│   └── Button "Delete Selected Task"
├── Frame  — separator line
└── Label  — Status bar (task count)
```

### 3.2 Colour Palette

The app uses a dark "Catppuccin Mocha"-inspired palette:

| Role             | Hex       |
|------------------|-----------|
| Main background  | `#1e1e2e` |
| Panel background | `#181825` |
| Input background | `#313244` |
| List background  | `#24273a` |
| Primary text     | `#cdd6f4` |
| Muted text       | `#6c7086` |
| Blue accent      | `#89b4fa` |
| Green (add btn)  | `#a6e3a1` |
| Red (delete btn) | `#f38ba8` |

## 4. Data Flow

### Adding a task
1. User types in the Entry widget and presses Enter or clicks "+ Add"
2. `_on_add()` reads `entry_var.get()`, validates it is not empty
3. `storage.add_task(tasks, title)` appends a new dict to the list
   and calls `save_tasks()` to write the updated list to `tasks.json`
4. `_refresh_list()` clears and repopulates the Listbox

### Deleting a task
1. User clicks a row in the Listbox to select it
2. User clicks "Delete Selected Task" or presses the Delete key
3. `_on_delete()` reads `listbox.curselection()` to find the index
4. A confirmation dialog (`messagebox.askyesno`) is shown
5. If confirmed, `storage.delete_task(tasks, task_id)` filters the
   entry out and saves the updated list
6. `_refresh_list()` updates the Listbox

### Persistence
- On startup, `storage.load_tasks()` reads `tasks.json` (or returns
  `[]` if it doesn't exist yet)
- Every add/delete immediately writes the full updated list back to
  `tasks.json` via `storage.save_tasks()`
- No manual "Save" button is needed — the file is always up to date

## 5. Event Handling

Tkinter is event-driven: code only runs in response to user actions.
The app binds three keyboard shortcuts at the root window level:

| Event      | Handler       | Action                     |
|------------|---------------|----------------------------|
| `<Return>` | `_on_add()`   | Add typed task             |
| `<Delete>` | `_on_delete()`| Delete selected task       |
| `<Escape>` | lambda        | Clear the input Entry      |

Button widgets are connected to the same handlers via their `command=`
parameter, so keyboard and mouse trigger identical code paths.

## 6. Key Design Decisions

- **`ToDoApp` class** wraps the entire application, keeping all widget
  references and handlers in one organised object rather than scattered
  globals.
- **`_refresh_list()`** is the single source of truth for what the
  Listbox shows — any change (add or delete) calls it, preventing the
  UI from getting out of sync with the data.
- **`StringVar`** is used for the Entry widget so the input can be
  cleared programmatically with `entry_var.set("")` after adding a task.
- **Empty-state message** is inserted into the Listbox itself (in muted
  text) when there are no tasks, giving clear feedback to new users.

## 7. Limitations & Future Improvements

- No task editing — a double-click to edit inline would be a natural
  next step
- No priority levels or categories — could add a dropdown to assign
  High/Medium/Low priority with colour coding
- No due dates — the `tasks.json` schema can easily be extended with
  a `due_date` field
- Single-file storage — for large task lists, SQLite would be more
  efficient than rewriting the entire JSON file on every change
- No search/filter bar — useful when the list grows long

## 8. References

- Python Tkinter docs: https://docs.python.org/3/library/tkinter.html
- Tkinter widget reference: https://tkdocs.com/tutorial/index.html
- Catppuccin colour palette: https://github.com/catppuccin/catppuccin

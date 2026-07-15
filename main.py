"""
main.py
-------
Entry point for the To-Do List (Tkinter GUI).

Builds and runs the full graphical interface using Python's built-in
Tkinter library — no external GUI frameworks needed.

Run with:
    python main.py

Features:
    - Add tasks via an input field + button (or press Enter)
    - View all tasks in a scrollable list with their creation date
    - Delete a selected task with a button (or press Delete key)
    - Tasks auto-saved to tasks.json — persist after closing the app
    - Task counter shown in the status bar

Project structure:
    main.py      -> GUI layout, event handlers (this file)
    storage.py   -> Load/save tasks to tasks.json
"""

import tkinter as tk
from tkinter import messagebox, font as tkfont
import storage

# ── Colour palette ────────────────────────────────────────────────────────────
BG_MAIN       = "#1e1e2e"   # dark background
BG_SIDEBAR    = "#181825"   # slightly darker panel
BG_INPUT      = "#313244"   # input field background
BG_LIST       = "#24273a"   # listbox background
BG_ITEM       = "#313244"   # task item background
BG_ITEM_SEL   = "#89b4fa"   # selected task (blue)
FG_MAIN       = "#cdd6f4"   # main text (light)
FG_MUTED      = "#6c7086"   # muted / secondary text
FG_SEL        = "#1e1e2e"   # text on selected (dark on blue)
ACCENT_GREEN  = "#a6e3a1"   # add button / success
ACCENT_RED    = "#f38ba8"   # delete button / danger
ACCENT_BLUE   = "#89b4fa"   # title / highlights
BORDER        = "#45475a"   # separator / border colour
# ──────────────────────────────────────────────────────────────────────────────


class ToDoApp:
    """
    Main application class.
    Holds all widget references, the in-memory task list, and
    all event-handler methods.
    """

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.tasks: list = storage.load_tasks()

        self._configure_window()
        self._build_ui()
        self._bind_keys()
        self._refresh_list()

    # ── Window setup ──────────────────────────────────────────────────────────

    def _configure_window(self) -> None:
        """Set window title, size, background, and make it non-resizable."""
        self.root.title("To-Do List")
        self.root.geometry("560x520")
        self.root.resizable(False, False)
        self.root.configure(bg=BG_MAIN)
        # Centre on screen
        self.root.update_idletasks()
        w = self.root.winfo_width()
        h = self.root.winfo_height()
        x = (self.root.winfo_screenwidth()  // 2) - (w // 2)
        y = (self.root.winfo_screenheight() // 2) - (h // 2)
        self.root.geometry(f"+{x}+{y}")

    # ── UI construction ───────────────────────────────────────────────────────

    def _build_ui(self) -> None:
        """Build and lay out every widget in the window."""
        self._build_header()
        self._build_input_row()
        self._build_task_list()
        self._build_delete_button()
        self._build_status_bar()

    def _build_header(self) -> None:
        """Title bar at the top."""
        header = tk.Frame(self.root, bg=BG_SIDEBAR, pady=14)
        header.pack(fill="x")

        tk.Label(
            header,
            text="✅  To-Do List",
            font=("Segoe UI", 18, "bold"),
            bg=BG_SIDEBAR,
            fg=ACCENT_BLUE,
        ).pack()

        tk.Label(
            header,
            text="Stay organised. Get things done.",
            font=("Segoe UI", 9),
            bg=BG_SIDEBAR,
            fg=FG_MUTED,
        ).pack()

        # Thin separator line
        tk.Frame(self.root, bg=BORDER, height=1).pack(fill="x")

    def _build_input_row(self) -> None:
        """Text entry + Add button row."""
        row = tk.Frame(self.root, bg=BG_MAIN, pady=16, padx=20)
        row.pack(fill="x")

        tk.Label(
            row,
            text="New Task:",
            font=("Segoe UI", 10),
            bg=BG_MAIN,
            fg=FG_MUTED,
            width=9,
            anchor="w",
        ).pack(side="left")

        self.entry_var = tk.StringVar()
        self.entry = tk.Entry(
            row,
            textvariable=self.entry_var,
            font=("Segoe UI", 11),
            bg=BG_INPUT,
            fg=FG_MAIN,
            insertbackground=FG_MAIN,      # cursor colour
            relief="flat",
            bd=0,
            highlightthickness=2,
            highlightbackground=BORDER,
            highlightcolor=ACCENT_BLUE,
        )
        self.entry.pack(side="left", fill="x", expand=True, ipady=6, padx=(0, 10))
        self.entry.focus_set()

        self.add_btn = tk.Button(
            row,
            text="+ Add",
            font=("Segoe UI", 10, "bold"),
            bg=ACCENT_GREEN,
            fg=BG_MAIN,
            activebackground="#94e2d5",
            activeforeground=BG_MAIN,
            relief="flat",
            cursor="hand2",
            padx=14,
            pady=6,
            command=self._on_add,
        )
        self.add_btn.pack(side="left")

    def _build_task_list(self) -> None:
        """Scrollable listbox showing all tasks."""
        frame = tk.Frame(self.root, bg=BG_MAIN, padx=20)
        frame.pack(fill="both", expand=True)

        tk.Label(
            frame,
            text="YOUR TASKS",
            font=("Segoe UI", 8, "bold"),
            bg=BG_MAIN,
            fg=FG_MUTED,
            anchor="w",
        ).pack(fill="x", pady=(0, 6))

        list_frame = tk.Frame(frame, bg=BORDER, bd=1)
        list_frame.pack(fill="both", expand=True)

        scrollbar = tk.Scrollbar(list_frame, bg=BG_SIDEBAR, troughcolor=BG_MAIN)
        scrollbar.pack(side="right", fill="y")

        self.listbox = tk.Listbox(
            list_frame,
            yscrollcommand=scrollbar.set,
            font=("Segoe UI", 11),
            bg=BG_LIST,
            fg=FG_MAIN,
            selectbackground=BG_ITEM_SEL,
            selectforeground=FG_SEL,
            activestyle="none",
            relief="flat",
            bd=0,
            highlightthickness=0,
            selectmode="single",
        )
        self.listbox.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.listbox.yview)

    def _build_delete_button(self) -> None:
        """Delete selected task button."""
        btn_row = tk.Frame(self.root, bg=BG_MAIN, pady=12, padx=20)
        btn_row.pack(fill="x")

        self.del_btn = tk.Button(
            btn_row,
            text="🗑  Delete Selected Task",
            font=("Segoe UI", 10, "bold"),
            bg=ACCENT_RED,
            fg=BG_MAIN,
            activebackground="#eba0ac",
            activeforeground=BG_MAIN,
            relief="flat",
            cursor="hand2",
            padx=16,
            pady=7,
            command=self._on_delete,
        )
        self.del_btn.pack(side="right")

        tk.Label(
            btn_row,
            text="Select a task then click Delete  →",
            font=("Segoe UI", 9),
            bg=BG_MAIN,
            fg=FG_MUTED,
        ).pack(side="right", padx=(0, 10))

    def _build_status_bar(self) -> None:
        """Bottom status bar showing task count."""
        tk.Frame(self.root, bg=BORDER, height=1).pack(fill="x")
        self.status_var = tk.StringVar()
        tk.Label(
            self.root,
            textvariable=self.status_var,
            font=("Segoe UI", 9),
            bg=BG_SIDEBAR,
            fg=FG_MUTED,
            anchor="w",
            padx=20,
            pady=6,
        ).pack(fill="x")

    # ── Key bindings ──────────────────────────────────────────────────────────

    def _bind_keys(self) -> None:
        """Keyboard shortcuts for a smoother experience."""
        self.root.bind("<Return>",  lambda e: self._on_add())
        self.root.bind("<Delete>",  lambda e: self._on_delete())
        self.root.bind("<Escape>",  lambda e: self.entry_var.set(""))

    # ── Event handlers ────────────────────────────────────────────────────────

    def _on_add(self) -> None:
        """Called when the user clicks Add or presses Enter."""
        title = self.entry_var.get().strip()

        if not title:
            messagebox.showwarning("Empty Task", "Please enter a task title before adding.")
            return

        self.tasks = storage.add_task(self.tasks, title)
        self.entry_var.set("")          # clear the input field
        self._refresh_list()
        # Scroll to the newly added item at the bottom
        self.listbox.see(tk.END)

    def _on_delete(self) -> None:
        """Called when the user clicks Delete or presses the Delete key."""
        selection = self.listbox.curselection()

        if not selection:
            messagebox.showwarning("No Selection", "Please select a task to delete.")
            return

        index = selection[0]
        task = self.tasks[index]

        confirmed = messagebox.askyesno(
            "Confirm Delete",
            f'Delete task:\n\n"{task["title"]}"?\n\nThis cannot be undone.',
        )
        if confirmed:
            self.tasks = storage.delete_task(self.tasks, task["id"])
            self._refresh_list()

    # ── List refresh ──────────────────────────────────────────────────────────

    def _refresh_list(self) -> None:
        """
        Clear and repopulate the listbox from self.tasks.
        Also updates the status bar task count.
        """
        self.listbox.delete(0, tk.END)

        if not self.tasks:
            self.listbox.insert(tk.END, "   No tasks yet — add one above! 🎉")
            self.listbox.config(fg=FG_MUTED)
        else:
            self.listbox.config(fg=FG_MAIN)
            for task in self.tasks:
                date_str = task["created_at"][:10]   # show YYYY-MM-DD only
                display = f"  #{task['id']}   {task['title']}   —   added {date_str}"
                self.listbox.insert(tk.END, display)

        count = len(self.tasks)
        self.status_var.set(
            f"  {count} task{'s' if count != 1 else ''} in your list"
            + ("  |  Press Enter to add  •  Delete key to remove" if count > 0 else "")
        )


# ── Entry point ───────────────────────────────────────────────────────────────

def main() -> None:
    root = tk.Tk()
    app = ToDoApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()

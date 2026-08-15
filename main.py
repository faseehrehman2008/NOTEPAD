import tkinter as tk
from tkinter import messagebox

from config import APP_TITLE, WINDOW_WIDTH, WINDOW_HEIGHT
from editor import TextEditor
from file_manager import open_file, save_file


class NotepadApp:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")

        self.current_file = None

        self.editor = TextEditor(root)

        self.create_menu()

        self.root.protocol("WM_DELETE_WINDOW", self.exit_app)

    def create_menu(self):
        menu_bar = tk.Menu(self.root)

        file_menu = tk.Menu(menu_bar, tearoff=0)
        file_menu.add_command(label="New", command=self.new_file)
        file_menu.add_command(label="Open", command=self.open_existing_file)
        file_menu.add_command(label="Save", command=self.save_current_file)
        file_menu.add_command(label="Save As", command=self.save_as)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.exit_app)

        edit_menu = tk.Menu(menu_bar, tearoff=0)
        edit_menu.add_command(
            label="Undo",
            command=lambda: self.editor.text_area.event_generate("<<Undo>>")
        )
        edit_menu.add_command(
            label="Redo",
            command=lambda: self.editor.text_area.event_generate("<<Redo>>")
        )
        edit_menu.add_separator()
        edit_menu.add_command(
            label="Cut",
            command=lambda: self.editor.text_area.event_generate("<<Cut>>")
        )
        edit_menu.add_command(
            label="Copy",
            command=lambda: self.editor.text_area.event_generate("<<Copy>>")
        )
        edit_menu.add_command(
            label="Paste",
            command=lambda: self.editor.text_area.event_generate("<<Paste>>")
        )

        menu_bar.add_cascade(label="File", menu=file_menu)
        menu_bar.add_cascade(label="Edit", menu=edit_menu)

        self.root.config(menu=menu_bar)

    def new_file(self):
        self.editor.clear()
        self.current_file = None
        self.root.title(APP_TITLE)

    def open_existing_file(self):
        file_path, content = open_file()

        if file_path:
            self.editor.set_text(content)
            self.current_file = file_path
            self.root.title(f"{file_path} - {APP_TITLE}")

    def save_current_file(self):
        content = self.editor.get_text()

        saved_path = save_file(
            self.current_file,
            content
        )

        if saved_path:
            self.current_file = saved_path
            self.root.title(f"{saved_path} - {APP_TITLE}")

    def save_as(self):
        content = self.editor.get_text()

        saved_path = save_file(
            None,
            content
        )

        if saved_path:
            self.current_file = saved_path
            self.root.title(f"{saved_path} - {APP_TITLE}")

    def exit_app(self):
        answer = messagebox.askyesno(
            "Exit",
            "Are you sure you want to exit?"
        )

        if answer:
            self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = NotepadApp(root)
    root.mainloop()
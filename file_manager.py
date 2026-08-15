from tkinter import filedialog, messagebox


def open_file():
    file_path = filedialog.askopenfilename(
        title="Open File",
        filetypes=[
            ("Text Files", "*.txt"),
            ("Python Files", "*.py"),
            ("All Files", "*.*")
        ]
    )

    if not file_path:
        return None, None

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        return file_path, content

    except Exception as error:
        messagebox.showerror("Error", f"Could not open file:\n{error}")
        return None, None


def save_file(file_path, content):
    if not file_path:
        return save_as_file(content)

    try:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(content)

        return file_path

    except Exception as error:
        messagebox.showerror("Error", f"Could not save file:\n{error}")
        return None


def save_as_file(content):
    file_path = filedialog.asksaveasfilename(
        title="Save File",
        defaultextension=".txt",
        filetypes=[
            ("Text Files", "*.txt"),
            ("Python Files", "*.py"),
            ("All Files", "*.*")
        ]
    )

    if not file_path:
        return None

    try:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(content)

        return file_path

    except Exception as error:
        messagebox.showerror("Error", f"Could not save file:\n{error}")
        return None
import tkinter as tk
from config import DEFAULT_FONT, DEFAULT_FONT_SIZE


class TextEditor:
    def __init__(self, parent):
        self.text_area = tk.Text(
            parent,
            font=(DEFAULT_FONT, DEFAULT_FONT_SIZE),
            undo=True,
            wrap="word",
            padx=10,
            pady=10
        )

        self.text_area.pack(
            fill="both",
            expand=True
        )

        self.text_area.focus_set()

    def get_text(self):
        return self.text_area.get("1.0", "end-1c")

    def set_text(self, content):
        self.text_area.delete("1.0", "end")
        self.text_area.insert("1.0", content)

    def clear(self):
        self.text_area.delete("1.0", "end")
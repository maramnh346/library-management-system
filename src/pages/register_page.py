"""GUI page for US-01 (Register a Book)."""

import tkinter as tk
from tkinter import messagebox, ttk

from book import Library

FIELDS = ["Title", "Author", "Publication year", "Edition", "Publisher",
          "Number of copies"]


class RegisterPage(ttk.Frame):
    def __init__(self, parent: ttk.Notebook, library: Library) -> None:
        super().__init__(parent, padding=16)
        self.library = library
        self.entries: list[ttk.Entry] = []

        for row, name in enumerate(FIELDS):
            ttk.Label(self, text=name).grid(row=row, column=0, sticky="w", pady=4)
            entry = ttk.Entry(self, width=40)
            entry.grid(row=row, column=1, padx=12, pady=4)
            self.entries.append(entry)

        ttk.Button(self, text="Register book", command=self.register).grid(
            row=len(FIELDS), column=1, sticky="w", padx=12, pady=12)

    def register(self) -> None:
        # [US-01 / AC 5 + AC 6: Confirm success, keep input on errors]
        book = self.library.register_book(*(e.get() for e in self.entries))
        if book is None:
            messagebox.showerror(
                "Book not registered",
                "Fill in all fields, use whole numbers for year and copies, "
                "and check that the book is not already registered.")
            return
        messagebox.showinfo("Book registered", f"'{book.book_title}' was registered.")
        for entry in self.entries:
            entry.delete(0, tk.END)

    def refresh(self) -> None:
        """Nothing to reload on this page."""

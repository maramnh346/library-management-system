"""Main window of the Library Management System.

Run from the project root with:  python src/gui.py
"""

import tkinter as tk
from tkinter import ttk

from book import Library
from pages.register_page import RegisterPage


class PlaceholderPage(ttk.Frame):
    """Stands in until the real page has been built."""

    def __init__(self, parent: ttk.Notebook, library: Library) -> None:
        super().__init__(parent, padding=16)
        ttk.Label(self, text="This page is not built yet.").pack(anchor="w")

    def refresh(self) -> None:
        """Reload the shown data. Called when the tab is opened."""


# One line per page: replace PlaceholderPage with your own class.
PAGES = [
    ("Dashboard", PlaceholderPage),
    ("Books", PlaceholderPage),
    ("Register book", RegisterPage),
    ("Add copies", PlaceholderPage),
    ("Remove", PlaceholderPage),
    ("Borrow and return", PlaceholderPage),
    ("Statistics", PlaceholderPage),
]


def main() -> None:
    window = tk.Tk()
    window.title("Library Management System")
    window.geometry("760x460")

    library = Library()  # shared by all pages
    notebook = ttk.Notebook(window)
    notebook.pack(fill="both", expand=True, padx=8, pady=8)

    for title, page_class in PAGES:
        notebook.add(page_class(notebook, library), text=title)

    notebook.bind(
        "<<NotebookTabChanged>>",
        lambda _event: notebook.nametowidget(notebook.select()).refresh(),
    )
    window.mainloop()


if __name__ == "__main__":
    main()
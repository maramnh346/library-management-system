from dataclasses import dataclass, field


@dataclass
class Book:
    book_id: str
    book_title: str
    book_author: str
    available_copies: int

    @property
    def is_available(self) -> bool:
        # [AC 2: System checks whether a copy is available]
        # Prüft, ob mindestens ein Exemplar (> 0) vorhanden ist.
        return self.available_copies > 0


@dataclass
class BorrowingRecord:
    # [AC 3: System records the borrowing]
    # Struktur zum Festhalten eines einzelnen Ausleihvorgangs.
    book_id: str
    borrower: str = "guest"
    returned: bool = False


@dataclass
class Library:
    books: list[Book] = field(default_factory=list)
    borrowings: list[BorrowingRecord] = field(default_factory=list)

    def find_book(self, book_id: str) -> Book | None:
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None

    # [AC 1: User can select a book]
    # Auswahl erfolgt über `book_id` (und optional `borrower`).
    def borrow_book(self, book_id: str, borrower: str = "guest") -> BorrowingRecord | None:
        book = self.find_book(book_id)
        if book is None:
            print(f"Buch mit ID '{book_id}' wurde nicht gefunden.")
            return None

        # [AC 5: System prevents borrowing if no copies are available]
        # Bei 0 Exemplaren wird abgebrochen: kein Zähler-Update und kein Record.
        if not book.is_available:
            print(f"Keine Exemplare von '{book.book_title}' mehr verfügbar.")
            return None

        # [AC 4: Available quantity decreases by one]
        book.available_copies -= 1

        # [AC 3: System records the borrowing]
        record = BorrowingRecord(book_id=book.book_id, borrower=borrower)
        self.borrowings.append(record)

        print(f"'{book.book_title}' ausgeliehen. Verbleibend: {book.available_copies}")
        return record
        # Issue #5: Return a book
    def return_book(self, book_id: str, borrower: str = "guest") -> BorrowingRecord | None:
        book = self.find_book(book_id)

        if book is None:
            print("Book not found.")
            return None

        for record in reversed(self.borrowings):
            if (
                record.book_id == book_id
                and record.borrower == borrower
                and not record.returned
            ):
                record.returned = True
                book.available_copies += 1

                print(f"'{book.book_title}' returned successfully.")
                return record

        print("No active borrowing found.")
        return None


if __name__ == "__main__":
    books = [
        Book("B-0", "Are we cooked?", "Johnyy Nuts", 1),
        Book("B-1", "Why Is My Code Crying?", "Prof. Segfault", 1),
        Book("B-2", "Deploying on Friday: A Horror Story", "Chad Push-to-Main", 1),
        Book("B-3", "Trust Me Bro, It Works Locally", "A. Nonymous", 1),
        Book("B-4", "How to Center a Div in 47 Steps", "CSS Wizard", 0),
    ]

    library = Library(books=books)
    library.borrow_book("B-2", borrower="Johannes")  # klappt: 1 -> 0, Record angelegt
    library.borrow_book("B-2", borrower="Johannes")  # blockiert: 0 Exemplare
    library.borrow_book("B-4", borrower="Johannes")  # blockiert: startet mit 0 Exemplaren
    
    library.return_book("B-2", borrower="Johannes")  # klappt: 0 -> 1, returned = True
    library.return_book("B-2", borrower="Johannes")  # blockiert: keine aktive Ausleihe mehr
    library.return_book("B-99", borrower="Johannes") # blockiert: Buch existiert nicht
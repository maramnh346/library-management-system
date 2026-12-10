from dataclasses import dataclass, field


@dataclass
class Book:
    book_id: str
    book_title: str
    book_author: str
    available_copies: int

    def __post_init__(self) -> None:
        # Data integrity (NFR-04): a book can never have negative copies.
        if self.available_copies < 0:
            raise ValueError("available_copies must not be negative")

    @property
    def is_available(self) -> bool:
        # [AC 2: System checks whether a copy is available]
        # At least one copy (> 0) must be available.
        return self.available_copies > 0


@dataclass
class BorrowingRecord:
    # [AC 3: System records the borrowing]
    # Stores a single borrowing transaction.
    book_id: str
    borrower: str = "guest"
    returned: bool = False


@dataclass
class Library:
    books: list[Book] = field(default_factory=list)
    borrowings: list[BorrowingRecord] = field(default_factory=list)

    def __post_init__(self) -> None:
        # Every book_id must be unique, otherwise find_book() is ambiguous.
        ids = [book.book_id for book in self.books]
        if len(ids) != len(set(ids)):
            raise ValueError("book_id values must be unique")

    def find_book(self, book_id: str) -> Book | None:
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None

    # [AC 1: User can select a book]
    # A book is selected by its `book_id` (and optionally a `borrower`).
    def borrow_book(self, book_id: str, borrower: str = "guest") -> BorrowingRecord | None:
        book = self.find_book(book_id)
        if book is None:
            print(f"Book with ID '{book_id}' not found.")
            return None

        # [AC 5: System prevents borrowing if no copies are available]
        # With 0 copies we stop here: no counter update and no record.
        if not book.is_available:
            print(f"No copies of '{book.book_title}' available.")
            return None

        # [AC 4: Available quantity decreases by one]
        book.available_copies -= 1

        # [AC 3: System records the borrowing]
        record = BorrowingRecord(book_id=book.book_id, borrower=borrower)
        self.borrowings.append(record)

        print(f"'{book.book_title}' borrowed. Remaining: {book.available_copies}")
        return record

    # Issue #5: Return a book
    def return_book(self, book_id: str, borrower: str = "guest") -> BorrowingRecord | None:
        book = self.find_book(book_id)

        if book is None:
            print(f"Book with ID '{book_id}' not found.")
            return None

        # [AC 2: System checks whether an active borrowing exists]
        for record in reversed(self.borrowings):
            if (
                record.book_id == book_id
                and record.borrower == borrower
                and not record.returned
            ):
                # [AC 3: The return is recorded]
                record.returned = True
                # [AC 4: Available quantity increases by one]
                book.available_copies += 1

                print(f"'{book.book_title}' returned successfully.")
                return record

        # [AC 5: Returning without an active borrowing is rejected]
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
    library.borrow_book("B-2", borrower="Johannes")  # works: 1 -> 0, record created
    library.borrow_book("B-2", borrower="Johannes")  # rejected: 0 copies left
    library.borrow_book("B-4", borrower="Johannes")  # rejected: starts with 0 copies

    library.return_book("B-2", borrower="Johannes")  # works: 0 -> 1, returned = True
    library.return_book("B-2", borrower="Johannes")  # rejected: no active borrowing left
    library.return_book("B-99", borrower="Johannes")  # rejected: book does not exist

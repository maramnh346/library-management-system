from dataclasses import dataclass, field
from datetime import date


@dataclass
class Book:
    book_id: str
    book_title: str
    book_author: str
    available_copies: int
    # [US-01 / AC 1: Additional book details]
    publication_year: int | None = None
    edition: str = ""
    publisher: str = ""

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

    # [US-01 / AC 1: Register a book with all required details]
    def register_book(
        self, title: str, author: str, publication_year: str,
        edition: str, publisher: str, copies: str,
    ) -> Book | None:
        values = {
            "title": title.strip(),
            "author": author.strip(),
            "publication year": publication_year.strip(),
            "edition": edition.strip(),
            "publisher": publisher.strip(),
            "number of copies": copies.strip(),
        }

        # [US-01 / AC 2: All fields are required]
        for name, value in values.items():
            if not value:
                print(f"Missing required field: {name}.")
                return None  # [US-01 / AC 6: Nothing is saved]

        # [US-01 / AC 3: Whole year, not in the future]
        try:
            year = int(values["publication year"])
        except ValueError:
            print("Publication year must be a whole number.")
            return None
        if year > date.today().year:
            print("Publication year must not be in the future.")
            return None

        # [US-01 / AC 4: Copies are a whole number of 0 or more]
        try:
            count = int(values["number of copies"])
        except ValueError:
            print("Number of copies must be a whole number.")
            return None
        if count < 0:
            print("Number of copies must not be negative.")
            return None

        # Proposed rule: reject duplicate books
        def key(*parts: object) -> tuple[str, ...]:
            return tuple(str(part).casefold() for part in parts)

        new_key = key(values["title"], values["author"], year,
                      values["edition"], values["publisher"])
        for book in self.books:
            if key(book.book_title, book.book_author, book.publication_year,
                   book.edition, book.publisher) == new_key:
                print("This book is already registered.")
                return None

        number = 0
        while self.find_book(f"B-{number}") is not None:
            number += 1

        # [US-01 / AC 5: Save the book and confirm]
        book = Book(f"B-{number}", values["title"], values["author"], count,
                    year, values["edition"], values["publisher"])
        self.books.append(book)
        print(f"'{book.book_title}' registered with ID {book.book_id}.")
        return book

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


# [US-01 / AC 1: Administrator enters the details]
def register_book_from_input(library: Library) -> Book | None:
    return library.register_book(
        input("Title: "),
        input("Author: "),
        input("Publication year: "),
        input("Edition: "),
        input("Publisher: "),
        input("Number of copies: "),
    )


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

    register_book_from_input(library)
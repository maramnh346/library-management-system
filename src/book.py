from dataclasses import dataclass, field


@dataclass
class Book:
    book_id: str
    book_title: str
    book_author: str
    available_copies: int

    @property
    def is_available(self) -> bool:
        return self.available_copies > 0


@dataclass
class BorrowingRecord:
    book_id: str
    borrower: str = "guest"


@dataclass
class Library:
    books: list[Book] = field(default_factory=list)
    borrowings: list[BorrowingRecord] = field(default_factory=list)

    def find_book(self, book_id: str) -> Book | None:
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None

    def borrow_book(self, book_id: str, borrower: str = "guest") -> BorrowingRecord | None:
        book = self.find_book(book_id)
        if book is None:
            print(f"Buch mit ID '{book_id}' wurde nicht gefunden.")
            return None

        if not book.is_available:
            print(f"Keine Exemplare von '{book.book_title}' mehr verfügbar.")
            return None

        book.available_copies -= 1
        record = BorrowingRecord(book_id=book.book_id, borrower=borrower)
        self.borrowings.append(record)
        print(f"'{book.book_title}' ausgeliehen. Verbleibend: {book.available_copies}")
        return record
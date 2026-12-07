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
    
if __name__ == "__main__":
    books = [
        Book("B-0", "Are we cooked?", "Johnyy Nuts", 1),
        Book("B-1", "Why Is My Code Crying?", "Prof. Segfault", 1),
        Book("B-2", "Deploying on Friday: A Horror Story", "Chad Push-to-Main", 1),
        Book("B-3", "Trust Me Bro, It Works Locally", "A. Nonymous", 1),
        Book("B-4", "How to Center a Div in 47 Steps", "CSS Wizard", 0),
    ]

    library = Library(books=books)
    library.borrow_book("B-2", borrower="Johannes")
    library.borrow_book("B-2", borrower="Johannes")
    library.borrow_book("B-4", borrower="Johannes")
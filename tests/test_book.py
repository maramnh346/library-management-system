"""Unit tests for US-03 (Borrow a Book) and US-04 (Return a Book).

Run from the project root with:  python -m pytest
"""

import pytest

from book import Book, Library


@pytest.fixture
def library() -> Library:
    return Library(
        books=[
            Book("B-1", "Available Book", "Author A", 1),
            Book("B-2", "Unavailable Book", "Author B", 0),
            Book("B-3", "Popular Book", "Author C", 3),
        ]
    )


# ---------- US-03: Borrow a Book ----------

def test_user_can_select_book_by_id(library):
    # AC 1
    assert library.find_book("B-1").book_title == "Available Book"


def test_borrow_available_book_succeeds(library):
    # AC 2 + AC 3
    record = library.borrow_book("B-1", borrower="Anna")

    assert record is not None
    assert record.book_id == "B-1"
    assert record.borrower == "Anna"
    assert record.returned is False
    assert record in library.borrowings


def test_borrow_decreases_available_copies_by_one(library):
    # AC 4
    library.borrow_book("B-3", borrower="Anna")

    assert library.find_book("B-3").available_copies == 2


def test_borrow_rejected_when_no_copies_available(library):
    # AC 5
    record = library.borrow_book("B-2", borrower="Anna")

    assert record is None
    assert library.find_book("B-2").available_copies == 0
    assert library.borrowings == []


def test_borrow_rejected_after_last_copy_is_taken(library):
    # AC 5
    library.borrow_book("B-1", borrower="Anna")
    second = library.borrow_book("B-1", borrower="Ben")

    assert second is None
    assert library.find_book("B-1").available_copies == 0
    assert len(library.borrowings) == 1


def test_borrow_unknown_book_is_rejected(library):
    assert library.borrow_book("B-99", borrower="Anna") is None
    assert library.borrowings == []


# ---------- US-04: Return a Book ----------

def test_return_borrowed_book_succeeds(library):
    # AC 1 + AC 2 + AC 3
    library.borrow_book("B-1", borrower="Anna")
    record = library.return_book("B-1", borrower="Anna")

    assert record is not None
    assert record.returned is True


def test_return_increases_available_copies_by_one(library):
    # AC 4
    library.borrow_book("B-3", borrower="Anna")
    library.return_book("B-3", borrower="Anna")

    assert library.find_book("B-3").available_copies == 3


def test_return_without_borrowing_is_rejected(library):
    # AC 5
    assert library.return_book("B-1", borrower="Anna") is None
    assert library.find_book("B-1").available_copies == 1


def test_returning_same_book_twice_is_rejected(library):
    # AC 5
    library.borrow_book("B-1", borrower="Anna")
    library.return_book("B-1", borrower="Anna")
    second = library.return_book("B-1", borrower="Anna")

    assert second is None
    assert library.find_book("B-1").available_copies == 1


def test_return_unknown_book_is_rejected(library):
    assert library.return_book("B-99", borrower="Anna") is None


def test_return_by_different_borrower_is_rejected(library):
    # Current behaviour: only the person who borrowed can return (see Q-02/Q-03).
    library.borrow_book("B-1", borrower="Anna")

    assert library.return_book("B-1", borrower="Ben") is None
    assert library.find_book("B-1").available_copies == 0


# ---------- Data integrity (NFR-04) ----------

def test_negative_copies_are_not_allowed():
    with pytest.raises(ValueError):
        Book("B-1", "Title", "Author", -1)


def test_duplicate_book_ids_are_not_allowed():
    with pytest.raises(ValueError):
        Library(books=[Book("B-1", "A", "X", 1), Book("B-1", "B", "Y", 1)])

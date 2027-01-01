"""Unit tests for US-01 (Register a Book)."""

import pytest

from book import Library

VALID = ["Clean Code", "Robert C. Martin", "2008", "1st", "Prentice Hall", "2"]


def test_valid_book_is_saved(capsys: pytest.CaptureFixture[str]) -> None:
    # [US-01 / AC 1: All six details can be entered]
    # [US-01 / AC 5: Valid book is saved and confirmed]
    library = Library()
    book = library.register_book(*VALID)
    assert book is not None
    assert library.books == [book]
    assert (book.publication_year, book.available_copies) == (2008, 2)
    assert "registered" in capsys.readouterr().out


@pytest.mark.parametrize(
    "index, value",
    [(i, " ") for i in range(6)]
    + [(2, "abc"), (2, "9999"), (5, "-1"), (5, "1.5")],
)
def test_invalid_input_saves_nothing(index: int, value: str) -> None:
    # [US-01 / AC 2: All fields are required]
    # [US-01 / AC 3: Year is a whole number, not in the future]
    # [US-01 / AC 4: Copies are a whole number, 0 or more]
    # [US-01 / AC 6: Invalid input saves nothing]
    library = Library()
    data = VALID.copy()
    data[index] = value
    assert library.register_book(*data) is None
    assert library.books == []


def test_duplicate_is_rejected() -> None:
    # Proposed rule: no duplicate books
    library = Library()
    library.register_book(*VALID)
    assert library.register_book(*VALID) is None
    assert len(library.books) == 1

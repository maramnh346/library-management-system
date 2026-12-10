# Library Management System

A university Scrum project for managing library books, borrowings, returns, ratings and statistics.

**Status:** In development  
**Methodology:** Scrum  
**Technology:** Python

## Project goals
- Register books and manage copies.
- View book availability.
- Borrow and return books.
- Rate books from 0 to 5 stars.
- Track borrowing frequency and average ratings.
- Add and remove book copies.

## Planned features
1. Register a Book
2. View Available Books
3. Borrow a Book
4. Return a Book
5. Rate a Book
6. View Borrowing Statistics
7. Add Book Copies
8. Remove Books or Copies

## Scrum roles
| Role | Responsibility | Team member |
|---|---|---|
| Product Owner | Clarifies requirements and orders the Product Backlog | Maram Nheri |
| Scrum Master | Supports and facilitates the Scrum process | Annamaria Szaszko |
| Developers | Design, implement, test and integrate the product | Hanieh Karim, Johannes Kesete, Manja Stierle |

## Definition of Done
A User Story is Done when:
- Its agreed Acceptance Criteria are fulfilled.
- The functionality is implemented and tested.
- No known critical defects remain.
- The code follows agreed conventions.
- The change is integrated into the shared repository.
- The team can demonstrate that it works.


## Sprint 1
**Goal:** Implement basic book borrowing and returning.  
**Selected stories:** Borrow a Book; Return a Book.  
**Duration:** Two weeks.  
**Status:** Update to Planning / In Progress / Completed.

See [Sprint_1_Plan]https://github.com/maramnh346/library-management-system/blob/main/docs/sprints/sprint-1.md

## Documentation
- [Requirements] https://github.com/maramnh346/library-management-system/blob/main/Requirements
- [Sprint_1_Plan] https://github.com/maramnh346/library-management-system/blob/main/docs/sprints/sprint-1.md
- [Sprint 1 Retro]https://github.com/maramnh346/library-management-system/blob/main/docs/sprints/sprint-1-retrospective.md
- [Sprint_1_Review]https://github.com/maramnh346/library-management-system/blob/main/docs/sprints/sprint-1-review.md
- [Use Case Diagram]https://github.com/maramnh346/library-management-system/blob/main/docs/diagrams/use-case-diagram.md
- [Class Diagram]https://github.com/maramnh346/library-management-system/blob/main/docs/diagrams/class-diagram.md
- [Borrow Book Sequence]https://github.com/maramnh346/library-management-system/blob/main/docs/diagrams/borrow-book-sequence.md
- [Return Book Sequence]https://github.com/maramnh346/library-management-system/blob/main/docs/diagrams/return-book-sequence.md

## Project board
[Project_board]https://github.com/users/maramnh346/projects/2

## Setup
**Requirements:** Python 3.10 or newer.

```bash
# Install the test tool
pip install -r requirements-dev.txt

# Run the demo
python src/book.py

# Run the automated tests
python -m pytest
```

## Coding conventions
*Proposal – to be confirmed by the team.*
- Code follows [PEP 8](https://peps.python.org/pep-0008/) (4 spaces, `snake_case` for functions and variables, `PascalCase` for classes).
- Code, comments and user messages are written in **English**.
- Use type hints for function parameters and return values.
- Mark which Acceptance Criterion a piece of code fulfils with a comment, e.g. `# [AC 3: ...]`.
- Every User Story gets automated tests in `tests/` that cover all its Acceptance Criteria.
- All tests must pass before a change is merged into `main`.

## Collaboration
Use GitHub Issues for User Stories and tasks, the Project board to track progress, and Pull Requests for code review if agreed by the team.


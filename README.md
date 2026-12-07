# Requirements Specification — Library Management System

**Version:** 0.1 — Initial draft  
**Status:** Draft for team review

> Requirements are refined throughout the Scrum project. Items marked as open must be discussed and agreed by the team.

## 1. Purpose
The system is a library application in which books can be registered, borrowed, returned and rated. It also tracks how often books are borrowed and their average ratings.

## 2. Scope
- Register books with title, author, publication year, edition, publisher and number of copies.
- Borrow and return books.
- Rate books from 0 to 5 stars.
- Track borrowing frequency and average ratings.
- Add one or more copies and remove a book or copies.
- Provide a GUI or API.

User accounts, authentication, due dates, reservations, fines and notifications are not specified in the initial brief. Treat them as open decisions, not confirmed requirements.

## 3. Book information
| Attribute | Description |
|---|---|
| Title | Book title |
| Author | Author name |
| Publication year | Year published |
| Edition | Edition information |
| Publisher | Publisher name |
| Number of copies | Total copies owned by the library |
| Available copies | Copies currently available; needed for availability tracking |

## 4. User Stories and Functional Requirements

### US-01 — Register a Book
**User Story:** As a library administrator, I want to register a new book so that it can be managed by the library.
- FR-01.1 The system shall allow a new book to be registered.
- FR-01.2 The system shall store title, author, publication year, edition and publisher.
- FR-01.3 The system shall store the number of copies.
- FR-01.4 The registered book shall be available in the library system.

**Draft acceptance criteria:** Valid book information can be saved and retrieved; the entered copy quantity is recorded.

### US-02 — View Available Books
**User Story:** As a library user, I want to view available books so that I can find books that can be borrowed.
- FR-02.1 The system shall display registered books.
- FR-02.2 The system shall display each book's title and author.
- FR-02.3 The system shall display the number of available copies.
- FR-02.4 The system shall distinguish books with available copies from books with none available.

**Draft acceptance criteria:** Users can see registered books and their availability; a book with zero available copies is shown as unavailable.

### US-03 — Borrow a Book
**User Story:** As a library user, I want to borrow an available book so that I can use it.
- FR-03.1 The system shall allow a book to be selected for borrowing.
- FR-03.2 The system shall check whether at least one copy is available.
- FR-03.3 The system shall record a successful borrowing.
- FR-03.4 The system shall reduce available quantity by one after successful borrowing.
- FR-03.5 The system shall prevent borrowing when no copy is available.
- FR-03.6 The system shall store relevant borrowing information.

**Draft acceptance criteria:**
- If at least one copy is available, a borrowing can be recorded.
- After successful borrowing, available quantity decreases by one.
- If no copy is available, borrowing is rejected and quantity does not change.
- The system retains enough information to identify the active borrowing.

**Open decisions:** Is a user/account required? What information belongs in a borrowing record? Are due dates required? Are individual copies identified or only quantities tracked?

### US-04 — Return a Book
**User Story:** As a library user, I want to return a borrowed book so that it becomes available to others.
- FR-04.1 The system shall allow a borrowed book to be returned.
- FR-04.2 The system shall check that an active borrowing exists.
- FR-04.3 The system shall record the return.
- FR-04.4 The system shall increase available quantity by one after successful return.
- FR-04.5 The system shall prevent a return if no matching active borrowing exists.

**Draft acceptance criteria:**
- If an active borrowing exists, the return can be recorded.
- After successful return, available quantity increases by one.
- If no active borrowing exists, the return is rejected and quantity does not change.

**Open decisions:** How is a borrowing identified? Is a user/account required? Must return dates be stored? How are damaged or lost books handled?

### US-05 — Rate a Book
**User Story:** As a library user, I want to rate a book so that its rating can be seen by others.
- FR-05.1 The system shall accept a rating from 0 to 5 stars.
- FR-05.2 The system shall store submitted ratings.
- FR-05.3 The system shall calculate the average rating for a book.
- FR-05.4 The system shall display the average rating.

**Open decisions:** Who may rate? Can a user change a rating? Is one rating allowed per user per book?

### US-06 — View Borrowing Statistics
**User Story:** As a library administrator, I want to view borrowing statistics so that I can understand how frequently books are borrowed.
- FR-06.1 The system shall track how often each book is borrowed.
- FR-06.2 The system shall calculate total borrowings per book.
- FR-06.3 The system shall calculate average rating per book.
- FR-06.4 The system shall display these statistics.

## 5. Additional User Stories from the project brief

### US-07 — Add Book Copies
**User Story:** As a library administrator, I want to add copies of an existing book so that more copies become available.
- FR-07.1 The system shall allow one or more copies to be added.
- FR-07.2 The system shall update total quantity.
- FR-07.3 The system shall update available quantity consistently.

### US-08 — Remove a Book or Copies
**User Story:** As a library administrator, I want to remove a book or some copies so that the inventory remains accurate.
- FR-08.1 The system shall allow a book to be removed.
- FR-08.2 The system shall allow one or more copies to be removed.
- FR-08.3 The system shall update total quantity.
- FR-08.4 The system shall prevent inconsistent inventory data.

**Open decision:** How should removal work if copies are currently borrowed?

## 6. Proposed Non-Functional Requirements
These are team proposals, not all explicitly stated in the project brief.
- NFR-01 Usability: The interface should be understandable for intended users.
- NFR-02 Performance: Normal actions should complete within a response time agreed by the team.
- NFR-03 Reliability: Borrowing and returning must not leave availability inconsistent.
- NFR-04 Data integrity: Available copies must not be negative or exceed total copies.
- NFR-05 Security: Only authorized roles should modify inventory, if roles are implemented.
- NFR-06 Maintainability: Code should follow agreed conventions and remain understandable.
- NFR-07 Compatibility: The application should run on the platforms selected by the team.

## 7. Sprint 1
**Goal:** Implement basic book borrowing and returning.  
**Selected stories:** US-03 Borrow a Book; US-04 Return a Book.

The stories depend on book data and a way to identify active borrowings. The team must decide how to provide this in Sprint 1. Predefined test data is one possible approach, not a confirmed product requirement.

## 8. Open Decisions Log
| ID | Question | Status |
|---|---|---|
| Q-01 | Are user accounts required? | Open |
| Q-02 | What fields are stored in a borrowing record? | Open |
| Q-03 | Are due dates required? | Open |
| Q-04 | Track individual copies or quantities? | Open |
| Q-05 | Who may rate a book? | Open |
| Q-06 | Can a book be removed while copies are borrowed? | Open |
| Q-07 | GUI or API? | Open |
| Q-08 | Which technology stack? | Open |

## 9. Requirements Management
- The Product Owner clarifies requirements and orders the Product Backlog.
- Developers discuss feasibility, dependencies and technical implementation.
- The team refines User Stories and agrees on Acceptance Criteria.
- Decisions and changes are documented in GitHub.
- Requirements are refined throughout the project.



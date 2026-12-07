# Sprint 1 – Plan

## 1. Sprint Goal

Implement the basic book borrowing and returning functionality.

## 2. Sprint Duration

Two weeks (according to the course example).

Start date: To be decided  
End date: To be decided

## 3. Selected User Stories

### US-03: Borrow a Book

As a library user, I want to borrow an available book so that I can use it.

**Acceptance Criteria:**
- The user can select a book.
- The system checks whether a copy is available.
- The system records the borrowing.
- Available copies decrease by one after successful borrowing.
- Borrowing is rejected if no copies are available.

### US-04: Return a Book

As a library user, I want to return a borrowed book so that it becomes available to others.

**Acceptance Criteria:**
- The system identifies the borrowed book.
- The system checks whether an active borrowing exists.
- The return is recorded.
- Available copies increase by one after successful return.
- Returning a book without an active borrowing is rejected.

## 4. Dependencies and Open Questions

- How will the system identify users?
- What information should a borrowing record contain?
- Will predefined book data be used during Sprint 1?
- Will the system track individual copies or only quantities?

## 5. Development Tasks

The developers will break down the User Stories into smaller technical tasks during Sprint Planning.

Possible tasks include:
- Check book availability.
- Implement borrowing functionality.
- Update available book quantity.
- Implement returning functionality.
- Test borrowing and returning.

## 6. Sprint Status

Planning – Update when development starts.

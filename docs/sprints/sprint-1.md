# Sprint 1 – Plan

## 1. Sprint Goal

Implement the basic book borrowing and returning functionality.

## 2. Sprint Duration

Two weeks.

Start date: 26.11.2026  
End date: 09.12.2026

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


## 4. Development Tasks

The developers will break down the User Stories into smaller technical tasks during Sprint Planning.

Possible tasks include:
- Check book availability.
- Implement borrowing functionality.
- Update available book quantity.
- Implement returning functionality.
- Test borrowing and returning.

## 5. Sprint Status

Completed – Borrow and Return functionality implemented and initial acceptance tests passed.

# Sprint 1 – Review

## 1. Sprint Information

- **Sprint:** Sprint 1
- **Duration:** 2 weeks
- **Sprint Goal:** Implement the basic book borrowing and returning functionality.
- **Sprint Status:** Completed development – review pending

## 2. Sprint Goal

The goal of Sprint 1 was to implement the basic borrowing and returning functionality for the Library Management System.

The selected User Stories were:

- US-03: Borrow a Book
- US-04: Return a Book

## 3. Implemented Functionality

The development team implemented the following functionality:

### Borrow a Book
- Find a book using its ID.
- Check whether copies are available.
- Decrease the available quantity after borrowing.
- Create a borrowing record.
- Reject borrowing if no copies are available.

### Return a Book
- Find the requested book.
- Check whether an active borrowing exists.
- Record the return.
- Increase the available quantity after returning.
- Reject returns without an active borrowing.

## 4. Acceptance Test Results

The application was executed locally using Python.

| Test Scenario | Expected Result | Actual Result |
|---|---|---|
| Borrow an available book | Borrowing succeeds | Passed |
| Available quantity decreases by one | Quantity decreases | Passed |
| Borrow a book with no available copies | Borrowing is rejected | Passed |
| Return a borrowed book | Return succeeds | Passed |
| Return the same book twice | Second return is rejected | Passed |
| Return a nonexistent book | Request is rejected | Passed |

**Test Summary:** All six example scenarios produced the expected output.

Note: These results are based on the example execution in `src/book.py`. They do not replace a complete automated test suite or further integration testing.

## 5. Feedback and Discussion

To be completed during the Sprint Review meeting.

- Feedback from Markus:
- Feedback from the team:
- Suggested improvements:
- New requirements:

## 6. Product Backlog Updates

To be updated after the Sprint Review.

- New User Stories:
- Changes to existing requirements:
- Items requiring further clarification:

## 7. Conclusion

The borrowing and returning functionality has been implemented and the initial example tests produced the expected results.

Further testing and confirmation of the Definition of Done should be completed before considering the Sprint fully accepted.

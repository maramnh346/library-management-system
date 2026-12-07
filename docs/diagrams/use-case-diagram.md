# Use Case Diagram

```mermaid
flowchart LR
    User[Library User]
    Admin[Library Administrator]

    User --- View((View Available Books))
    User --- Borrow((Borrow a Book))
    User --- Return((Return a Book))
    User --- Rate((Rate a Book))

    Admin --- Register((Register a Book))
    Admin --- Stats((View Borrowing Statistics))
    Admin --- Add((Add Book Copies))
    Admin --- Remove((Remove Book or Copies))

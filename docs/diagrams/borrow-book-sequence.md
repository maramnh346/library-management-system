# Borrow Book Sequence Diagram

```mermaid
sequenceDiagram
    actor User
    participant System
    participant Inventory
    participant BorrowingStore

    User->>System: Request to borrow a book
    System->>Inventory: Check available copies

    alt Copy available
        Inventory-->>System: Available
        System->>BorrowingStore: Create borrowing record
        System->>Inventory: Decrease available quantity
        System-->>User: Borrowing successful
    else No copy available
        Inventory-->>System: Not available
        System-->>User: Borrowing rejected
    end
```

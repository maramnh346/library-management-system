# Return Book Sequence Diagram

```mermaid
sequenceDiagram
    actor User
    participant System
    participant BorrowingStore
    participant Inventory

    User->>System: Request to return a book
    System->>BorrowingStore: Find active borrowing

    alt Active borrowing exists
        BorrowingStore-->>System: Active borrowing found
        System->>BorrowingStore: Record return
        System->>Inventory: Increase available quantity
        System-->>User: Return successful
    else No active borrowing
        BorrowingStore-->>System: No active borrowing found
        System-->>User: Return rejected
    end
```

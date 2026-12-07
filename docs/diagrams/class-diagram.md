# Class Diagram

```mermaid
classDiagram
    class Book {
      +String title
      +String author
      +int publicationYear
      +String edition
      +String publisher
      +int totalCopies
      +int availableCopies
    }

    class Borrowing {
      +Date borrowDate
      +Date returnDate
      +boolean isActive
    }

    class User {
      +String userId
    }

    class Rating {
      +int stars
    }

    User "1" --> "0..*" Borrowing : makes
    Book "1" --> "0..*" Borrowing : referenced by
    User "1" --> "0..*" Rating : submits
    Book "1" --> "0..*" Rating : receives
```

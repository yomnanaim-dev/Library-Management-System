class DataStore:

    # 1. CATEGORIES
    categories = [
        {
            "category_id": 1,
            "category_name": "Programming",
            "description": "Programming and software development"
        },
        {
            "category_id": 2,
            "category_name": "Database",
            "description": "Database management systems"
        },
        {
            "category_id": 3,
            "category_name": "Computer Science",
            "description": "General computer science books"
        }
    ]

    # 2. AUTHORS
    authors = [
        {
            "author_id": 1,
            "author_name": "Robert Martin",
            "country": "USA"
        },
        {
            "author_id": 2,
            "author_name": "Thomas Connolly",
            "country": "UK"
        },
        {
            "author_id": 3,
            "author_name": "John Smith",
            "country": "USA"
        }
    ]

    # 3. MEMBERS
    members = [
        {
            "member_id": 1,
            "full_name": "Ahmed Mohamed",
            "phone": "01012345678",
            "email": "ahmed@example.com",
            "address": "Cairo",
            "join_date": "2026-12-01",
            "member_status": "ACTIVE"
        },
        {
            "member_id": 2,
            "full_name": "Mona Ali",
            "phone": "01123456789",
            "email": "mona@example.com",
            "address": "Menoufia",
            "join_date": "2026-12-02",
            "member_status": "ACTIVE"
        }
    ]

    # 4. EMPLOYEES
    employees = [
        {
            "employee_id": 1,
            "full_name": "Sara Ahmed",
            "phone": "01098765432",
            "email": "sara@example.com",
            "job_title": "Librarian",
            "hire_date": "2025-01-10"
        },
        {
            "employee_id": 2,
            "full_name": "Omar Hassan",
            "phone": "01198765432",
            "email": "omar.employee@example.com",
            "job_title": "Assistant Librarian",
            "hire_date": "2025-03-15"
        }
    ]

    # 5. BOOKS
    books = [
        {
            "book_id": 1,
            "isbn": "9780132350884",
            "title": "Clean Code",
            "category_id": 1,
            "publisher": "Prentice Hall",
            "publish_year": 2008,
            "price": 450.00
        },
        {
            "book_id": 2,
            "isbn": "9780072465631",
            "title": "Database Systems",
            "category_id": 2,
            "publisher": "Pearson",
            "publish_year": 2014,
            "price": 500.00
        },
        {
            "book_id": 3,
            "isbn": "9780131103627",
            "title": "The C Programming Language",
            "category_id": 1,
            "publisher": "Prentice Hall",
            "publish_year": 1988,
            "price": 350.00
        }
    ]

    # 6. BOOK_AUTHORS
    book_authors = [
        {"book_id": 1, "author_id": 1},
        {"book_id": 2, "author_id": 2},
        {"book_id": 3, "author_id": 3}
    ]

    # 7. BOOK_COPIES
    book_copies = [
        {
            "copy_id": 1,
            "book_id": 1,
            "barcode": "BC1001",
            "copy_status": "BORROWED",
            "acquisition_date": "2025-01-01"
        },
        {
            "copy_id": 2,
            "book_id": 1,
            "barcode": "BC1002",
            "copy_status": "AVAILABLE",
            "acquisition_date": "2025-01-01"
        },
        {
            "copy_id": 3,
            "book_id": 2,
            "barcode": "BC2001",
            "copy_status": "AVAILABLE",
            "acquisition_date": "2025-02-01"
        },
        {
            "copy_id": 4,
            "book_id": 2,
            "barcode": "BC2002",
            "copy_status": "LOST",
            "acquisition_date": "2025-02-01"
        },
        {
            "copy_id": 5,
            "book_id": 3,
            "barcode": "BC3001",
            "copy_status": "DAMAGED",
            "acquisition_date": "2025-03-01"
        }
    ]

    # 8. LOANS
    loans = [
        {
            "loan_id": 1,
            "member_id": 1,
            "employee_id": 1,
            "loan_date": "2026-12-01",
            "loan_status": "OPEN"
        }
    ]

    # 9. LOAN_ITEMS
    loan_items = [
        {
            "loan_item_id": 1,
            "loan_id": 1,
            "copy_id": 1,
            "due_date": "2026-12-15",
            "return_date": None,
            "fine_amount": 0.00
        }
    ]

    # ID GENERATOR
    @classmethod
    def next_id(cls, collection, id_field):
        return max(
            (item[id_field] for item in collection),
            default=0
        ) + 1

    @classmethod
    def next_category_id(cls):
        return cls.next_id(cls.categories, "category_id")

    @classmethod
    def next_author_id(cls):
        return cls.next_id(cls.authors, "author_id")

    @classmethod
    def next_member_id(cls):
        return cls.next_id(cls.members, "member_id")

    @classmethod
    def next_employee_id(cls):
        return cls.next_id(cls.employees, "employee_id")

    @classmethod
    def next_book_id(cls):
        return cls.next_id(cls.books, "book_id")

    @classmethod
    def next_copy_id(cls):
        return cls.next_id(cls.book_copies, "copy_id")

    @classmethod
    def next_loan_id(cls):
        return cls.next_id(cls.loans, "loan_id")

    @classmethod
    def next_loan_item_id(cls):
        return cls.next_id(cls.loan_items, "loan_item_id")
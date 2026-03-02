
from utils_eng_25_02_0230 import is_valid_isbn

books = {
    "B001": {
        "title": "The Great Gatsby",
        "author": "F. Scott Fitzgerald",
        "isbn": "9780743273565",
        "status": "Available",
        "issued_to": None
    },
    "B002": {
        "title": "1984",
        "author": "George Orwell",
        "isbn": "9780451524935",
        "status": "Available",
        "issued_to": None
    },
    "B003": {
        "title": "To Kill a Mockingbird",
        "author": "Harper Lee",
        "isbn": "9780446310789",
        "status": "Available",
        "issued_to": None
    },
    "B004": {
        "title": "Pride and Prejudice",
        "author": "Jane Austen",
        "isbn": "9780141439518",
        "status": "Available",
        "issued_to": None
    },
    "B005": {
        "title": "The Catcher in the Rye",
        "author": "J.D. Salinger",
        "isbn": "9780316769488",
        "status": "Available",
        "issued_to": None
    },
    "B006": {
        "title": "Harry Potter and the Philosopher's Stone",
        "author": "J.K. Rowling",
        "isbn": "9780747532699",
        "status": "Available",
        "issued_to": None
    },
    "B007": {
        "title": "The Hobbit",
        "author": "J.R.R. Tolkien",
        "isbn": "9780547928227",
        "status": "Available",
        "issued_to": None
    }
}

def add_book(book_id: str, title: str, author: str, isbn: str):
    """Add a new book to the library."""
    if book_id in books:
        return False, "Book ID already exists!"
    if not is_valid_isbn(isbn):
        return False, "Invalid ISBN! Must be 10 or 13 digits only."
    
    books[book_id] = {
        "title": title,
        "author": author,
        "isbn": isbn,
        "status": "Available",
        "issued_to": None
    }
    return True, f"Book '{title}' added successfully!"


def search_books(criteria: str, value: str):
    """Search books by title, author or ISBN (case-insensitive for title/author)."""
    results = []
    value_lower = value.lower() if criteria != "isbn" else value
    
    for b_id, info in books.items():
        if (criteria == "title" and value_lower in info["title"].lower()) or \
           (criteria == "author" and value_lower in info["author"].lower()) or \
           (criteria == "isbn" and value == info["isbn"]):
            results.append((b_id, info))
    return results


def display_book(book_id: str, details: dict):
    """Pretty print one book record."""
    print(f"\nBook ID     : {book_id}")
    print(f"Title       : {details['title']}")
    print(f"Author      : {details['author']}")
    print(f"ISBN        : {details['isbn']}")
    print(f"Status      : {details['status']}")
    if details["status"] == "Issued" and details.get("issued_to"):
        print(f"Issued To   : {details['issued_to']}")
    print("-" * 50)


def is_book_available(book_id: str):
    book = books.get(book_id)
    if book and book["status"] == "Available":
        return True, book
    return False, None


def mark_as_issued(book_id: str, member_id: str) -> bool:
    if book_id in books:
        books[book_id]["status"] = "Issued"
        books[book_id]["issued_to"] = member_id
        return True
    return False


def mark_as_available(book_id: str) -> bool:
    if book_id in books:
        books[book_id]["status"] = "Available"
        books[book_id]["issued_to"] = None
        return True
    return False


def get_issued_to(book_id: str):
    book = books.get(book_id)
    return book["issued_to"] if book else None


def get_book_details(book_id: str):
    return books.get(book_id)


def view_issued_books():
    return [(bid, info) for bid, info in books.items() if info["status"] == "Issued"]
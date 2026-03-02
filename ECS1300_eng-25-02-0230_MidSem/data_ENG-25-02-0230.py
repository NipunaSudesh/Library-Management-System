books = [
    ["E001", "The Great Gatsby",              "F. Scott Fitzgerald",   "9780743273565", "Available", None],
    ["E002", "1984",                           "George Orwell",         "9780451524935", "Available", None],
    ["E003", "To Kill a Mockingbird",          "Harper Lee",            "9780446310789", "Available", None],
    ["E004", "Pride and Prejudice",            "Jane Austen",           "9780141439518", "Available", None],
    ["E005", "The Catcher in the Rye",         "J.D. Salinger",         "9780316769488", "Issued",    "M001"],
    ["E006", "Harry Potter and the Philosopher's Stone", "J.K. Rowling", "9780747532699", "Issued",    "M002"],
    ["E007", "The Hobbit",                     "J.R.R. Tolkien",        "9780547928227", "Available", None],
    ["E008", "The Alchemist",                  "Paulo Coelho",          "9780062315007", "Available", None],
    ["E009", "Animal Farm",                    "George Orwell",         "9780451526342", "Available", None],
]

issued_books = [
    ["E005", "M001", "2025-10-10"],
    ["E006", "M002", "2025-11-01"],
]

transactions = [
    ["2025-09-15", "E001", "The Great Gatsby",              "M003", "John Silva",       "Issue"],
    ["2025-09-20", "E001", "The Great Gatsby",              "M003", "John Silva",       "Return"],
    ["2025-10-05", "E002", "1984",                          "M004", "Sara Perera",      "Issue"],
    ["2025-10-10", "E005", "The Catcher in the Rye",        "M001", "Nipuna Fernando",  "Issue"],
    ["2025-10-25", "E003", "To Kill a Mockingbird",         "M005", "Kevin Jayawardena","Issue"],
    ["2025-11-01", "E006", "Harry Potter and the Philosopher's Stone", "M002", "Amaya Ranasinghe", "Issue"],
    ["2025-11-03", "E002", "1984",                          "M004", "Sara Perera",      "Return"],
]
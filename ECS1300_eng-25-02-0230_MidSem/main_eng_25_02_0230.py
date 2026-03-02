
from auth_eng_25_02_0230 import librarian_login

from books_eng_25_02_0230 import (
    add_book, search_books, display_book,
    is_book_available, mark_as_issued, mark_as_available,
    get_issued_to, view_issued_books, get_book_details,
    books   
)

from transactions_eng_25_02_0230 import (
    register_member_if_not_exists, record_transaction,
    add_to_borrowed, remove_from_borrowed, check_if_borrowed,
    get_member_name, view_member_transactions,
    members  
)

from utils_eng_25_02_0230 import get_choice, validate_non_empty


def load_sample_data():
    """Load some example books and members for testing/demo"""
    sample_books_added = 0
    sample_members_added = 0
    sample_issues = 0


    if len(books) == 0:
        sample_data = [
            ("B001", "The Great Gatsby",          "F. Scott Fitzgerald",  "9780743273565"),
            ("B002", "1984",                       "George Orwell",         "9780451524935"),
            ("B003", "To Kill a Mockingbird",      "Harper Lee",            "9780446310789"),
            ("B004", "Pride and Prejudice",        "Jane Austen",           "9780141439518"),
            ("B005", "The Catcher in the Rye",     "J.D. Salinger",         "9780316769488"),
            ("B006", "Harry Potter and the Sorcerer's Stone", "J.K. Rowling", "9780747532699"),
            ("B007", "The Hobbit",                 "J.R.R. Tolkien",        "9780547928227"),
            ("B008", "The Alchemist",              "Paulo Coelho",          "9780062315007"),
        ]

        for bid, title, author, isbn in sample_data:
            success, _ = add_book(bid, title, author, isbn)
            if success:
                sample_books_added += 1

    if len(members) == 0:
        sample_members = [
            ("M001", "Nipuna Perera"),
            ("M002", "Kavindu Silva"),
            ("M003", "Amaya Fernando"),
            ("M004", "Tharindu Jayasinghe"),
        ]

        for mid, name in sample_members:
            register_member_if_not_exists(mid, name)
            sample_members_added += 1

        if "B001" in books and books["B001"]["status"] == "Available":
            mark_as_issued("B001", "M001")
            add_to_borrowed("M001", "B001")
            record_transaction("M001", "The Great Gatsby", "Issue")
            sample_issues += 1

        if "B003" in books and books["B003"]["status"] == "Available":
            mark_as_issued("B003", "M001")
            add_to_borrowed("M001", "B003")
            record_transaction("M001", "To Kill a Mockingbird", "Issue")
            sample_issues += 1

        if "B006" in books and books["B006"]["status"] == "Available":
            mark_as_issued("B006", "M002")
            add_to_borrowed("M002", "B006")
            record_transaction("M002", "Harry Potter and the Sorcerer's Stone", "Issue")
            sample_issues += 1

    if sample_books_added > 0 or sample_members_added > 0 or sample_issues > 0:
        print("\n" + "═" * 50)
        print(" Sample data loaded successfully!")
        print(f"   • Books added   : {sample_books_added}")
        print(f"   • Members added : {sample_members_added}")
        print(f"   • Books issued  : {sample_issues}")
        print("═" * 50 + "\n")
    else:
        print("\nSample data already exists (or partially loaded).\n")


def main():
    print("=" * 60)
    print("            --LIBRARY MANAGEMENT SYSTEM --")
    print("               Student: ENG-25-02-0230")
    print("=" * 60)

    if not librarian_login():
        print("\nProgram terminated.")
        return

    while True:
        print("\n" + "═" * 50)
        print("0. Load Sample Data (books & members)")
        print("1. Add New Book")
        print("2. Search Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. View Currently Issued Books")
        print("6. View Transaction History (Member)")
        print("7. Exit")
        print("═" * 50)

        choice = get_choice("Enter choice (0-7): ", 0, 7)

        if choice == 0:
            load_sample_data()

        elif choice == 1:
            book_id = validate_non_empty("Enter Book ID     : ")
            title   = validate_non_empty("Enter Title       : ")
            author  = validate_non_empty("Enter Author      : ")
            isbn    = validate_non_empty("Enter ISBN (10/13): ")
            success, msg = add_book(book_id, title, author, isbn)
            print(f"{'correct' if success else 'wrong'} {msg}")

        elif choice == 2:
            print("\nSearch by:")
            print("  1. Title")
            print("  2. Author")
            print("  3. ISBN")
            sc = get_choice("Option (1-3): ", 1, 3)
            crit = ["title", "author", "isbn"][sc-1]
            val = validate_non_empty(f"Enter {crit.capitalize()}: ")
            results = search_books(crit, val)
            if results:
                print(f"\n Found {len(results)} matching book(s)\n")
                for bid, det in results:
                    display_book(bid, det)
            else:
                print(" No matching books found.")

        elif choice == 3:  
            book_id = validate_non_empty("Book ID to issue: ")
            avail, book = is_book_available(book_id)
            if not avail:
                print("Book not available or does not exist.")
                continue
            mem_id   = validate_non_empty("Member ID       : ")
            mem_name = validate_non_empty("Member Name     : ")
            register_member_if_not_exists(mem_id, mem_name)
            if check_if_borrowed(mem_id, book_id):
                print(" Member already has this book.")
                continue
            if mark_as_issued(book_id, mem_id):
                add_to_borrowed(mem_id, book_id)
                record_transaction(mem_id, book["title"], "Issue")
                print(f"'{book['title']}' issued to {mem_name} ({mem_id})")

        elif choice == 4: 
            book_id = validate_non_empty("Book ID to return: ")
            issued_to = get_issued_to(book_id)
            if not issued_to:
                print(" This book is not currently issued.")
                continue
            book_details = get_book_details(book_id)
            mem_name = get_member_name(issued_to)
            if mark_as_available(book_id):
                remove_from_borrowed(issued_to, book_id)
                record_transaction(issued_to, book_details["title"], "Return")
                print(f" '{book_details['title']}' returned by {mem_name} ({issued_to})")

        elif choice == 5:
            issued = view_issued_books()
            if issued:
                print("\n" + "═" * 50)
                print("  CURRENTLY ISSUED BOOKS")
                print("═" * 50)
                for bid, info in issued:
                    mname = get_member_name(info["issued_to"]) or "Unknown"
                    print(f"  {bid} | {info['title'][:40]:<40} | Issued to: {mname} ({info['issued_to']})")
                print("═" * 50)
            else:
                print("No books are currently issued.")

        elif choice == 6:
            mem_id = validate_non_empty("Enter Member ID to view history: ")
            trans = view_member_transactions(mem_id)
            if trans:
                print(f"\n" + "═" * 50)
                print(f"  Last transactions for member {mem_id}")
                print("═" * 50)
                for t in reversed(trans):
                    print(f"  {t['date']} | {t['member_name'][:20]:<20} | {t['book_title'][:35]:<35} | {t['action']}")
                print("═" * 50)
            else:
                print("No transactions found (or member does not exist).")

        elif choice == 7:
            print("\nThank you for using the Library System! ")
            print("Goodbye.\n")
            break


if __name__ == "__main__":
    main()
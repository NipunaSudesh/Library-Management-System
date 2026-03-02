
LIBRARIAN_ID = "kalpa"
PASSWORD = "1234"

def librarian_login() -> bool:
    """Librarian login with maximum 3 attempts."""
    attempts = 0
    print("\n Librarian Login")
    
    while attempts < 3:
        entered_id = input("Enter Librarian ID: ").strip()
        entered_pass = input("Enter Password: ").strip()

        if entered_id == LIBRARIAN_ID and entered_pass == PASSWORD:
            print(" Login Successful! Welcome to the Library System.")
            return True

        attempts += 1
        print(f" Invalid credentials. {3 - attempts} attempt(s) left.")

    print(" Account locked after 3 failed attempts.")
    return False
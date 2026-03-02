
import datetime


def is_valid_isbn(isbn: str) -> bool:
    """Validate ISBN - must be exactly 10 or 13 digits."""
    return bool(isbn) and isbn.isdigit() and len(isbn) in (10, 13)


def get_current_date() -> str:
    """Return current date as YYYY-MM-DD."""
    return datetime.datetime.now().strftime("%Y-%m-%d")


def get_choice(prompt: str, min_val: int = 1, max_val: int = 7) -> int:
    """Get validated menu choice."""
    while True:
        try:
            choice = int(input(prompt).strip())
            if min_val <= choice <= max_val:
                return choice
            print(f"Please enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("Invalid! Please enter a number.")


def validate_non_empty(prompt: str) -> str:
    """Get non-empty string input with validation."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty!")
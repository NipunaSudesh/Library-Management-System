
from utils_eng_25_02_0230 import get_current_date

members = {
    "M001": {
        "name": "Nipuna Perera",
        "borrowed": ["B001", "B003"],
        "transactions": [
            {"date": "2026-02-15", "book_title": "The Great Gatsby", "member_name": "Nipuna Perera", "action": "Issue"},
            {"date": "2026-02-20", "book_title": "To Kill a Mockingbird", "member_name": "Nipuna Perera", "action": "Issue"}
        ]
    },
    "M002": {
        "name": "Kavindu Silva",
        "borrowed": ["B006"],
        "transactions": [
            {"date": "2026-03-01", "book_title": "Harry Potter and the Philosopher's Stone", "member_name": "Kavindu Silva", "action": "Issue"}
        ]
    },
    "M003": {
        "name": "Amaya Fernando",
        "borrowed": [],
        "transactions": []
    }
}


def register_member_if_not_exists(member_id: str, name: str):
    if member_id not in members:
        members[member_id] = {
            "name": name,
            "borrowed": [],
            "transactions": []
        }
    return members[member_id]


def record_transaction(member_id: str, book_title: str, action: str):
    if member_id in members:
        member_name = members[member_id]["name"]
        trans = members[member_id]["transactions"]
        trans.append({
            "date": get_current_date(),
            "book_title": book_title,
            "member_name": member_name,
            "action": action
        })
        if len(trans) > 5:
            members[member_id]["transactions"] = trans[-5:]


def add_to_borrowed(member_id: str, book_id: str) -> bool:
    if member_id in members and book_id not in members[member_id]["borrowed"]:
        members[member_id]["borrowed"].append(book_id)
        return True
    return False


def remove_from_borrowed(member_id: str, book_id: str) -> bool:
    if member_id in members and book_id in members[member_id]["borrowed"]:
        members[member_id]["borrowed"].remove(book_id)
        return True
    return False


def check_if_borrowed(member_id: str, book_id: str) -> bool:
    if member_id in members:
        return book_id in members[member_id]["borrowed"]
    return False


def get_member_name(member_id: str):
    return members[member_id]["name"] if member_id in members else None


def view_member_transactions(member_id: str):
    return members[member_id]["transactions"] if member_id in members else []
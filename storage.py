import json
from models import Book

def load_books(filename="books.json"):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
            # Превращаем словари в объекты Book
            return [Book(**item) for item in data]
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_books(books, filename="books.json"):
    with open(filename, "w", encoding="utf-8") as f:
        # Превращаем объекты Book в словари
        data = [book.__dict__ for book in books]
        json.dump(data, f, ensure_ascii=False, indent=2)
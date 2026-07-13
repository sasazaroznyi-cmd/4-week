import json
import os
from models import Book
from validators import is_valid_book_dict

def load_books(filename: str = "books.json") -> list[Book]:
    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list):
            raise ValueError("Данные в файле не являются списком")
        books = []
        for item in data:
            if not is_valid_book_dict(item):
                continue
            try:
                books.append(Book(**item))
            except ValueError:
                continue
        return books
    except (FileNotFoundError, json.JSONDecodeError, ValueError) as e:
        try:
            if os.path.exists(filename):
                backup_name = filename + ".broken"
                os.rename(filename, backup_name)
                print(f"Обнаружен повреждённый файл {filename}, он переименован в {backup_name}")
        except Exception:
            pass
        return []

def save_books(books: list[Book], filename: str = "books.json") -> None:
    if os.path.exists(filename):
        try:
            backup_name = filename + ".backup"
            os.rename(filename, backup_name)
        except Exception:
            pass
    with open(filename, "w", encoding="utf-8") as f:
        data = [book.__dict__ for book in books]
        json.dump(data, f, ensure_ascii=False, indent=2)
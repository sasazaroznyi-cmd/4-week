from typing import Optional, List, Dict
from models import Book
from validators import validate_status

class LibraryService:
    def __init__(self, books: Optional[List[Book]] = None):
        self._books = books if books is not None else []

    def add_book(self, title: str, author: str, year: int, genre: str, status: str = "planned") -> Book:
        if not self._books:
            new_id = 1
        else:
            new_id = max(book.id for book in self._books) + 1
        new_book = Book(id=new_id, title=title, author=author, year=year, genre=genre, status=status)
        self._books.append(new_book)
        return new_book

    def find_book_by_id(self, book_id: int) -> Optional[Book]:
        for book in self._books:
            if book.id == book_id:
                return book
        return None

    def delete_book(self, book_id: int) -> bool:
        book = self.find_book_by_id(book_id)
        if book:
            self._books.remove(book)
            return True
        return False

    def search_books(self, keyword: str) -> List[Book]:
        keyword_lower = keyword.lower()
        return [
            book for book in self._books
            if keyword_lower in book.title.lower()
            or keyword_lower in book.author.lower()
            or keyword_lower in book.genre.lower()
        ]

    def change_status(self, book_id: int, new_status: str) -> bool:
        if not validate_status(new_status):
            return False
        book = self.find_book_by_id(book_id)
        if book:
            book.status = new_status
            return True
        return False

    def add_rating(self, book_id: int, rating: int) -> bool:
        if not (1 <= rating <= 5):
            return False
        book = self.find_book_by_id(book_id)
        if book:
            book.rating = rating
            return True
        return False

    def get_statistics(self) -> Dict:
        total = len(self._books)
        by_status = {}
        by_genre = {}
        for book in self._books:
            by_status[book.status] = by_status.get(book.status, 0) + 1
            by_genre[book.genre] = by_genre.get(book.genre, 0) + 1
        return {"total": total, "by_status": by_status, "by_genre": by_genre}

    def filter_by_status(self, status: str) -> List[Book]:
        return [book for book in self._books if book.status == status]

    def get_all_books(self) -> List[Book]:
        return self._books.copy()
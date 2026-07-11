from models import Book
from validators import validate_status

def add_book(books, title, author, year, genre, status="planned"):
    """Добавляет книгу с автоматически сгенерированным ID."""
    if not books:
        new_id = 1
    else:
        new_id = max(book.id for book in books) + 1
    new_book = Book(
        id=new_id,
        title=title,
        author=author,
        year=year,
        genre=genre,
        status=status
    )
    books.append(new_book)
    return books

def find_book_by_id(books, book_id):
    """Возвращает книгу по ID или None."""
    for book in books:
        if book.id == book_id:
            return book
    return None

def delete_book(books, book_id):
    """Удаляет книгу по ID, возвращает True/False."""
    book = find_book_by_id(books, book_id)
    if book:
        books.remove(book)
        return True
    return False

def search_books(books, keyword):
    """Ищет книги по title, author, genre (без учёта регистра)."""
    keyword_lower = keyword.lower()
    return [
        book for book in books
        if keyword_lower in book.title.lower()
        or keyword_lower in book.author.lower()
        or keyword_lower in book.genre.lower()
    ]

def change_status(books, book_id, new_status):
    """
    Меняет статус книги, если он допустим.
    Возвращает True при успехе, False если статус недопустим или книга не найдена.
    """
    if not validate_status(new_status):  # импортируем валидатор
        return False
    book = find_book_by_id(books, book_id)
    if book:
        book.status = new_status
        return True
    return False

def add_rating(books, book_id, rating):
    """
    Устанавливает оценку книге (1-5).
    Возвращает True при успехе, False если оценка невалидна или книга не найдена.
    """
    if not (1 <= rating <= 5):
        return False
    book = find_book_by_id(books, book_id)
    if book:
        book.rating = rating
        return True
    return False

def get_statistics(books):
    """
    Возвращает словарь со статистикой:
        - total: общее количество
        - by_status: {status: count}
        - by_genre: {genre: count}
    """
    total = len(books)
    by_status = {}
    by_genre = {}
    for book in books:
        by_status[book.status] = by_status.get(book.status, 0) + 1
        by_genre[book.genre] = by_genre.get(book.genre, 0) + 1
    return {"total": total, "by_status": by_status, "by_genre": by_genre}
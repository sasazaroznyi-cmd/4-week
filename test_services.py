import services
from models import Book
from validators import validate_status

def test_add_book():
    books = []
    services.add_book(books, "1984", "George Orwell", 1949, "dystopian", "planned")
    assert len(books) == 1
    assert books[0].title == "1984"
    assert books[0].author == "George Orwell"
    assert books[0].year == 1949
    assert books[0].genre == "dystopian"
    assert books[0].status == "planned"
    assert books[0].rating is None

def test_find_book_by_id():
    books = [
        Book(id=1, title="1984", author="Orwell", year=1949, genre="dystopian"),
        Book(id=2, title="Master", author="Bulgakov", year=1967, genre="fiction")
    ]
    found = services.find_book_by_id(books, 2)
    assert found is not None
    assert found.title == "Master"
    not_found = services.find_book_by_id(books, 99)
    assert not_found is None

def test_change_status():
    books = [Book(id=1, title="1984", author="Orwell", year=1949, genre="dystopian", status="planned")]
    # допустимый статус
    res = services.change_status(books, 1, "reading")
    assert res is True
    assert books[0].status == "reading"
    # недопустимый статус
    res2 = services.change_status(books, 1, "invalid")
    assert res2 is False
    assert books[0].status == "reading"  # не изменился

def test_add_rating():
    books = [Book(id=1, title="1984", author="Orwell", year=1949, genre="dystopian")]
    res = services.add_rating(books, 1, 5)
    assert res is True
    assert books[0].rating == 5
    res2 = services.add_rating(books, 1, 6)
    assert res2 is False
    assert books[0].rating == 5  # не изменился

def test_search_books():
    books = [
        Book(id=1, title="1984", author="George Orwell", year=1949, genre="dystopian"),
        Book(id=2, title="Мастер и Маргарита", author="Михаил Булгаков", year=1967, genre="fiction")
    ]
    found = services.search_books(books, "орвелл")
    assert len(found) == 1
    assert found[0].title == "1984"

def test_get_statistics():
    books = [
        Book(id=1, title="A", author="a", year=2000, genre="g1", status="read"),
        Book(id=2, title="B", author="b", year=2001, genre="g2", status="planned"),
        Book(id=3, title="C", author="c", year=2002, genre="g1", status="read"),
        Book(id=4, title="D", author="d", year=2003, genre="g3", status="dropped")
    ]
    stats = services.get_statistics(books)
    assert stats["total"] == 4
    assert stats["by_status"]["read"] == 2
    assert stats["by_status"]["planned"] == 1
    assert stats["by_status"]["dropped"] == 1
    assert stats["by_genre"]["g1"] == 2
    assert stats["by_genre"]["g2"] == 1
    assert stats["by_genre"]["g3"] == 1

def run_tests():
    test_add_book()
    test_find_book_by_id()
    test_change_status()
    test_add_rating()
    test_search_books()
    test_get_statistics()
    print("✅ Все тесты пройдены!")

if __name__ == "__main__":
    run_tests()
import storage
import validators
from services import LibraryService

def show_menu() -> str:
    print("\n=== Книжный трекер ===")
    print("1. Показать все книги")
    print("2. Добавить книгу")
    print("3. Найти книгу")
    print("4. Изменить статус книги")
    print("5. Удалить книгу")
    print("6. Поставить оценку")
    print("7. Статистика")
    print("8. Показать книги по статусу")
    print("9. Выход")
    return input("Выберите действие: ")

def display_books(books, title: str = "Все книги") -> None:
    if not books:
        print("Нет книг.")
        return
    print(f"\n--- {title} ---")
    icons = {"planned": "📖", "reading": "📘", "read": "✅", "dropped": "❌"}
    for book in books:
        icon = icons.get(book.status, "📖")
        rating_str = f"⭐ {book.rating}" if book.rating else "нет оценки"
        print(f"{book.id:3}. {icon} {book.title} ({book.author}, {book.year}, {book.genre}) — {book.status}, {rating_str}")

def main() -> None:
    loaded_books = storage.load_books()
    service = LibraryService(loaded_books)

    while True:
        choice = show_menu()
        if choice == "1":
            display_books(service.get_all_books(), "Все книги")
        elif choice == "2":
            title = input("Название: ").strip()
            if not validators.validate_title(title):
                print("Некорректное название.")
                continue
            author = input("Автор: ").strip()
            if not validators.validate_author(author):
                print("Некорректный автор.")
                continue
            year_str = input("Год: ").strip()
            if not validators.validate_year(year_str):
                print("Некорректный год.")
                continue
            year = int(year_str)
            genre = input("Жанр: ").strip()
            if not validators.validate_genre(genre):
                print("Некорректный жанр.")
                continue
            status = input("Статус (planned/reading/read/dropped): ").strip().lower()
            if not validators.validate_status(status):
                status = "planned"
                print("Статус не распознан, установлен 'planned'.")
            service.add_book(title, author, year, genre, status)
            storage.save_books(service.get_all_books())
            print("Книга добавлена.")
        elif choice == "3":
            keyword = input("Ключевое слово для поиска: ").strip()
            if keyword:
                found = service.search_books(keyword)
                display_books(found, f"Результаты поиска по '{keyword}'")
            else:
                print("Введите слово для поиска.")
        elif choice == "4":
            try:
                book_id = int(input("ID книги: "))
                new_status = input("Новый статус (planned/reading/read/dropped): ").strip().lower()
                if not validators.validate_status(new_status):
                    print("Недопустимый статус.")
                    continue
                if service.change_status(book_id, new_status):
                    storage.save_books(service.get_all_books())
                    print("Статус обновлён.")
                else:
                    print("Книга с таким ID не найдена.")
            except ValueError:
                print("Введите число.")
        elif choice == "5":
            try:
                book_id = int(input("ID книги: "))
                if service.delete_book(book_id):
                    storage.save_books(service.get_all_books())
                    print("Книга удалена.")
                else:
                    print("ID не найден.")
            except ValueError:
                print("Введите число.")
        elif choice == "6":
            try:
                book_id = int(input("ID книги: "))
                rating = int(input("Оценка (1-5): "))
                if not validators.validate_rating(rating):
                    print("Некорректная оценка (должна быть 1-5).")
                    continue
                if service.add_rating(book_id, rating):
                    storage.save_books(service.get_all_books())
                    print("Оценка сохранена.")
                else:
                    print("Книга с таким ID не найдена.")
            except ValueError:
                print("Введите числа.")
        elif choice == "7":
            stats = service.get_statistics()
            print(f"\n--- Статистика ---")
            print(f"Всего книг: {stats['total']}")
            print("По статусам:")
            for status, count in stats["by_status"].items():
                print(f"  {status}: {count}")
            print("По жанрам:")
            for genre, count in stats["by_genre"].items():
                print(f"  {genre}: {count}")
        elif choice == "8":
            status = input("Статус (planned/reading/read/dropped): ").strip().lower()
            if not validators.validate_status(status):
                print("Недопустимый статус.")
                continue
            filtered = service.filter_by_status(status)
            display_books(filtered, f"Книги со статусом '{status}'")
        elif choice == "9":
            storage.save_books(service.get_all_books())
            print("Данные сохранены. До свидания!")
            break
        else:
            print("Неверный ввод, попробуйте снова.")

if __name__ == "__main__":
    main()
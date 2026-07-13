from dataclasses import dataclass
from typing import Optional

@dataclass
class Book:
    id: int
    title: str
    author: str
    year: int
    genre: str
    status: str = "planned"
    rating: Optional[int] = None

    def __post_init__(self):
        if not self.title or not self.title.strip():
            raise ValueError("Название не может быть пустым")
        if not self.author or not self.author.strip():
            raise ValueError("Автор не может быть пустым")
        if self.year <= 0:
            raise ValueError("Год должен быть положительным")
        if not self.genre or not self.genre.strip():
            raise ValueError("Жанр не может быть пустым")
        valid_statuses = {"planned", "reading", "read", "dropped"}
        if self.status not in valid_statuses:
            raise ValueError(f"Недопустимый статус: {self.status}")
        if self.rating is not None and not (1 <= self.rating <= 5):
            raise ValueError("Рейтинг должен быть от 1 до 5")
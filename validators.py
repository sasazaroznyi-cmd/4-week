def validate_title(title: str) -> bool:
    return isinstance(title, str) and title.strip() != ""

def validate_author(author: str) -> bool:
    return isinstance(author, str) and author.strip() != ""

def validate_year(year: str) -> bool:
    try:
        y = int(year)
        return y > 0
    except ValueError:
        return False

def validate_genre(genre: str) -> bool:
    return isinstance(genre, str) and genre.strip() != ""

def validate_status(status: str) -> bool:
    return status in ["planned", "reading", "read", "dropped"]

def validate_rating(rating: int) -> bool:
    return isinstance(rating, int) and 1 <= rating <= 5

def is_valid_book_dict(data: dict) -> bool:
    required = {"id", "title", "author", "year", "genre"}
    if not isinstance(data, dict):
        return False
    if not required.issubset(data.keys()):
        return False
    return True
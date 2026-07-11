def validate_title(title):
    return isinstance(title, str) and title.strip() != ""

def validate_author(author):
    return isinstance(author, str) and author.strip() != ""

def validate_year(year):
    try:
        y = int(year)
        return y > 0
    except ValueError:
        return False

def validate_genre(genre):
    return isinstance(genre, str) and genre.strip() != ""

def validate_status(status):
    return status in ["planned", "reading", "read", "dropped"]

def validate_rating(rating):
    try:
        r = int(rating)
        return 1 <= r <= 5
    except ValueError:
        return False
from dataclasses import dataclass
from typing import Optional

@dataclass
class Book:
    id: int
    title: str
    author: str
    year: int
    genre: str
    status: str = "planned"   # planned / reading / read / dropped
    rating: Optional[int] = None   # 1-5, опционально
from dataclasses import dataclass
from typing import Optional

@dataclass
class Note:
    id: Optional[int]
    title: str
    content: str
    category_id: Optional[int] = None

@dataclass
class Category:
    id: Optional[int]
    name: str

@dataclass
class Tag:
    id: Optional[int]
    name: str
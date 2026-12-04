from abc import ABC, abstractclassmethod
from typing import Protocol, Self

class Comparable(Protocol):
    def __lt__(self, outher: Self, /) -> bool: ...

class Sorter(ABC):
    @abstractclassmethod
    def sort[T: Comparable](self, items: list[T], reverse: bool = False) -> list[T]: ...
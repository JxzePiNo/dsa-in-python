from abc import ABC, abstractclassmethod
from typing import Protocol, Self

class Comparable(Protocol):
    def __lt__(self, outher: Self, /) -> bool: ...

class BaseSorter[T](ABC):
    @abstractclassmethod
    def sort(self, items: list[T], reverse: bool = False) -> list[T]: ...

class Sorter[T: Comparable](BaseSorter[T], ABC):
    pass

class SorterInteger(BaseSorter[int], ABC):
    pass
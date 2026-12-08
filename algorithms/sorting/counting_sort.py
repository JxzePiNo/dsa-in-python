def sort(self, items: list[int], reverse: bool = False) -> list[int]:
    min_item = min(items)
    max_item = max(items)

    if min_item < 0 and max_item > 0:
        length = -min_item + max_item + 1
        zeroIndex = -min_item
    if min_item < 0 and max_item < 0:
        length = -min_item + -max_item + 1
        zeroIndex = -min_item
    if min_item > 0 and max_item > 0:
        length = min_item + max_item + 1
        zeroIndex = min_item

    result: items[T] = [0] * length



    return result

from .base import Sorter, Comparable
class CountingSort(Sorter):
    pass
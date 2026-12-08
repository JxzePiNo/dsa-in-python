from .base import Sorter, Comparable

class MergeSort(Sorter):
    def sort[T: Comparable](self, items: list[T], reverse: bool = False) -> list[T]:
        if len(items) == 0: return items

        return self._divide(items, 0, len(items) - 1, reverse)

    def _divide[T: Comparable](self, items: list[T], start: int, end: int, reverse: bool) -> list[T]:
        if start == end: return [items[start]]

        mid = (start + end) // 2
        left = self._divide(items, start, mid, reverse)
        right = self._divide(items, mid + 1, end, reverse)

        return self._merge(left,right, reverse)

    def _merge[T: Comparable](self, left: list[T], right: list[T], reverse: bool) -> list[T]:
        result: list[T] = []
        i = 0
        j = 0
        while i < len(left) and j < len(right):
            if (not reverse and left[i] < right[j]) or (reverse and left[i] > right[j]):
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        for z in range(i, len(left)):
            result.append(left[z])

        for z in range(j, len(right)):
            result.append(right[z])

        return result
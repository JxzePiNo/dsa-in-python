from .base import Sorter,Comparable

class SelectionSort(Sorter):
    def sort[T: Comparable](self, items: list[T], reverse: bool = False) -> list[T]:
        for i in range(0, len(items)-1):
            min = items[i]
            minIndex = i
            for j in range(i+1, len(items)):
                if (reverse and items[j] > min) or (not reverse and items[j] < min):
                    min = items[j]
                    minIndex = j
            temp = items[i]
            items[i] = min
            items[minIndex] = temp
        return items
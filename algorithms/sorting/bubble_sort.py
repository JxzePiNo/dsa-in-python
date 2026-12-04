from .base import Comparable, Sorter

class BubbleSort(Sorter):
    def sort[T: Comparable](self, items: list[T], reverse: bool = False) -> list[T]:
        isChanged = False
        for i in range(0, len(items) - 1):
            for j in range(i+1, len(items)):
                if (reverse and items[i] < items[j]) or (not reverse and items[i] > items[j]):
                    temp = items[i]
                    items[i] = items[j]
                    items[j] = temp

                    isChanged = True
                
            if isChanged == True:
                isChanged = False
            else:
                break
        return items
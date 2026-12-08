import unittest
from algorithms.sorting import Sorter
from algorithms.sorting import BubbleSort
from algorithms.sorting import SelectionSort
from algorithms.sorting import MergeSort

class TestBubbleSort(unittest.TestCase):
    def setUp(self) -> None:
        self.items = [3, 1, 7, 2, 6, 4, 5]
        self.sorter: Sorter = BubbleSort()

    def testBubbleSortAscendent(self) -> None:
        result = self.sorter.sort(self.items)
        self.assertEqual(result, [1,2,3,4,5,6,7])

    def testBubbleSortDescendent(self) -> None:
        result = self.sorter.sort(self.items, reverse=True)
        self.assertEqual(result, [7,6,5,4,3,2,1])

class TestSelectionSort(unittest.TestCase):
    def setUp(self) -> None:
        self.items = [3, 1, 7, 2, 6, 4, 5]
        self.sorter: Sorter = SelectionSort()

    def testSelectionSortAscendent(self) -> None:
        result = self.sorter.sort(self.items)
        self.assertEqual(result, [1,2,3,4,5,6,7])

    def testSelectionSortDescendent(self) -> None:
        result = self.sorter.sort(self.items, reverse=True)
        self.assertEqual(result, [7,6,5,4,3,2,1])

class TestMergeSort(unittest.TestCase):
    def setUp(self) -> None:
        self.items = [3, 1, 7, 2, 6, 4, 5]
        self.sorter: Sorter = MergeSort()

    def testMergeSortAscendent(self) -> None:
        result = self.sorter.sort(self.items)
        self.assertEqual(result, [1,2,3,4,5,6,7])

    def testMergeSortDescendent(self) -> None:
        result = self.sorter.sort(self.items, reverse=True)
        self.assertEqual(result, [7,6,5,4,3,2,1])

if __name__ == "__main__":
    unittest.main()
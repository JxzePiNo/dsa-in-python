import unittest
from algorithms.sorting import BubbleSort, Sorter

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

if __name__ == "__main__":
    unittest.main()
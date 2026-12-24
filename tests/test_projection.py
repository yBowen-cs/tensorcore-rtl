import unittest
from demo import matmul


class ProjectionTest(unittest.TestCase):
    def test_rectangular(self):
        self.assertEqual(matmul([[2, -1, 3], [1, 0, -2]], [[1, -2], [3, 1], [2, 0]]),
                         [[5, -5], [-3, -2]])

    def test_wide_sum(self):
        self.assertEqual(matmul([[-128, -128]], [[-128], [-128]]), [[32768]])

    def test_reject_bad_operands(self):
        for a in ([], [[]], [[1], [1, 2]], [[128]], [[-129]], [[1.5]], [[1, 2]]):
            with self.subTest(a=a), self.assertRaises(ValueError):
                matmul(a, [[1]])

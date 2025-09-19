import unittest
from app.utils.check_data import check_total_cost

class TestCheckTotalCost(unittest.TestCase):


    def test_small_order(self):
        self.assertEqual(check_total_cost(50), 50 * 10)

    def test_medium_order(self):
        self.assertEqual(check_total_cost(150), 150 * 9)

    def test_large_order(self):
        self.assertEqual(check_total_cost(250), 250 * 8)

    def test_very_large_order(self):
        self.assertEqual(check_total_cost(400), 400 * 7)


    def test_boundary_100(self):
        self.assertEqual(check_total_cost(100), 100 * 10)

    def test_boundary_101(self):
        self.assertEqual(check_total_cost(101), 101 * 9)

    def test_boundary_200(self):
        self.assertEqual(check_total_cost(200), 200 * 9)

    def test_boundary_201(self):
        self.assertEqual(check_total_cost(201), 201 * 8)

    def test_boundary_300(self):
        self.assertEqual(check_total_cost(300), 300 * 8)

    def test_boundary_301(self):
        self.assertEqual(check_total_cost(301), 301 * 7)


    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            check_total_cost(0)


if __name__ == "__main__":
    unittest.main()



    # python -m unittest tests/test_check_data.py -v
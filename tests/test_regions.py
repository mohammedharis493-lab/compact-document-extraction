import unittest
from regions import TextRegion, validated_reading_order, low_confidence


class RegionTests(unittest.TestCase):
    def test_page_order_and_confidence(self):
        a = TextRegion(2, 0, 10, 20, 30, "Later", .99)
        b = TextRegion(1, 0, 1, 20, 3, "Earlier", .50)
        self.assertEqual(validated_reading_order([a, b]), (b, a))
        self.assertEqual(low_confidence([a, b]), (b,))

    def test_invalid_geometry_rejected(self):
        with self.assertRaises(ValueError):
            validated_reading_order([TextRegion(1, 10, 2, 2, 5, "", .2)])


if __name__ == "__main__":
    unittest.main()

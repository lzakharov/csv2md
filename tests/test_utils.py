from unittest import TestCase

from csv2md.utils import column_letter


class TestUtils(TestCase):
    def test_column_letter(self):
        self.assertEqual(column_letter(0), "a")
        self.assertEqual(column_letter(4), "e")
        self.assertEqual(column_letter(25), "z")
        self.assertEqual(column_letter(26), "aa")
        self.assertEqual(column_letter(27), "ab")
        self.assertEqual(column_letter(30), "ae")
        self.assertEqual(column_letter(51), "az")
        self.assertEqual(column_letter(52), "ba")
        self.assertEqual(column_letter(701), "zz")
        self.assertEqual(column_letter(702), "aaa")
        self.assertEqual(column_letter(16383), "xfd")

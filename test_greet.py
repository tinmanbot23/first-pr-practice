import unittest

from greet import greet


class TestGreet(unittest.TestCase):
    def test_greets_by_name(self):
        self.assertEqual(greet("Trevor"), "Hello, Trevor!")

    def test_greets_stranger_when_name_is_empty(self):
        self.assertEqual(greet(""), "Hello, stranger!")


if __name__ == "__main__":
    unittest.main()

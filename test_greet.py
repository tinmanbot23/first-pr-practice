import unittest

from greet import greet, shout


class TestGreet(unittest.TestCase):
    def test_greets_by_name(self):
        self.assertEqual(greet("Trevor"), "Hello, Trevor!")

    def test_greets_stranger_when_name_is_empty(self):
        self.assertEqual(greet(""), "Hello, stranger!")

    def test_shout_uppercases_greeting(self):
        self.assertEqual(shout("Trevor"), "HELLO, TREVOR!")

    def test_shout_uppercases_stranger_greeting(self):
        self.assertEqual(shout(""), "HELLO, STRANGER!")


if __name__ == "__main__":
    unittest.main()

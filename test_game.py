import unittest

from game import check_guess


class CheckGuessTest(unittest.TestCase):
    def test_guess_is_too_small(self):
        self.assertEqual(check_guess(50, 10), "Моё число больше")

    def test_guess_is_too_big(self):
        self.assertEqual(check_guess(50, 90), "Моё число меньше")

    def test_guess_is_right(self):
        self.assertEqual(check_guess(50, 50), "Угадали!")


if __name__ == "__main__":
    unittest.main()

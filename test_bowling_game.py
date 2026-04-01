import unittest
from bowling_game import BowlingGame


class TestBowlingGame(unittest.TestCase):

    def roll_many(self, game, rolls):
        for pins in rolls:
            game.roll(pins)

    def test_gutter_game(self):
        game = BowlingGame()
        self.roll_many(game, [0] * 20)
        self.assertEqual(game.score(), 0)

    def test_all_ones(self):
        game = BowlingGame()
        self.roll_many(game, [1] * 20)
        self.assertEqual(game.score(), 20)

    def test_one_spare(self):
        game = BowlingGame()
        self.roll_many(game, [5, 5, 3] + [0] * 17)
        self.assertEqual(game.score(), 16)

    def test_one_strike(self):
        game = BowlingGame()
        self.roll_many(game, [10, 3, 4] + [0] * 16)
        self.assertEqual(game.score(), 24)

    def test_perfect_game(self):
        game = BowlingGame()
        self.roll_many(game, [10] * 12)
        self.assertEqual(game.score(), 300)

    def test_all_spares(self):
        game = BowlingGame()
        self.roll_many(game, [5] * 21)
        self.assertEqual(game.score(), 150)

    def test_regular_game(self):
        game = BowlingGame()
        rolls = [3, 4, 2, 5, 1, 6, 4, 2, 8, 1, 7, 1, 5, 3, 2, 3, 4, 3, 2, 6]
        self.roll_many(game, rolls)
        self.assertEqual(game.score(), 72)

    def test_example_game(self):
        game = BowlingGame()
        rolls = [10, 3, 6, 5, 5, 8, 1, 10, 10, 10, 9, 0, 7, 3, 10, 10, 8]
        self.roll_many(game, rolls)
        self.assertEqual(game.score(), 190)

    def test_invalid_negative_pins(self):
        game = BowlingGame()
        with self.assertRaises(ValueError):
            game.roll(-1)

    def test_invalid_more_than_ten_pins(self):
        game = BowlingGame()
        with self.assertRaises(ValueError):
            game.roll(11)

    def test_invalid_frame_total_more_than_ten(self):
        game = BowlingGame()
        game.roll(6)
        with self.assertRaises(ValueError):
            game.roll(5)


if __name__ == "__main__":
    unittest.main()
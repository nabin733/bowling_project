from bowling_game import BowlingGame


def print_game_results(game_name, rolls, expected_score, actual_score):
    print(f"\n{game_name}:")
    print(f"Rolls: {rolls}")
    print(f"Expected score: {expected_score}")
    print(f"Actual score: {actual_score}")
    print(f"Correct: {expected_score == actual_score}")


def example_game():
    game = BowlingGame()
    rolls = [10, 3, 6, 5, 5, 8, 1, 10, 10, 10, 9, 0, 7, 3, 10, 10, 8]

    for pins in rolls:
        game.roll(pins)

    actual_score = game.score()
    expected_score = 190
    print_game_results("Example Game", rolls, expected_score, actual_score)


def perfect_game():
    game = BowlingGame()
    rolls = [10] * 12

    for pins in rolls:
        game.roll(pins)

    actual_score = game.score()
    expected_score = 300
    print_game_results("Perfect Game", rolls, expected_score, actual_score)


def all_spares():
    game = BowlingGame()
    rolls = [5] * 21

    for pins in rolls:
        game.roll(pins)

    actual_score = game.score()
    expected_score = 150
    print_game_results("All Spares", rolls, expected_score, actual_score)


def gutter_game():
    game = BowlingGame()
    rolls = [0] * 20

    for pins in rolls:
        game.roll(pins)

    actual_score = game.score()
    expected_score = 0
    print_game_results("Gutter Game", rolls, expected_score, actual_score)


def regular_game():
    game = BowlingGame()
    rolls = [3, 4, 2, 5, 1, 6, 4, 2, 8, 1, 7, 1, 5, 3, 2, 3, 4, 3, 2, 6]

    for pins in rolls:
        game.roll(pins)

    actual_score = game.score()
    expected_score = 72
    print_game_results("Regular Game", rolls, expected_score, actual_score)


def main():
    print("Bowling Game Examples")
    print("=====================")

    example_game()
    perfect_game()
    all_spares()
    gutter_game()
    regular_game()


if __name__ == "__main__":
    main()
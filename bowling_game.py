"""
Bowling game scoring program
"""


class BowlingGame:
    def __init__(self):
        self.rolls = []

    def roll(self, pins):
        if not isinstance(pins, int):
            raise ValueError("Pins must be an integer.")

        if pins < 0 or pins > 10:
            raise ValueError("Pins must be between 0 and 10.")

        if self._current_frame() < 10:
            if self._is_second_roll():
                first_roll = self.rolls[-1]
                if first_roll != 10 and first_roll + pins > 10:
                    raise ValueError("Frame score cannot be more than 10.")

        self.rolls.append(pins)

    def score(self):
        score = 0
        frame_index = 0

        for _ in range(10):
            if self._is_strike(frame_index):
                score += 10 + self._strike_bonus(frame_index)
                frame_index += 1
            elif self._is_spare(frame_index):
                score += 10 + self._spare_bonus(frame_index)
                frame_index += 2
            else:
                score += self.rolls[frame_index] + self.rolls[frame_index + 1]
                frame_index += 2

        return score

    def _is_strike(self, frame_index):
        return self.rolls[frame_index] == 10

    def _is_spare(self, frame_index):
        return self.rolls[frame_index] + self.rolls[frame_index + 1] == 10

    def _strike_bonus(self, frame_index):
        return self.rolls[frame_index + 1] + self.rolls[frame_index + 2]

    def _spare_bonus(self, frame_index):
        return self.rolls[frame_index + 2]

    def _current_frame(self):
        frame = 1
        i = 0

        while i < len(self.rolls) and frame <= 10:
            if self.rolls[i] == 10:
                i += 1
            else:
                i += 2
            frame += 1

        return frame - 1

    def _is_second_roll(self):
        frame = 1
        i = 0

        while i < len(self.rolls) and frame < 10:
            if self.rolls[i] == 10:
                i += 1
            else:
                if i == len(self.rolls) - 1:
                    return True
                i += 2
            frame += 1

        return False
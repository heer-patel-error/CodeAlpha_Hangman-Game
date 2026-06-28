# game.py

import random
from words import WORDS

difficulty_settings = {
    "Easy": {"lives": 10},
    "Medium": {"lives": 7},
    "Hard": {"lives": 5},
    "Expert": {"lives": 3}
}

class HangmanGame:
    def __init__(self, difficulty="Easy"):
        print("Selected Difficulty =", difficulty)
        self.category = random.choice(list(WORDS.keys()))
        self.word = random.choice(WORDS[self.category]).upper()
        self.guessed_letters = set()
        self.wrong_letters = set()
        self.max_attempts = difficulty_settings[difficulty]["lives"]

    def guess(self, letter):
        letter = letter.upper()

        if letter in self.word:
            self.guessed_letters.add(letter)
            return True

        self.wrong_letters.add(letter)
        return False

    def get_display_word(self):
        return " ".join(
            letter if letter in self.guessed_letters else "_"
            for letter in self.word
        )

    def is_won(self):
        return all(
            letter in self.guessed_letters
            for letter in self.word
        )

    def is_lost(self):
        return len(self.wrong_letters) >= self.max_attempts

    def attempts_left(self):
        return self.max_attempts - len(self.wrong_letters)
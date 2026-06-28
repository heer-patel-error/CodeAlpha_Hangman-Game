# score.py

class ScoreManager:

    def __init__(self):
        self.score = 0

    def correct_guess(self):
        self.score += 10

    def wrong_guess(self):
        self.score -= 2

    def bonus(self, lives):
        self.score += lives * 5

    def get_score(self):
        return self.score
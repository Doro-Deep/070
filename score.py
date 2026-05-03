import os
import config

class ScoreManager:
    def __init__(self):
        self.score = 0
        self.high_score = self._load_high_score()

    def _load_high_score(self):
        if not os.path.exists(config.HIGH_SCORE_FILE):
            return 0
        try:
            with open(config.HIGH_SCORE_FILE, "r", encoding="utf-8") as f:
                return int(f.read().strip())
        except (ValueError, IOError):
            return 0

    def _save_high_score(self):
        try:
            with open(config.HIGH_SCORE_FILE, "w", encoding="utf-8") as f:
                f.write(str(self.high_score))
        except IOError:
            pass

    def add_score(self, points):
        self.score += points

    def add_distance(self, distance):
        points = int(distance * 0.1)
        self.score += points

    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
            self._save_high_score()
        self.score = 0

    def get_score(self):
        return self.score

    def get_high_score(self):
        return max(self.high_score, self.score)

    def is_new_high_score(self):
        return self.score > self._load_high_score()

from utils.records import save_score, get_high_score

class GameState:
    def __init__(self):
        self.score = 0
        self.game_over = 0  # 0: игра идёт, -1: проиграл, 1: выиграл
        self.high_score = get_high_score()

    def add_score(self, value=1):
        self.score += value

    def end_game(self, result):  # -1 или 1
        self.game_over = result
        save_score(self.score)
        self.high_score = get_high_score()
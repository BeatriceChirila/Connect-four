from Services.entities import *

class GameRepository:
    def __init__(self):
        self.game_state = GameState()

    def get_game_state(self):
        return self.game_state

    def save_game_state(self, game_state):
        self.game_state = game_state
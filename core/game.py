import random
import asyncio

class RussianRoulette:
    def __init__(self):
        self.players = ["Иван", "Пётр"]
        self.current_player_idx = 0
        self.bullet_position = random.randint(1, 6)
        self.current_step = 1
        self.is_active = False

    def reset(self):
        self.bullet_position = random.randint(1, 6)
        self.current_step = 1
        self.current_player_idx = 0
        self.is_active = True

    def get_current_player(self):
        return self.players[self.current_player_idx]

    def switch_player(self):
        self.current_player_idx = 1 - self.current_player_idx

    def pull_trigger(self):
        if self.current_step == self.bullet_position:
            return True  # Бабах
        self.current_step += 1
        return False  # Выжил
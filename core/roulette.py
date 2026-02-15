import random

class RussianRouletteGame:
    def __init__(self):
        self.chambers = [0, 0, 0, 0, 0, 1]
        random.shuffle(self.chambers)
        self.current_index = 0
        self.is_active = True
        
        self.players = ["Игрок 1", "Игрок 2"]
        self.current_player_idx = 0

    def get_current_player(self):
        return self.players[self.current_player_idx]

    def switch_player(self):
        self.current_player_idx = 1 - self.current_player_idx

    def shoot(self):
        if self.current_index >= len(self.chambers):
            return "empty" 

        result = self.chambers[self.current_index]
        self.current_index += 1

        if result == 1:
            self.is_active = False
            return "boom"
        else:
            self.switch_player() 
            return "click"
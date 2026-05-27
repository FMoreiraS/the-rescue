from abc import ABC

class Character(ABC):

    def __init__(self, hp: int, atk: int, position: tuple,):
        self.hp = hp
        self.atk = atk
        self.position = position

    def move(self):
        pass

    def attack(self):
        pass
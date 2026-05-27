from abc import ABC

class Character(ABC):

    def __init__(self, position):
        self.position = position

    def move(self):
        pass

    def attack(self):
        pass
import Character

class Enemy(Character):

    def __init__(self, hp, atk, position):
        super().__init__(hp, atk)

    # todo: define how to make State Machine for enemies' behavior
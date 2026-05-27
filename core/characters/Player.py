import pygame
from core.util import Constants as consts
from core.characters import Character


class Player(Character):
    def __init__(self, position: pygame.Vector2):
        # surface is test-only
        self.surface = pygame.draw.rect(consts.SCREEN, "red", (position.x, position.y, 10, 30))
        self.position = position
        self.speed = consts.PLAYER_SPEED
        self.hp = consts.PLAYER_HP
        self.atk_damage = consts.PLAYER_ATK_DAMAGE
        self.atk_delay = consts.PLAYER_ATK_DELAY
        self.defending = False

    def move(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            if self.position.y > 0:
                # print("move up")
                print('player position:', self.position.xy)
                self.position.y -= self.speed * consts.DELTA_TIME
        if keys[pygame.K_s]:
            if self.position.y < consts.WIN_REAL_HEIGHT:
                # print("move down")
                print('player position:', self.position.xy)
                self.position.y += self.speed * consts.DELTA_TIME
        if keys[pygame.K_a]:
            if self.position.x > 0:
                # print("move left")
                print('player position:', self.position.xy)
                self.position.x -= self.speed * consts.DELTA_TIME
        if keys[pygame.K_d]:
            if self.position.x < consts.WIN_REAL_WIDTH:
                # print("move right")
                print('player position:', self.position.xy)
                self.position.x += self.speed * consts.DELTA_TIME
        pass

    def attack(self):
        pass
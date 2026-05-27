from abc import ABC

import pygame


class Character(ABC):

    def __init__(self, hp, speed, x, y, width, height):
        self.image = pygame.Surface(width, height)
        self.rect = self.image.get_rect()
        self.hp = hp
        self.speed = speed
        self.rect.topleft = (x, y)
        self.position = pygame.Vector2(x, y)

    def move(self):
        pass

    def draw(self, surface):
        surface.blit(self.image, self.rect)
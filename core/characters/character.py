from abc import ABC

import pygame


class Character(pygame.sprite.Sprite):

    def __init__(self, x, y, width, height, hp, speed):
        # It is needed to call Sprite's initializer when extending this class
        super().__init__()
        # Definition of surface and rectangle for positioning and collisions
        self.image = pygame.Surface(width, height)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

        # Position with Vector2 to better transitions using delta time
        self.position = pygame.Vector2(x, y)
        self.hp = hp
        self.speed = speed

    def move(self):
        pass

    def draw(self, surface):
        surface.blit(self.image, self.rect)
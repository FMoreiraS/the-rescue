import pygame

from core.characters.character import Character

class Enemy(Character):

    def __init__(self, x, y, hp):
        super().__init__(x, y, 15, 15, hp)
        self.image.fill("darkgreen")
        self.is_alive = True
        self.speed = 100

    def update(self, player, delta_time):
        if not self.is_alive: return

        player_center = player.get_center()

        # Using Pygame.math's powers to calculate a vector to determine position of
        # enemies in relation to the player
        enemy_center = pygame.Vector2(self.rect.center)  # or with centerx and centery
        enemy_to_player_vector = pygame.math.Vector2(
            player_center.x - enemy_center.x,
            player_center.y - enemy_center.y)

        # Defines basic approaching behavior
        if enemy_to_player_vector.length() > 12:
            direction = enemy_to_player_vector.normalize()
            self.position += direction * self.speed * delta_time

            self.rect.topleft = (self.position.x, self.position.y)

    def die(self):
        self.is_alive = False
        self.image.fill("darkred")
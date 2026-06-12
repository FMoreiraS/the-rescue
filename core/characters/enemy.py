import pygame

from core.characters.character import Character

class Enemy(Character):

    def __init__(self, x, y, hp):
        super().__init__(x, y, 15, 15, hp)
        self.image.fill("darkgreen")
        self.is_alive = True
        self.speed = 70
        self.is_chasing = False
        self.detection_radius = 200  # distance in pixels
        self.direction = pygame.Vector2(0, 0)

    def update(self, player, delta_time):
        if not self.is_alive: return

        player_center = player.get_center()

        # Using Pygame.math's powers to calculate a vector to determine position of
        # enemies in relation to the player
        enemy_center = pygame.Vector2(self.rect.center)  # or with centerx and centery

        # Definition of "idle" and "chase" states for enemies
        if not self.is_chasing:
            distance_to_player = enemy_center.distance_to(player_center)
            if distance_to_player <= self.detection_radius:
                self.is_chasing = True
                print("Soldier alarmed!")
                self.image.fill("green")

        if self.is_chasing:
            direction_vector = player_center - enemy_center
            if direction_vector.length() > 0:
                self.direction = direction_vector.normalize()
            else:
                self.direction = pygame.Vector2(0, 0)

        # enemy_to_player_vector = pygame.math.Vector2(
        #     player_center.x - enemy_center.x,
        #     player_center.y - enemy_center.y)
        #
        # # Defines basic approaching behavior
        # if enemy_to_player_vector.length() > 12:
        #     direction = enemy_to_player_vector.normalize()
        #     self.position += direction * self.speed * delta_time
        #
        #     self.rect.topleft = (self.position.x, self.position.y)

    def die(self):
        self.is_alive = False
        self.image.fill("darkred")
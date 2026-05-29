import pygame
import pygame.examples.go_over_there

from core.characters.enemy import Enemy


class Level:
    def __init__(self, level_number):
        self.clock = pygame.time.Clock().tick(60)
        self.level_number = level_number

        # Pygame allows grouping sprites. This makes easier to define 2 groups
        # of characters to render: active enemies and defeated enemies. The last
        # ones should help to create a "dark" ambience.
        self.active_enemies = pygame.sprite.Group()
        self.defeated_enemies = pygame.sprite.Group()
        self._load_level_data()


    def _load_level_data(self):
        if self.level_number == 1:
            self.active_enemies.add(Enemy(100, 100, 2, 2))
        elif self.level_number == 2:
            self.active_enemies.add(Enemy(100, 100, 3, 3))
            self.active_enemies.add(Enemy(100, 100, 3, 3))
        elif self.level_number == 3:
            # todo: define more about the boss
            pass

    def update(self, player, delta_time):
        for enemy in self.active_enemies:
            # Enemies receive information about the player to move properly
            enemy.update(player, delta_time)

            if enemy.hp < 0:
                enemy.die()

                self.active_enemies.remove(enemy)
                self.defeated_enemies.add(enemy)

    def draw(self, screen):
        # Draws first defeated enemies, as part of the scenario
        for corpse in self.defeated_enemies:
            corpse.draw(screen)

        # Living enemies are drawn after, overlaying the defeated enemies
        for corpse in self.defeated_enemies:
            corpse.draw(screen)
import pygame

from core.characters.enemy import Enemy


class Level:
    def __init__(self, level_number):
        self.clock = pygame.time.Clock().tick(60)
        self.level_number = level_number

        # Pygame allows grouping sprites. This makes easier to define 2 groups
        # of characters to render: active enemies and defeated enemies. The last
        # ones should help to create a "dark" ambience.
        self.active_enemies: pygame.sprite.Group[Enemy] = pygame.sprite.Group()
        self.defeated_enemies: pygame.sprite.Group[Enemy] = pygame.sprite.Group()

        # Definition of the walls for level 1
        CELL_SIZE = 80  # pixels; thinking in a 16:9 layout, that is, 16 80x80 blocks and the same for the height
        self.walls = [
            # These blocks follow a hand-drawn layout (Perhaps it should be in the repository)
            pygame.Rect(0 * CELL_SIZE, (8 + 1/2) * CELL_SIZE, 16 * CELL_SIZE, (CELL_SIZE/2)),  # 1
            pygame.Rect(0 * CELL_SIZE, (4 + 1/2) * CELL_SIZE, 2 * CELL_SIZE, (3 + 1/2) * CELL_SIZE),  # 2
            pygame.Rect(2 * CELL_SIZE, (4 + 1/2) * CELL_SIZE, 7 * CELL_SIZE, (CELL_SIZE/2)),  # 3
            pygame.Rect(9 * CELL_SIZE, 5 * CELL_SIZE, CELL_SIZE, (2 + 1/2) * CELL_SIZE),  # 4
            pygame.Rect(9 * CELL_SIZE, (7 + 1/2) * CELL_SIZE, 5 * CELL_SIZE, CELL_SIZE/2),  # 5
            pygame.Rect(15 * CELL_SIZE, (7 + 1/2) * CELL_SIZE, 2 * CELL_SIZE, CELL_SIZE/2),  # 6
            pygame.Rect(0 * CELL_SIZE, 0 * CELL_SIZE, 14 * CELL_SIZE, CELL_SIZE/2),  # 7
            pygame.Rect(3 * CELL_SIZE, (3 + 1/2) * CELL_SIZE, 7 * CELL_SIZE, CELL_SIZE/2),  # 8
            pygame.Rect(9 * CELL_SIZE, 3 * CELL_SIZE, CELL_SIZE, (1 + 1/2) * CELL_SIZE),  # 9
            pygame.Rect(9 * CELL_SIZE, 2 * CELL_SIZE, CELL_SIZE, 8 * CELL_SIZE),  # 10
            pygame.Rect(0 * CELL_SIZE, 0 * CELL_SIZE, 14 * CELL_SIZE, CELL_SIZE/2),  # 11
            # pygame.Rect(15 * CELL_SIZE, 0 * CELL_SIZE, 2 * CELL_SIZE, CELL_SIZE), 12 would be the staircase
        ]

        # Player will advance to upper floors by going upstairs.
        self.staircase_rect = pygame.Rect(530, 50, 40, 40)

        self._load_level_data()


    def _load_level_data(self):
        if self.level_number == 1:
            self.active_enemies.add(Enemy(100, 100, 2))
        elif self.level_number == 2:
            self.active_enemies.add(Enemy(100, 100, 3))
            self.active_enemies.add(Enemy(200, 200, 3))
            self.active_enemies.add(Enemy(300, 300, 3))
            self.active_enemies.add(Enemy(500, 500, 3))
            self.active_enemies.add(Enemy(200, 500, 3))
        elif self.level_number == 3:
            # todo: define more about the boss
            pass

    def update(self, player, delta_time):
        player_center = player.get_center()

        # enemy: Enemy
        for enemy in self.active_enemies:
            # Enemies receive information about the player to move properly
            enemy.update(player, delta_time)

            # Player's attack direction and collision with enemies
            if player.atk_duration > 0:
                reach = 25
                atk_position = player_center + (player.atk_direction * reach)

                ATTACK_WIDTH = 10
                ATTACK_HEIGHT = 10
                sword_rect = pygame.Rect(
                    atk_position.x - (ATTACK_WIDTH / 2),
                    atk_position.y - (ATTACK_HEIGHT / 2),
                    ATTACK_WIDTH,
                    ATTACK_HEIGHT
                )

                if sword_rect.colliderect(enemy.rect):
                    print("Player hit an enemy!")
                    enemy.hp -= player.atk_damage
                    # Pushes enemy after hit
                    enemy.position += player.atk_direction * 15
                    enemy.rect.topleft = (enemy.position.x, enemy.position.y)

            # Collision between enemy and player
            if enemy.rect.colliderect(player.rect):
                if player.is_defending:
                    player_to_enemy_vector = pygame.math.Vector2(
                        enemy.rect.centerx - player.rect.centerx,
                        enemy.rect.centery - player.rect.centery
                    )
                    if player_to_enemy_vector.length() > 0:
                        direction_to_enemy = player_to_enemy_vector.normalize()
                        if player.def_direction.dot(direction_to_enemy) > 0.5:
                            print("Enemy attack defended!")
                            enemy.position += direction_to_enemy * 20
                            enemy.rect.topleft = (enemy.position.x, enemy.position.y)
                            continue
                # Checking if player is invincible before applying damage
                if player.hurt_timer <= 0:
                    player.hp -= 1
                    print(f"Player was hit! Current health: {player.hp}")
                    player.hurt_timer = player.invincibility_duration
                    # Push player after hit
                    enemy_to_player_vector = pygame.math.Vector2(player_center.x - enemy.rect.centerx,
                                                                player_center.y - enemy.rect.centery)
                    if enemy_to_player_vector.length() > 0:
                        player.position += enemy_to_player_vector.normalize() * 35
                        player.rect.topleft = player.position


            if enemy.hp < 0:
                enemy.die()
                self.active_enemies.remove(enemy)
                self.defeated_enemies.add(enemy)

    def check_next_floor_trigger(self, player):
        if len(self.active_enemies) == 0:
            if self.staircase_rect.colliderect(player.rect):
                return True
        return False

    def draw(self, screen):
        # Draws first defeated enemies, as part of the scenario
        self.defeated_enemies.draw(screen)
        # Living enemies are drawn after, overlaying the defeated enemies
        self.active_enemies.draw(screen)

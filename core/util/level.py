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
        CELL_SIZE = 80  # pixels; thinking in a 16:9 layout, that is, 16 80x80 blocks and the same dimension for the height
        self.walls = [
            # These blocks follow a hand-drawn layout (Perhaps it should be in the repository)
            # todo: increase block sizes to prevent "enemy teleport".
            pygame.Rect(0 * CELL_SIZE, 8.5 * CELL_SIZE, 16 * CELL_SIZE, (CELL_SIZE/2)),  # 1 ok
            pygame.Rect(0 * CELL_SIZE, 4.5 * CELL_SIZE, 2 * CELL_SIZE, 3.5 * CELL_SIZE),  # 2 ok
            pygame.Rect(1 * CELL_SIZE, 4.5 * CELL_SIZE, 8.5 * CELL_SIZE, (CELL_SIZE/2)),  # 3 ok
            pygame.Rect(8.5 * CELL_SIZE, 4.5 * CELL_SIZE, CELL_SIZE, 3.5 * CELL_SIZE),  # 4 ok
            pygame.Rect(8.5 * CELL_SIZE, 7.5 * CELL_SIZE, 5 * CELL_SIZE, CELL_SIZE/2),  # 5 ok
            pygame.Rect(14 * CELL_SIZE, 7.5 * CELL_SIZE, 2 * CELL_SIZE, 1.5 * CELL_SIZE),  # 6 ok
            pygame.Rect(0 * CELL_SIZE, 0 * CELL_SIZE, CELL_SIZE, 5 * CELL_SIZE),  # 7 ok
            pygame.Rect(1.5 * CELL_SIZE, 3.5 * CELL_SIZE, 8 * CELL_SIZE, CELL_SIZE/2),  # 8 ok
            pygame.Rect(8.5 * CELL_SIZE, 1 * CELL_SIZE, CELL_SIZE, 3 * CELL_SIZE),  # 9 ok
            pygame.Rect(8.5 * CELL_SIZE, 1 * CELL_SIZE, 8 * CELL_SIZE, CELL_SIZE/2),  # 10
            pygame.Rect(15.5 * CELL_SIZE, 1 * CELL_SIZE, CELL_SIZE, 7 * CELL_SIZE),  # 11 ok
            pygame.Rect(0 * CELL_SIZE, 0 * CELL_SIZE, 16 * CELL_SIZE, CELL_SIZE/2)  # 12 ok
        ]

        # Player will advance to upper floors by going upstairs.
        self.staircase_rect = pygame.Rect(15 * CELL_SIZE, 0 * CELL_SIZE, 2 * CELL_SIZE, 1 * CELL_SIZE)

        self._load_level_data()


    def _load_level_data(self):
        if self.level_number == 1:
            self.active_enemies.add(Enemy(80 * 2.5, 80 * 5.5, 2))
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

        keys = pygame.key.get_pressed()
        mouse_click = pygame.mouse.get_pressed(3)
        mouse_pos = pygame.mouse.get_pos()
        player.handle_inputs(keys, mouse_click, mouse_pos, delta_time)
        self.handle_wall_collisions(player, 'x')
        self.handle_wall_collisions(player, 'y')

        # enemy: Enemy
        for enemy in self.active_enemies.sprites():
            enemy.update(player, delta_time)
            if not enemy.is_alive or not enemy.is_chasing: continue

            '''
            Enemy's movement logic, axis-based to prevent a bug that make enemies
            to bypass walls and teleport.
            If the enemy is moving to the left, it will be near the right edge of
            the wall, and the same logic applies for other directions.
            X-axis movement
            '''
            enemy.position.x += enemy.direction.x * enemy.speed * delta_time
            enemy.rect.x = round(enemy.position.x)
            self.handle_wall_collisions(enemy, 'x')

            # Y-axis movement
            enemy.position.y += enemy.direction.y * enemy.speed * delta_time
            enemy.rect.y = round(enemy.position.y)
            self.handle_wall_collisions(enemy, 'y')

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
                    enemy.rect.x += player.atk_direction.x * 15
                    enemy.position.x = round(enemy.rect.x)
                    self.handle_wall_collisions(enemy, 'x')
                    enemy.rect.y += player.atk_direction.y * 15
                    enemy.position.y = round(enemy.rect.y)
                    self.handle_wall_collisions(enemy, 'y')

            self._handle_character_collisions(enemy, player)

            if enemy.hp <= 0:
                enemy.die()
                self.active_enemies.remove(enemy)
                self.defeated_enemies.add(enemy)

    # Checks if a character collided with a wall and prevents the character from
    # crossing it. Checking collisions on x and y-axis separately was needed to
    # avoid bugs such "teleports" through wall edges.
    def handle_wall_collisions(self, character, axis, direction=None):
        for wall in self.walls:
            if character.rect.colliderect(wall):
                if axis == "x":
                    # If character is on the left half of the wall, push them left
                    if character.rect.centerx < wall.centerx:
                        character.rect.right = wall.left
                    # Otherwise, push them right
                    else:
                        character.rect.left = wall.right
                    character.position.x = character.rect.x

                elif axis == "y":
                    # If character is above the center of the wall, push them up
                    if character.rect.centery < wall.centery:
                        character.rect.bottom = wall.top
                    # Otherwise, push them down
                    else:
                        character.rect.top = wall.bottom
                    character.position.y = character.rect.y

    def _handle_character_collisions(self, enemy, player):
        # Collision between enemy and player
        if player.is_defending:
            player_to_enemy_vector = pygame.math.Vector2(enemy.rect.centerx - player.rect.centerx,
                                                         enemy.rect.centery - player.rect.centery
            )
            # if player_to_enemy_vector.length() > 0:
            direction_to_enemy = player_to_enemy_vector.normalize()
                # if player.def_direction.dot(direction_to_enemy) > 0.5:
            if enemy.rect.colliderect(player.shield_rect):
                print("Enemy attack defended!")
                enemy.position.x += direction_to_enemy.x * 20
                enemy.rect.x = round(enemy.position.x)
                # self.handle_wall_collisions(enemy, 'x', player.def_direction)
                self.handle_wall_collisions(enemy, 'x')

                enemy.position.y += direction_to_enemy.y * 20
                enemy.rect.y = round(enemy.position.y)
                # self.handle_wall_collisions(enemy, 'y', player.def_direction)
                self.handle_wall_collisions(enemy, 'y')
        if enemy.rect.colliderect(player.rect):
            if player.hurt_timer <= 0:
                player.hp -= 1
                print(f"Player was hit! Current health: {player.hp}")
                player.hurt_timer = player.invincibility_duration
                # Push player after hit
                player_center = player.get_center()
                enemy_to_player_vector = pygame.math.Vector2(player_center.x - enemy.rect.centerx,
                                                             player_center.y - enemy.rect.centery)
                if enemy_to_player_vector.length() > 0:
                    player.position.x += enemy_to_player_vector.normalize().x * 35
                    player.rect.x = round(player.position.x)
                    self.handle_wall_collisions(player, 'x')
                    # self.handle_wall_collisions(player, 'x', enemy_to_player_vector.normalize())
                    player.position.y += enemy_to_player_vector.normalize().y * 35
                    player.rect.y = round(player.position.y)
                    # player.handle_collisions('y', self.walls)
                    self.handle_wall_collisions(player, 'y')
                    # self.handle_wall_collisions(player, 'y', enemy_to_player_vector.normalize())

    def check_next_floor_trigger(self, player):
        if len(self.active_enemies) == 0:
            if self.staircase_rect.colliderect(player.rect):
                return True
        return False

    def draw(self, screen):
        for wall in self.walls:
            pygame.draw.rect(screen, 'slategray', wall)

        pygame.draw.rect(screen, 'burlywood4', self.staircase_rect)

        # Draws first defeated enemies, as part of the scenario
        self.defeated_enemies.draw(screen)
        # Living enemies are drawn after, overlapping the defeated enemies
        self.active_enemies.draw(screen)

import pygame

from core.characters.enemy import Enemy
from core.characters.boss import Boss

class Level:
    def __init__(self, level_number):
        self.clock = pygame.time.Clock().tick(60)
        self.level_number = level_number

        # Pygame allows grouping sprites. This makes easier to define 2 groups
        # of characters to render: active enemies and defeated enemies. The last
        # ones should help to create a "dark" ambience.
        self.active_enemies: pygame.sprite.Group[Enemy] = pygame.sprite.Group()
        self.defeated_enemies: pygame.sprite.Group[Enemy] = pygame.sprite.Group()

        # Rectangles for the walls and the staircase of the fortress
        self.walls = []
        # Player will advance to upper floors by going upstairs
        self.staircase_rect = None

        self._load_level_data()

    def _load_level_data(self):
        # Definition of the walls for levels
        cell_size = consts.CELL_SIZE
        staircase_size = [0.5 * cell_size, 0.5 * cell_size]
        if self.level_number == 1:
            self.walls = consts.LV1_WALLS
            self.staircase_rect = pygame.Rect(15.5 * cell_size, 0.5 * cell_size, staircase_size[0], staircase_size[1])
            # self.active_enemies.add(Enemy(80 * 2.5, 80 * 5.5, 2))
            self.active_enemies.add(consts.LV1_ENEMIES)
            # self.active_enemies.add(Boss(80 * 2.5, 80 * 5.5))
        else:
            self.walls = consts.LV2_WALLS
            self.active_enemies.empty()
            self.defeated_enemies.empty()
            self.staircase_rect = pygame.Rect(14.5 * cell_size, 0.5 * cell_size, staircase_size[0], staircase_size[1])

            self.active_enemies.add(Enemy(cell_size * 14.55, cell_size * 7.2, 6))
            # self.active_enemies.add(Enemy(consts.WIN_WIDTH/2 - 30, 200, 4))
            self.active_enemies.add(Boss(cell_size * 6, cell_size * 2))

    def update(self, player, delta_time):
        keys = pygame.key.get_pressed()
        mouse_click = pygame.mouse.get_pressed(3)
        mouse_pos = pygame.mouse.get_pos()
        player.handle_inputs(keys, mouse_click, mouse_pos, delta_time)
        self.handle_wall_collisions(player)

        for enemy in self.active_enemies.sprites():
            enemy.update(player, delta_time)
            if not enemy.is_alive or not enemy.is_chasing: continue

            '''
            Enemy's movement logic, axis-based to prevent bugs that makes characters
            to bypass walls and teleport.
            If the it is moving to the left, it will be near the right edge of
            the wall, and the same logic applies for other directions.
            '''
            enemy.position.x += enemy.direction.x * enemy.speed * delta_time
            enemy.rect.x = round(enemy.position.x)
            self.handle_collisions(enemy)
            enemy.position.y += enemy.direction.y * enemy.speed * delta_time
            enemy.rect.y = round(enemy.position.y)
            self.handle_collisions(enemy)

            # Player's attack direction and collision with enemies
            if player.atk_duration > 0:
                sword_rect = player.atk_rect

                if sword_rect.colliderect(enemy.rect):
                    if getattr(enemy, 'is_defending', False):
                        print("Clang! The boss blocked your strike!")
                        self._push_character(player, enemy, 10)
                    else:
                        print("Direct hit on the enemy!")
                        print(f'Enemy HP: {enemy.hp}')
                        enemy.hp -= player.atk_damage

                    # Pushes enemy after hit
                    self._push_character(player, enemy, 15)

            # Logic to push enemies when the player uses the shield
            if player.is_defending:
                if getattr(enemy, 'is_swinging', False) and enemy.atk_rect:
                    if enemy.atk_rect.colliderect(self.player.shield_rect):
                        self._push_character(self.player, enemy, 30)
                if enemy.rect.colliderect(player.shield_rect):
                    print("Enemy attack defended!")
                    self._push_character(player, enemy, 30)

            # Logic to push the player when hit by enemies, respecting player's invincibility
            is_enemy_swinging = getattr(enemy, "atk_rect", None) is not None
            damage_hitbox = enemy.atk_rect if is_enemy_swinging else enemy.rect

            if damage_hitbox.colliderect(player.rect):
                if player.hurt_timer <= 0:
                    # Ensures the boss would not deal damage if it is defending
                    if getattr(enemy, "is_defending", False):
                        self._push_character(enemy, player, 20)
                        continue

                    player.hp -= enemy.damage
                    print(f"Player was hit! Current health: {player.hp}")
                    player.hurt_timer = player.invincibility_duration
                    self._push_character(enemy, player, 20)

            if enemy.hp <= 0:
                enemy.die()
                self.active_enemies.remove(enemy)
                self.defeated_enemies.add(enemy)

    # Checks if a character collided with a wall and prevents the character from
    # crossing it. The found solution to prevent characters bypassing walls or
    # characters being "swallowed" by walls was to base collision calculations
    # in how much the characters overlapped walls.
    def handle_collisions(self, character):
        # for wall in self.walls:
        #     if character.rect.colliderect(wall):
        #         # Calculate how deep the character has penetrated each side.
        #         # For instance, if the character penetrated a wall by left,
        #         # overlap_left will have a value greater than overlap_right,
        #         # because character.rect.left is more distant from wall.right
        #         # than character.rect.right is from wall.left, it does not
        #         # exist overlapping by right.
        #         overlap_left = character.rect.right - wall.left
        #         overlap_right = wall.right - character.rect.left
        #         overlap_top = character.rect.bottom - wall.top
        #         overlap_bottom = wall.bottom - character.rect.top
        #
        #         # Find the smallest overlapping distance for each axis
        #         min_x = min(overlap_left, overlap_right)
        #         min_y = min(overlap_top, overlap_bottom)
        #
        #         # Resolve along the axis with the shallowest penetration
        #         # Ensure the character rect "stick" to the wall side
        #         if min_x < min_y:
        #             if overlap_left < overlap_right:
        #                 character.rect.right = wall.left  # Hit left side
        #             else:
        #                 character.rect.left = wall.right  # Hit right side
        #             character.position.x = character.rect.x
        #         elif min_y < min_x:
        #             if overlap_top < overlap_bottom:
        #                 character.rect.bottom = wall.top  # Hit top side
        #             else:
        #                 character.rect.top = wall.bottom  # Hit bottom side
        #             character.position.y = character.rect.y
        #
        entity_rects: list[pygame.Rect] = []
        for wall in self.walls:
            entity_rects.append(wall)
        # An enemy will not overlap other
        for enemy in self.active_enemies.sprites():
            if enemy == character: continue  # No character can collide with itself
            entity_rects.append(enemy.rect)

        for entity in entity_rects:
            # if type(entity) == Player and type(character) == Player: continue
            if character.rect.colliderect(entity):
                '''
                Calculate how deep the character has penetrated each side.
                For instance, if the character penetrated a wall by left,
                overlap_left will have a value greater than overlap_right,
                because character.rect.left is more distant from wall.right
                than character.rect.right is from wall.left, it does not
                exist overlapping by right.
                '''
                overlap_left = character.rect.right - entity.left
                overlap_right = entity.right - character.rect.left
                overlap_top = character.rect.bottom - entity.top
                overlap_bottom = entity.bottom - character.rect.top

                # Find the smallest overlapping distance for each axis
                min_x = min(overlap_left, overlap_right)
                min_y = min(overlap_top, overlap_bottom)

                # Resolve along the axis with the shallowest penetration
                # Ensure the character rect "stick" to the entity side
                if min_x < min_y:
                    if overlap_left < overlap_right:
                        character.rect.right = entity.left  # Hit left side
                    else:
                        character.rect.left = entity.right  # Hit right side
                    character.position.x = character.rect.x
                elif min_y < min_x:
                    if overlap_top < overlap_bottom:
                        character.rect.bottom = entity.top  # Hit top side
                    else:
                        character.rect.top = entity.bottom  # Hit bottom side
                    character.position.y = character.rect.y

    def check_next_floor_trigger(self, player):
        if len(self.active_enemies) == 0:
            if self.staircase_rect.colliderect(player.rect):
                return True
        return False

    # Auxiliary method to change characters' position when they are hit or pushed by shields
    def _push_character(self, pusher, pushed, distance):
        # Calculation with vector to define direction
        pusher_to_pushed_vector = pygame.math.Vector2(
            pushed.rect.centerx - pusher.rect.centerx,
            pushed.rect.centery - pusher.rect.centery
        )
        direction_to_push = pygame.math.Vector2(0, 0)
        if pusher_to_pushed_vector.length() > 0:
            direction_to_push = pusher_to_pushed_vector.normalize()

        # The pushing itself
        pushed.position.x += direction_to_push.x * distance
        pushed.rect.x = round(pushed.position.x)
        self.handle_wall_collisions(pushed)
        pushed.position.y += direction_to_push.y * distance
        pushed.rect.y = round(pushed.position.y)
        self.handle_wall_collisions(pushed)

    def draw(self, screen):
        for wall in self.walls:
            pygame.draw.rect(screen, 'slategray', wall)

        pygame.draw.rect(screen, 'burlywood4', self.staircase_rect)

        # Draws first defeated enemies, as part of the scenario
        self.defeated_enemies.draw(screen)
        # Living enemies are drawn after, overlapping the defeated enemies
        for enemy in self.active_enemies:
            enemy.draw(screen)

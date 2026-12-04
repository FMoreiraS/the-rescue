import pygame
from core.util import constants as consts
from core.characters.character import Character


class Player(Character):
    def __init__(self, x, y):
        super().__init__(x, y, 15, 15, consts.PLAYER_MAX_HP)
        self.image.fill("red")
        # Character attributes
        self.speed = consts.PLAYER_SPEED
        self.atk_damage = consts.PLAYER_ATK_DAMAGE
        self.atk_duration = 0
        self.atk_direction = pygame.math.Vector2(0, 0)
        self.atk_rect = None
        self.is_defending = False
        self.def_direction = pygame.math.Vector2(0, 0)
        self.shield_rect = None
        # Attributes for invincibility after hit
        self.invincibility_duration = consts.INVINCIBILITY_DURATION
        self.hurt_timer = 0

    def handle_inputs(self, keys, mouse_click, mouse_position, delta_time):
        """
        Defines player's movement and attack logic.
        Player moves with "w" (up), "s" (down), "a" (left), "d" (right),
        attacks with left mouse click, and defends with right mouse click.
        """
        # Resetting the shield state at the start of every frame prevents the
        # player stuck in defense after the first right click
        self.is_defending = False

        if keys[pygame.K_w]:
            if self.position.y > 0.0:
                # print("move up")
                # print('player position:', self.position.xy)  # For debug
                self.position.y -= self.speed * delta_time
                self.rect.y = round(self.position.y)
        if keys[pygame.K_s]:
            if self.position.y < consts.WIN_HEIGHT - self.image.get_height():
                # print("move down")
                # print('player position:', self.position.xy)
                self.position.y += self.speed * delta_time
                self.rect.y = round(self.position.y)
        if keys[pygame.K_a]:
            if self.position.x > 0.0:
                # print("move left")
                # print('player position:', self.position.xy)
                self.position.x -= self.speed * delta_time
                self.rect.x = round(self.position.x)
        if keys[pygame.K_d]:
            if self.position.x < consts.WIN_WIDTH - self.image.get_width():
                # print("move right")
                # print('player position:', self.position.xy)
                self.position.x += self.speed * delta_time
                self.rect.x = round(self.position.x)
        # To avoid extra speed when moving obliquely, speed must be reduced by half
        if keys[pygame.K_d and pygame.K_s]:
            if (self.position.x < consts.WIN_WIDTH - self.image.get_width()
                    and self.position.y < consts.WIN_HEIGHT - self.image.get_height()):
                self.position.x += self.speed / 2 * delta_time
                self.position.y += self.speed / 2 * delta_time
        if keys[pygame.K_d and pygame.K_w]:
            if (self.position.x < consts.WIN_WIDTH - self.image.get_width()
                    and self.position.y > 0):
                self.position.x += self.speed / 2 * delta_time
                self.position.y -= self.speed / 2 * delta_time
        if keys[pygame.K_a and pygame.K_s]:
            if (self.position.x > 0
                    and self.position.y < consts.WIN_HEIGHT - self.image.get_height()):
                self.position.x -= self.speed / 2 * delta_time
                self.position.y += self.speed / 2 * delta_time
        if keys[pygame.K_a and pygame.K_w]:
            if self.position.x > 0 and self.position.y > 0:
                self.position.x -= self.speed/2 * delta_time
                self.position.y -= self.speed/2 * delta_time

        # Player's aim based in mouse position in relation to the player
        player_center = self.get_center()
        aim = pygame.math.Vector2(mouse_position[0] - player_center.x, mouse_position[1] - player_center.y)
        direction = pygame.math.Vector2(0, 0)
        if aim.length() > 0:
            direction = aim.normalize()

        # Logic for attack with left mouse click and defense with right click
        if mouse_click[0] and self.atk_duration <= 0 and not self.is_defending:
            print("left click")
            self.atk_duration = consts.PLAYER_ATK_DURATION
            self.atk_direction = direction
            weapon_reach = 25
            player_center = self.get_center()
            atk_position = player_center + (self.atk_direction * weapon_reach)
            # Draws attack hitbox
            atk_width = consts.ATK_WIDTH
            atk_height = consts.ATK_HEIGHT
            self.atk_rect = pygame.Rect(
                             (atk_position.x - (atk_width / 2),
                              atk_position.y - (atk_height / 2),
                              atk_width,
                              atk_height))

        if mouse_click[2] and self.atk_duration <= 0:
            self.is_defending = True
            print("right click")
            self.def_direction = direction
            shield_reach = consts.SHIELD_REACH
            shield_position = player_center + (self.def_direction * shield_reach)
            def_width = consts.DEF_WIDTH
            def_height = consts.DEF_HEIGHT
            self.shield_rect = pygame.Rect(shield_position.x - (def_width / 2),
                                      shield_position.y - (def_height / 2),
                                           def_width,
                                           def_height)

    # Updates the player's attack duration, to make the attack hitbox disappear after a set time.
    def update(self, delta_time):
        # Ensures the atk_rect will follow the player's position during movement
        if self.atk_duration > 0:
            self.atk_duration -= delta_time

            weapon_reach = consts.SWORD_REACH
            atk_position = pygame.math.Vector2(self.get_center()) + (self.atk_direction * weapon_reach)

            if self.atk_rect:
                self.atk_rect.centerx = round(atk_position.x)
                self.atk_rect.centery = round(atk_position.y)
        else:
            self.atk_rect = None

        if self.hurt_timer > 0:
            self.hurt_timer -= delta_time
            # Visual feedback of the hit
            self.image.fill("pink")
        else:
            self.image.fill("red")

    def get_center(self):
        return pygame.math.Vector2(self.rect.centerx, self.rect.centery)
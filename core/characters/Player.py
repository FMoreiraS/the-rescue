import pygame
from core.util import Constants as consts
from core.characters import Character


class Player(Character):
    def __init__(self, x, y):
        super().__init__(x, y, hp=consts.PLAYER_HP, speed=consts.PLAYER_SPEED, width=10, height=30,)
        self.image.fill("red")
        # Combat variables
        self.atk_damage = consts.PLAYER_ATK_DAMAGE
        self.atk_duration = consts.PLAYER_ATK_DURATION
        self.atk_direction = pygame.math.Vector2(0, 0)
        self.is_defending = False
        self.def_direction = pygame.math.Vector2(0, 0)

    """
    Defines player's movement and attack logic.
    Player moves with "w" (up), "s" (down), "a" (left), "d" (right),
    attacks with left mouse click, and defends with right mouse click.
    """
    def handle_inputs(self, keys, mouse_click, mouse_position, delta_time):

        if keys[pygame.K_w]:
            if self.position.y > 0:
                # print("move up")
                print('player position:', self.position.xy)
                self.position.y -= self.speed * delta_time
        if keys[pygame.K_s]:
            if self.position.y < consts.WIN_REAL_HEIGHT:
                # print("move down")
                print('player position:', self.position.xy)
                self.position.y += self.speed * delta_time
        if keys[pygame.K_a]:
            if self.position.x > 0:
                # print("move left")
                print('player position:', self.position.xy)
                self.position.x -= self.speed * delta_time
        if keys[pygame.K_d]:
            if self.position.x < consts.WIN_REAL_WIDTH:
                # print("move right")
                print('player position:', self.position.xy)
                self.position.x += self.speed * delta_time

        self.rect.topleft = (self.position.x, self.position.y)

        # Player's aim based in mouse position in relation to the player
        player_center = self.get_center()
        aim = pygame.math.Vector2(mouse_position[0] - player_center.x, mouse_position[1] - player_center.y)

        # Logic for attack with left mouse click
        if mouse_click[0] and self.atk_duration <= 0 and not self.is_defending:
            print("left click")
            self.atk_duration = 0.15  # 0.15 seconds
            self.atk_direction = aim.normalize()

        if mouse_click[2] and self.atk_duration <= 0:
            is_defending = True
            print("right click")
            self.def_direction = aim.normalize()


    # Updates the player's attack duration, to make the attack hitbox disappear after a set time.
    def update(self, delta_time):
        if self.atk_duration > 0:
            self.atk_duration -= delta_time

    def get_center(self):
        return pygame.Vector2(self.rect.centerx, self.rect.centery)
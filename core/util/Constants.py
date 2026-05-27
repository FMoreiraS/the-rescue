import pygame

# File to group all the needed constants

# WIN_WIDTH = 1080
# WIN_HEIGHT = 720
WIN_SIZE = [600, 600]
WIN_REAL_WIDTH = WIN_SIZE[0] - 12
WIN_REAL_HEIGHT = WIN_SIZE[1] - 12
SCREEN = pygame.display.set_mode(WIN_SIZE)

CLOCK = pygame.time.Clock()
DELTA_TIME = CLOCK.tick(60) / 1000

# COLORS
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# PLAYER KEYBINDINGS
PLAYER_KEY_UP = pygame.K_w
PLAYER_KEY_DOWN = pygame.K_s
PLAYER_KEY_LEFT = pygame.K_a
PLAYER_KEY_RIGHT = pygame.K_d
# PLAYER_KEY_ATTACK = pygame.mouse.get_pressed(3)[0]
# PLAYER_KEY_DEFENSE = pygame.mouse.get_pressed(3)[1]

PLAYER_HP = 5
PLAYER_SPEED = 20
PLAYER_ATK_DAMAGE = 50
PLAYER_ATK_DELAY = 10
# PLAYER_ATK_SPEED = 10
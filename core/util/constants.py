# import pygame

# File to group all the needed constants

WIN_WIDTH = 1280
WIN_HEIGHT = 720
WIN_SIZE = [WIN_WIDTH, WIN_HEIGHT]
WIN_REAL_WIDTH = WIN_WIDTH - 12
WIN_REAL_HEIGHT = WIN_HEIGHT - 12
# SCREEN = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))

# CLOCK = pygame.time.Clock()

# COLORS
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# PLAYER KEYBINDINGS
# PLAYER_KEY_UP = pygame.K_w
# PLAYER_KEY_DOWN = pygame.K_s
# PLAYER_KEY_LEFT = pygame.K_a
# PLAYER_KEY_RIGHT = pygame.K_d
# PLAYER_KEY_ATTACK = pygame.mouse.get_pressed(3)[0]
# PLAYER_KEY_DEFENSE = pygame.mouse.get_pressed(3)[1]

PLAYER_MAX_HP = 5
PLAYER_SPEED = 150
PLAYER_ATK_DAMAGE = 50
PLAYER_ATK_DURATION = 0.1  # seconds
ATK_WIDTH = 10
ATK_HEIGHT = 10
DEF_WIDTH = 12
DEF_HEIGHT = 12
INVINCIBILITY_DURATION = 1  # second of safety for player

START_POINT_LV1 = [0.5 * 80, 8 * 80]
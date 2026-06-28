# File to group all the needed constants

import pygame
from core.characters.enemy import Enemy

WIN_WIDTH = 1280
WIN_HEIGHT = 720
CELL_SIZE = 80 # pixels; thinking in a 16:9 layout, that is, 16 80x80 blocks and the same dimension for the height
WIN_SIZE = [WIN_WIDTH, WIN_HEIGHT]

# CUSTOM COLORS
WALL_COLOR = (105, 105, 105)
# FLOOR_COLOR = (225, 195, 118)
# FLOOR_COLOR = (210, 185, 125)
# FLOOR_COLOR = (240, 220, 170)
# FLOOR_COLOR = (250, 235, 200)
FLOOR_COLOR = (240, 230, 200)
RED = (255, 0, 0)
DARK_TRANSLUCENT_RED = (166, 0, 3, 200)
DARK_TRANSLUCENT_PURPLE = (55, 0, 145, 200)
WHITE = (255, 255, 255)

PLAYER_MAX_HP = 8
PLAYER_SPEED = 150  # DEFAULT 150
# PLAYER_SPEED = 900  # test
PLAYER_ATK_DAMAGE = 1
# PLAYER_ATK_DAMAGE = 10  # test
PLAYER_ATK_DURATION = 0.2  # seconds
ATK_WIDTH = 10
ATK_HEIGHT = 10
DEF_WIDTH = 12
DEF_HEIGHT = 12
INVINCIBILITY_DURATION = 1  # second of safety for player
SWORD_REACH = 25
SHIELD_REACH = 25
BOSS_MAX_HP = 30
BOSS_EXAUSTION_DURATION = 1 # second(s)

# LEVEL SETUPS
START_POINT_LV1 = pygame.math.Vector2(0.5 * CELL_SIZE, 8 * CELL_SIZE)
START_POINT_LV2 = pygame.math.Vector2(14.65 * CELL_SIZE, 1 * CELL_SIZE)

# Walls
LV1_WALLS = [
    # These blocks follow a hand-drawn layout (Perhaps it should be in the repository)
    pygame.Rect(0 * CELL_SIZE, 8.5 * CELL_SIZE, 16 * CELL_SIZE, (CELL_SIZE / 2)),  # 1 ok
    pygame.Rect(0 * CELL_SIZE, 4.5 * CELL_SIZE, 2 * CELL_SIZE, 3.5 * CELL_SIZE),  # 2 ok
    pygame.Rect(1 * CELL_SIZE, 4.5 * CELL_SIZE, 8.5 * CELL_SIZE, (CELL_SIZE / 2)),  # 3 ok
    pygame.Rect(8.5 * CELL_SIZE, 4.5 * CELL_SIZE, CELL_SIZE, 3.5 * CELL_SIZE),  # 4 ok
    pygame.Rect(8.5 * CELL_SIZE, 7.5 * CELL_SIZE, 5 * CELL_SIZE, CELL_SIZE / 2),  # 5 ok
    pygame.Rect(14 * CELL_SIZE, 7.5 * CELL_SIZE, 2 * CELL_SIZE, 1.5 * CELL_SIZE),  # 6 ok
    pygame.Rect(0 * CELL_SIZE, 0 * CELL_SIZE, CELL_SIZE, 5 * CELL_SIZE),  # 7 ok
    pygame.Rect(1.5 * CELL_SIZE, 3.5 * CELL_SIZE, 8 * CELL_SIZE, CELL_SIZE / 2),  # 8 ok
    pygame.Rect(8.5 * CELL_SIZE, 1 * CELL_SIZE, CELL_SIZE, 3 * CELL_SIZE),  # 9 ok
    pygame.Rect(8.5 * CELL_SIZE, 1 * CELL_SIZE, 8 * CELL_SIZE, CELL_SIZE / 2),  # 10
    pygame.Rect(15.5 * CELL_SIZE, 1 * CELL_SIZE, CELL_SIZE, 7 * CELL_SIZE),  # 11 ok
    pygame.Rect(0 * CELL_SIZE, 0 * CELL_SIZE, 16 * CELL_SIZE, CELL_SIZE / 2)  # 12 ok
]
LV2_WALLS = [
    pygame.Rect(0 * CELL_SIZE, 0 * CELL_SIZE, 16 * CELL_SIZE, 1 * CELL_SIZE), # top
    pygame.Rect(0 * CELL_SIZE, 0 * CELL_SIZE, 1 * CELL_SIZE, 9 * CELL_SIZE),  # left
    pygame.Rect(15 * CELL_SIZE, 0 * CELL_SIZE, 1 * CELL_SIZE, 9 * CELL_SIZE), # right
    pygame.Rect(0 * CELL_SIZE, 8 * CELL_SIZE, 16 * CELL_SIZE, 1 * CELL_SIZE), # bottom
    pygame.Rect(14 * CELL_SIZE, 1 * CELL_SIZE, 0.5 * CELL_SIZE, 6.5 * CELL_SIZE), # throne room right
]

STAIRCASE_SIZE = [0.5 * CELL_SIZE, 0.5 * CELL_SIZE]

# Enemies
LV1_ENEMIES = [
    # ROOM 1
        # Row 1
    Enemy(CELL_SIZE * 2.25, CELL_SIZE * 5.25, 2),
    Enemy(CELL_SIZE * 4.75, CELL_SIZE * 5.25, 2),
    Enemy(CELL_SIZE * 5.25, CELL_SIZE * 5.25, 2),
    Enemy(CELL_SIZE * 8, CELL_SIZE * 5.25, 2),
        # Row 2
    Enemy(CELL_SIZE * 2.25, CELL_SIZE * 7, 2),
    Enemy(CELL_SIZE * 8, CELL_SIZE * 7.5, 2),
    # CORRIDOR 1
    Enemy(CELL_SIZE * 11, CELL_SIZE * 8.15, 2),
    # ROOM 2
        # Row TOP
    Enemy(CELL_SIZE * 11, CELL_SIZE * 1.7, 3),
    Enemy(CELL_SIZE * 13.9, CELL_SIZE * 1.7, 3),
        # Row MEDIUM 1
    Enemy(CELL_SIZE * 9.7, CELL_SIZE * 3.2, 3),
    Enemy(CELL_SIZE * 15, CELL_SIZE * 3.2, 3),
        # Row MEDIUM 2
    Enemy(CELL_SIZE * 9.7, CELL_SIZE * 5.7, 3),
    Enemy(CELL_SIZE * 15, CELL_SIZE * 5.7, 3),
        # Row BOTTOM
    # Enemy(cell_size * 11, cell_size * 7.2, 4),
    Enemy(CELL_SIZE * 13, CELL_SIZE * 7.2, 3),
    Enemy(CELL_SIZE * 14.25, CELL_SIZE * 7.2, 3),
    # CORRIDOR 2
    Enemy(CELL_SIZE * 3.5, CELL_SIZE * 4.15, 3),
    Enemy(CELL_SIZE * 6.5, CELL_SIZE * 4.15, 3),
    # ROOM 3
        # Row TOP
    # Enemy(cell_size * 1.1, cell_size * 0.75, 4),
    Enemy(CELL_SIZE * 4.2, CELL_SIZE * 0.75, 4),
    Enemy(CELL_SIZE * 4.8, CELL_SIZE * 0.75, 4),
    Enemy(CELL_SIZE * 8, CELL_SIZE * 0.6, 4),
        # Row MEDIUM
    # Enemy(cell_size * 1.1, cell_size * 1.9, 4),
    Enemy(CELL_SIZE * 1.1, CELL_SIZE * 1.8, 4),
        # Row BOTTOM
    Enemy(CELL_SIZE * 1.1, CELL_SIZE * 3.2, 4),
    Enemy(CELL_SIZE * 4.8, CELL_SIZE * 3.1, 4),
    # CORRIDOR 3
    Enemy(CELL_SIZE * 11, CELL_SIZE * 0.65, 4),
    Enemy(CELL_SIZE * 14, CELL_SIZE * 0.65, 4),
]


'''
TEXTOS PARA CUTSCENES
ORIGINAL EM PORTUGUÊS
INTRODUÇÃO
Era uma vez um jovem caçador. Ele se chamava Leon e tinha acabado de casar-se com uma bela mulher chamada Lily.
Não tinha ainda começado a lua de mel, voltava de sua última caçada antes do inverno, quando algo aconteceu.
Um lorde perverso, de nome  Zyron, que habitava uma fortaleza no meio da floresta,  estava passando pela vila de Leon.
O lorde viu a Lily na feira, e ficou encantado com a beleza da jovem.
Então mandou seus soldados amarrarem-na e levou-a para a fortaleza.
Chegando à vila, Leon foi informado pelos vizinhos sobre o que aconteceu e ficou irado.
Sem demora partiu para a fortaleza, com uma couraça, um escudo e uma espada.
Ele conseguiu entrar furtivamente, mas logo foi descoberto.
Ele agora deve derrotar todos os guardas e Zyron, para resgatar sua amada Lily,
antes que Zyron faça algo com ela...
ENCERRAMENTO
Depois da longa batalha com Zyron, Leon, exausto, procurou Lily em todos os lugares, até que encontrou-a
num quarto pequeno e escuro, no subsolo, acorrentada e lacrimosa. Ele tinha arracado da cintura
de Zyron uma chave, supondo que poderia precisar dela para resgatar Lily. Então usou a chave para libertar
sua amada. E eles partiram para casa, confortados pelo céu estrelado, pelo frescor dos ventos e por estarem
juntos novamente.

TRADUÇÃO PARA INGLÊS (PARA UM POSSÍVEL BRANCH ALTERNATIVO)
INTRODUCTION
There was once a young hunter. His name was Leon and he had just married a beautiful woman named Lily.
The honeymoon hadn’t started yet, he was coming back from his last hunt before winter, when something happened.
A wicked lord, named Zyron, who dwelled in a fortress in the middle of the forest, was passing through the village of Leon.
The lord saw Lily at the fair, and was enchanted by her beauty.
So he had his soldiers tie her up and took her to the fortress.
Arriving at the village, Leon was informed by the villagers about what happened and became angry.
Without delay he set out for the fortress, with only a sword and a harness.
He managed to sneak in, but was soon noticed.
He must now defeat all the guards and Zyron, to rescue his beloved Lily.
Before Zyron does anything to her...
CLOSING
After the long battle with Zyron, Leon searched exhausted for Lily everywhere, until he could find her
in a small dark room underground, shackled and tearful. He had packed a key from the waist of Zyron,
supposing that he might need it to rescue Lily.
So he used the key to free his beloved. And they went home, comforted by the gentle winds,
by the starry sky, and to be together again.
'''
INTRO_TEXT_PT = [
    "Era uma vez um jovem caçador. Ele se chamava Leon e tinha acabado \nde casar-se com uma bela mulher chamada Lily.",
    "Não tinha ainda começado a lua de mel, voltava de sua última caçada \nantes do inverno, quando algo aconteceu.",
    "Um lorde perverso, de nome  Zyron, que habitava uma fortaleza no meio \nda floresta, estava passando pela vila de Leon.",
    "O lorde viu Lily na feira, e ficou encantado com a beleza da jovem.",
    "Então mandou seus soldados amarrarem-na e levou-a para a fortaleza.",
    "Chegando à vila, Leon foi informado pelos vizinhos sobre o que aconteceu e ficou irado.",
    "Sem demora partiu para a fortaleza, com uma couraça, um escudo e uma espada.",
    "Ele conseguiu entrar furtivamente, mas logo foi descoberto.",
    "Ele agora deve derrotar todos os guardas e Zyron, para resgatar sua amada Lily,",
    "antes que Zyron faça algo com ela..."
]

OUTRO_TEXT_PT = [
    "Depois da longa batalha com Zyron, Leon, exausto, procurou Lily em todos os lugares,",
    "até que encontrou-a num quarto pequeno e escuro, \nno subsolo, acorrentada e lacrimosa.",
    "Ele tinha arracado da cintura de Zyron uma chave, supondo que poderia \nprecisar dela para resgatar Lily.",
    "Então usou a chave para libertar sua amada.",
    "E eles partiram para casa, confortados pelo céu estrelado,\n pelo frescor dos ventos \ne por estarem juntos novamente."
]
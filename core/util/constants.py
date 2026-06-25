# File to group all the needed constants

WIN_WIDTH = 1280
WIN_HEIGHT = 720
WIN_SIZE = [WIN_WIDTH, WIN_HEIGHT]

# COLORS
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
DARK_TRANSLUCENT_RED = (166, 0, 3, 200)
DARK_TRANSLUCENT_PURPLE = (55, 0, 145, 200)
WHITE = (255, 255, 255)

PLAYER_MAX_HP = 8
PLAYER_SPEED = 150  # DEFAULT 150
PLAYER_ATK_DAMAGE = 1
PLAYER_ATK_DURATION = 0.3  # seconds
ATK_WIDTH = 10
ATK_HEIGHT = 10
DEF_WIDTH = 12
DEF_HEIGHT = 12
INVINCIBILITY_DURATION = 1  # second of safety for player
SWORD_REACH = 25

START_POINT_LV1 = [0.5 * 80, 8 * 80]
START_POINT_LV2 = [0.5 * 80, 8 * 80]

'''
Story Slides
INTRODUÇÃO
ORIGINAL EM PORTUGUÊS
Era uma vez um jovem caçador. Ele se chamava Leon e tinha acabado de casar-se com uma bela mulher chamada Lily.
Não tinha ainda começado a lua de mel, voltava de sua última caçada antes do inverno, quando algo aconteceu.
Um lorde perverso, de nome  Zyron, que habitava uma fortaleza no meio da floresta,  estava passando pela vila de Leon.
O lorde viu a Lily na feira, e ficou encantado com a beleza dela.
Então mandou seus soldados amarrarem-na e levou-a para a fortaleza.
Chegando à vila, Leon foi informado pelos aldeões sobre o que aconteceu e ficou irado.
Sem demora partiu para a fortaleza, com apenas uma couraça e uma espada.
Ele conseguiu entrar furtivamente, mas logo foi descoberto.
Ele agora deve derrotar todos os guardas e Zyron, para resgatar sua amada Lily.
TRADUÇÃO PARA INGLÊS
There was once a young hunter. His name was Leon and he had just married a beautiful woman named Lily.
The honeymoon hadn’t started yet, he was coming back from his last hunt before winter, when something happened.
A wicked lord, named Zyron, who dwelled in a fortress in the middle of the forest, was passing through the village of Leon.
The lord saw Lily at the fair, and was enchanted by her beauty.
So he had his soldiers tie her up and took her to the fortress.
Arriving at the village, Leon was informed by the villagers about what happened and became angry.
Without delay he set out for the fortress, with only a sword and a harness.
He managed to sneak in, but was soon noticed.
He must now defeat all the guards and Zyron, to rescue his beloved Lily.

ENCERRAMENTO
ORIGINAL EM PORTUGUÊS
Depois da longa batalha com Zyron, Leon procurou, exausto, por Lily em todos os lugares, até que pôde
encontrá-la num pequeno quarto escuro, no subsolo, acorrentada e lacrimosa. Ele tinha arracado da cintura
de Zyron uma chave, supondo que poderia precisar dela para resgatar Lily. Então usou a chave para libertar
sua amada. E eles partiram para casa, confortados pelos ventos amenos, pelo céu estrelado e por estarem
juntos novamente.
TRADUÇÃO PARA INGLÊS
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
    "O lorde viu Lily na feira, e ficou encantado com a beleza dela.",
    "Então mandou seus soldados amarrarem-na e levou-a para a fortaleza.",
    "Chegando à vila, Leon foi informado pelos aldeões sobre o que aconteceu e ficou irado.",
    "Sem demora partiu para a fortaleza, com apenas uma espada e uma couraça.",
    "Ele conseguiu entrar furtivamente, mas logo foi descoberto.",
    "Ele agora deve derrotar todos os guardas e Zyron, para resgatar sua amada Lily."
]

OUTRO_TEXT_PT = [
    "Depois da longa batalha com Zyron, Leon procurou, exausto, por Lily",
    "em todos os lugares, até que pôde encontrá-la num pequeno quarto escuro, \nno subsolo, acorrentada e lacrimosa."
    "Ele tinha arracado da cintura de Zyron uma chave, supondo que poderia \nprecisar dela para resgatar Lily.",
    "Então usou a chave para libertar sua amada.",
    "E eles partiram para casa, confortados pelos ventos amenos, pelo céu estrelado \ne por estarem juntos novamente."
]
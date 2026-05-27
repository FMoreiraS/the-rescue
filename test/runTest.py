import pygame

from core.characters import Player
from core.util import Constants


def player_atk(delay, damage, direction):
    while delay > 0:
        pygame.draw.rect(screen, "black", (player_focus_position[0], player_focus_position[1], 10, 5))
        delay -= 1


    pass

pygame.init()
clock = pygame.time.Clock()
d_time = clock.tick(60) / 1000  # Delta time suggestion
win_size = [600, 600]
# win_real_size = [win_size[0] - 5, win_size[1] - 5]
win_real_width = win_size[0] - 12
win_real_height = win_size[1] - 12
screen = pygame.display.set_mode(win_size)
running = True
player_position = pygame.Vector2(0, 0)
player_focus_position = [player_position[0] + 2, player_position[1]]
player_speed = 20

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("ivory")

    # player = pygame.draw.circle(screen, "red", player_position, 10)
    # player = pygame.draw.rect(screen, "red", (player_position.x, player_position.y, 10, 30))
    player = Player
    player_weapon = None
    # player_weapon = pygame.draw.rect(screen, "black", (player_focus_position[0], player_focus_position[1], 10, 5))

    # Setup to show actual mouse position with a dot
    mouse = pygame.mouse
    mouse_position = mouse.get_pos()
    pygame.draw.circle(screen, "red", mouse_position, 5)
    # print("mouse position: ", mouse_position)

    keys = pygame.key.get_pressed()


    '''
    How to make player movement to follow the mouse:
        mouse_position = mouse.get_pos()
        if mouse_position[n] (< | >) player_position.p:
            ...
    '''

    if keys[pygame.K_w]:
        if player_position.y > 0:
            # print("move up")
            print('player position:', player_position.xy)
            player_position.y -= player_speed * d_time
    if keys[pygame.K_s]:
        if player_position.y < win_real_height:
            # print("move down")
            print('player position:', player_position.xy)
            player_position.y += player_speed * d_time
    if keys[pygame.K_a]:
        if player_position.x > 0:
            # print("move left")
            print('player position:', player_position.xy)
            player_position.x -= player_speed * d_time
    if keys[pygame.K_d]:
        if player_position.x < win_real_width:
            # print("move right")
            print('player position:', player_position.xy)
            player_position.x += player_speed * d_time

    mouse_click = pygame.mouse.get_pressed(3)
    if mouse_click[0]:
        print("left click")
        player_atk(Constants.PLAYER_ATK_DELAY, Constants.PLAYER_ATK_DAMAGE, player_focus_position)
    # if mouse_click[1]:
    #     print("center click")
    if mouse_click[2]:
        print("right click")

    player_focus_position = [player_position[0] + 2, player_position[1]]

    pygame.display.flip()

pygame.quit()
import pygame

from core.util import Constants


def player_atk(delay, damage, direction):
    # delay does not work here
    while delay > 0:
        pygame.draw.rect(screen, "black", (player_focus_position[0], player_focus_position[1], 10, 5))
        delay -= 1
    # Makes a rectangle appear while the mouse is clicked
    # pygame.draw.rect(screen, "black", (player_focus_position[0], player_focus_position[1], 10, 5))

    pass


# PYGAME SETUP
pygame.init()
clock = pygame.time.Clock()
win_size = [600, 600]
# win_real_size = [win_size[0] - 5, win_size[1] - 5]
win_real_width = win_size[0] - 12
win_real_height = win_size[1] - 12
screen = pygame.display.set_mode(win_size)

running = True
PLAYER_WIDTH = 10
PLAYER_HEIGHT = 30
ATK_WIDTH = 10
ATK_HEIGHT = 10
SHIELD_WIDTH, SHIELD_HEIGHT = 12, 12
player_position = pygame.Vector2(win_real_width / 2, win_real_height / 2)
player_focus_position = [player_position[0] + 2, player_position[1]]
player_speed = 200
atk_duration = 0
atk_direction = pygame.math.Vector2(0, 0)

while running:
    # BASE SETUP
    screen.fill("ivory")
    d_time = clock.tick(60) / 1000  # Delta time suggestion
    is_defending = False

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Movement logic
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] and player_position.y > 0:
        # print("move up")
        print('player position:', player_position.xy)
        player_position.y -= player_speed * d_time
    if keys[pygame.K_s] and player_position.y < win_real_height:
        # print("move down")
        print('player position:', player_position.xy)
        player_position.y += player_speed * d_time
    if keys[pygame.K_a] and player_position.x > 0:
        # print("move left")
        print('player position:', player_position.xy)
        player_position.x -= player_speed * d_time
    if keys[pygame.K_d] and player_position.x < win_real_width:
        # print("move right")
        print('player position:', player_position.xy)
        player_position.x += player_speed * d_time

    # player = pygame.draw.circle(screen, "red", player_position, 10)
    player = pygame.draw.rect(screen, "red", (player_position.x, player_position.y, 10, 30))
    player_focus_position = [player_position[0] + 2, player_position[1]]
    player_center = pygame.Vector2(player_position.x + PLAYER_WIDTH/2, player_position.y + PLAYER_HEIGHT/2)

    # player_weapon = pygame.draw.rect(screen, "black", (player_focus_position[0], player_focus_position[1], 10, 5))

    # Mouse tracking
    mouse = pygame.mouse
    mouse_position = mouse.get_pos()
    mouse_click = mouse.get_pressed(3)
    pygame.draw.circle(screen, "blue", mouse_position, 5)  # Mouse position indicator
    # print("mouse position: ", mouse_position)
    aim = pygame.math.Vector2(mouse_position[0] - player_center.x, mouse_position[1] - player_center.y)

    '''
    How to make player movement to follow the mouse:
        mouse_position = mouse.get_pos()
        if mouse_position[n] (< | >) player_position.p:
            ...
    '''


    # Logic for attack with left mouse click
    if mouse_click[0] and atk_duration <= 0 and not is_defending:
        print("left click")
        atk_duration = 0.15  # 0.15 seconds
        if aim.length() > 0:
            atk_direction = aim.normalize()

    # Draw attack hitbox
    if atk_duration > 0:
        reach = 25
        atk_position = player_center + (atk_direction * reach)

        pygame.draw.rect(screen,
                         "black",
                         (atk_position.x - (ATK_WIDTH/2),
                          atk_position.y - (ATK_HEIGHT/2),
                          ATK_WIDTH,
                          ATK_HEIGHT))
        atk_duration -= d_time

    if mouse_click[2] and atk_duration <= 0:
        is_defending = True
        print("right click")

        if aim.length() > 0:
            reach = 20
            def_direction = aim.normalize()
            def_position = player_center + (def_direction * reach)

            pygame.draw.rect(screen,
                             "black",
                             (def_position.x - (ATK_WIDTH / 2),
                              def_position.y - (ATK_HEIGHT / 2),
                              SHIELD_WIDTH,
                              SHIELD_HEIGHT))

    # UNNECESSARY CENTER CLICK
    # if mouse_click[1]:
    #     print("center click")

    pygame.display.flip()

pygame.quit()

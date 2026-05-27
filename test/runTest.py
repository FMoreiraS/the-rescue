import pygame

pygame.init()
clock = pygame.time.Clock()
# delta_time = clock / 1000
win_size = [float(600), float(600)]
# win_real_size = [win_size[0] - 5, win_size[1] - 5]
win_real_width = win_size[0] - 5
win_real_height = win_size[1] - 12
screen = pygame.display.set_mode(win_size)
running = True
player_position = pygame.Vector2(0, 0)
# player_position = pygame.Vector2(5, 5)
player_speed = 300

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("ivory")

    # player = pygame.draw.circle(screen, "red", player_position, 10)
    player = pygame.draw.rect(screen, "red", (player_position.x, player_position.y, 10, 10))

    keys = pygame.key.get_pressed()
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
        # print("move right")
        print('player position:', player_position.xy)
        if player_position.x < win_real_width:
            player_position.x += player_speed * d_time

    mouse_click = pygame.mouse.get_pressed(3)
    if mouse_click[0]:
        print("left click")
    if mouse_click[1]:
        print("center click")
    if mouse_click[2]:
        print("right click")

    # Set up show actual mouse position
    # mouse = pygame.mouse
    # mouse_position = mouse.get_pos()
    # pygame.draw.circle(screen, "red", mouse_position, 5)
    # print("mouse position: ", mouse_position)


    pygame.display.flip()
    d_time = clock.tick(60) / 1000  # Delta time suggestion

pygame.quit()
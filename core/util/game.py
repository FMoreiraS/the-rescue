import pygame
from core.util import constants as consts
from core.characters.player import Player
from core.util.level import Level


class Game:

    def __init__(self):
        # pygame setup
        pygame.init()
        self.clock = pygame.time.Clock()
        self.win_size = consts.WIN_SIZE
        self.screen = pygame.display.set_mode(self.win_size)
        pygame.display.set_caption("The Fortress")

        self.running = True

        # Define player as global in the game
        self.player = Player(self.win_size[0]/2, self.win_size[1]/2)

        self.current_level_index = 1
        self.level = Level(self.current_level_index)

    def run(self):

        while self.running:
            # Delta time to make the screen updates related to a time
            # in seconds, not frame-rate dependent
            delta_time = self.clock.tick(60) / 1000

            self.screen.fill("ivory")
            self._handle_events()

            keys = pygame.key.get_pressed()
            mouse_click = pygame.mouse.get_pressed(3)
            mouse_pos = pygame.mouse.get_pos()

            self.player.handle_inputs(keys, mouse_click, mouse_pos, delta_time)

            self._update(delta_time)
            self._render()

            # if menu_return:
            #     print("Game started.")
            # else:
            #     running = False
            #     pygame.quit()
            #     # quit
            #     # sys.exit()
        pygame.quit()

    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def _update(self, delta_time):
        self.player.update(delta_time)
        self.level.update(self.player, delta_time)

        total_levels = 3
        if len(self.level.active_enemies) == 0:
            if self.current_level_index < total_levels:
                self.current_level_index += 1
                self.level = Level(self.current_level_index)
                print(f"Roof {self.current_level_index} finished! Advancing to the next level...")
            else:
                print("Victory! Zyron is defeated and you can rescue Lily.")


    # Function to put all the images on the screen
    def _render(self):
        self.level.draw(self.screen)
        self.player.draw(self.screen)
        player_center = self.player.get_center()

        if self.player.atk_duration > 0:
            weapon_reach = 25
            atk_position = player_center + (self.player.atk_direction * weapon_reach)
            # Draws attack hitbox
            atk_width = consts.ATK_WIDTH
            atk_height = consts.ATK_HEIGHT
            pygame.draw.rect(self.screen,
                             "black",
                             (atk_position.x - (atk_width / 2),
                              atk_position.y - (atk_height / 2),
                              atk_width,
                              atk_height))
        elif self.player.is_defending:
            shield_reach = 20
            shield_position = player_center + (self.player.def_direction * shield_reach)
            def_width = consts.DEF_WIDTH
            def_height = consts.DEF_HEIGHT

            pygame.draw.rect(self.screen,
                             "blue",
                             (shield_position.x - (def_width / 2),
                             shield_position.y - (def_height / 2),
                             def_width,
                             def_height))

        pygame.display.flip()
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

        # Font for UI
        self.font = pygame.font.SysFont("Arial", 40)
        self.subfont = pygame.font.SysFont("Arial", 24)

        # Define player as global in the game
        self.player = Player(consts.START_POINT_LV1[0], consts.START_POINT_LV1[1])
        self.current_level_index = 1
        self.level = Level(self.current_level_index)
        self.state = 'PLAYING'

        # self.reset_game()

    def run(self):
        while self.running:
            # Delta time to make the screen updates related to a time
            # in seconds, not frame-rate dependent
            delta_time = self.clock.tick(60) / 1000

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

    def reset_game(self):
        # Define player as global in the game
        self.player = Player(consts.START_POINT_LV1[0], consts.START_POINT_LV1[1])
        self.current_level_index = 1
        self.level = Level(self.current_level_index)
        self.state = 'PLAYING'

    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            # Check for input when the game is over
            if self.state == "GAME_OVER" and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    self.reset_game()

    def _update(self, delta_time):
        if self.state == 'PLAYING':
            self.player.update(delta_time)
            self.level.update(self.player, delta_time)

            if self.player.hp <= 0:
                print('Player died')
                self.state = 'GAME_OVER'

            total_levels = 3
            if self.level.check_next_floor_trigger(self.player):
                if self.current_level_index < total_levels:
                    self.current_level_index += 1
                    print(f"Player is advancing to floor {self.current_level_index}")
                    # Level is re-instantiated to bring a new floor layout.
                    self.level = Level(self.current_level_index)
                    # Player's position must be updated for the next floor
                    self.player.position = pygame.Vector2(consts.START_POINT_LV1)
                    self.player.rect.topleft = self.player.position
                else:
                    self.state = 'VICTORY'
                    print("Victory! Zyron is defeated and you can rescue Lily.")

    # Function to put all the images on the screen
    def _render(self):
        self.screen.fill("ivory")
        self.level.draw(self.screen)
        self.player.draw(self.screen)

        player_center = self.player.get_center()

        if self.state == 'PLAYING':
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
                pygame.draw.rect(self.screen,
                                 "blue",
                                 self.player.shield_rect)
        elif self.state == "GAME_OVER":
            self._render_game_over_screen()
        elif self.state == "VICTORY":
            self._render_victory_screen()

        pygame.display.flip()

    def _render_game_over_screen(self):
        """Draws a dark overlay and Game Over messages."""
        # Create a semi-transparent surface for a dark tint effect
        overlay = pygame.Surface((self.win_size[0], self.win_size[1]), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))  # Black with 180 alpha opacity
        self.screen.blit(overlay, (0, 0))

        # Render "GAME OVER" text
        text_surface = self.font.render("GAME OVER", True, "red")
        text_rect = text_surface.get_rect(center=(self.win_size[0] / 2, self.win_size[1] / 2 - 30))
        self.screen.blit(text_surface, text_rect)

        # Render "Press R to Restart" subtext
        sub_surface = self.subfont.render("Press 'R' to Restart", True, "white")
        sub_rect = sub_surface.get_rect(center=(self.win_size[0] / 2, self.win_size[1] / 2 + 30))
        self.screen.blit(sub_surface, sub_rect)

    def _render_victory_screen(self):
        """Draws a celebration victory overlay."""
        overlay = pygame.Surface((self.win_size[0], self.win_size[1]), pygame.SRCALPHA)
        overlay.fill((20, 50, 20, 200))  # Dark green translucent tint
        self.screen.blit(overlay, (0, 0))

        text_surface = self.font.render("VICTORY!", True, "gold")
        text_rect = text_surface.get_rect(center=(self.win_size[0] / 2, self.win_size[1] / 2))
        self.screen.blit(text_surface, text_rect)

        pygame.display.flip()
import pygame

from core.util.hud import Hud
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
        self.state = 'WAITING'

        self.hud = Hud('././assets/health_bar.png', 1, 9)

    def run(self):
        while self.running:
            # Delta time to make the screen updates related to a time
            # in seconds, not frame-rate dependent
            delta_time = self.clock.tick(60) / 1000

            self._handle_events()
            self._update(delta_time)
            self._render()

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

            # Waits player press space to start the game
            if self.state == "WAITING" and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.state = 'PLAYING'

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

        if self.state == 'WAITING':
            self._render_home_screen()

        if self.state == 'PLAYING':
            if self.player.atk_duration > 0:
                weapon_reach = 25
                player_center = self.player.get_center()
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

        if self.state == 'PLAYING' or self.state == 'GAME_OVER':
            self.hud.draw(self.screen, self.player)

        if self.state == "GAME_OVER":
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

    # Draws the initial screen
    def _render_home_screen(self):
        image = pygame.Surface((self.win_size[0], self.win_size[1]))
        image.fill((10, 10, 10))  # Dark gray
        self.screen.blit(image, (0, 0))

        # Render the game's name
        text_surface = self.font.render("The Fortress", True, "white")
        text_rect = text_surface.get_rect(center=(self.win_size[0] / 2, self.win_size[1] / 2 - 20))
        self.screen.blit(text_surface, text_rect)

        # Render game's controls subtext
        movement_text = 'Movement: A, W, S, D'
        atk_text = 'Attack: left click'
        def_text = 'Defense: right click'
        aim_text = 'Move the mouse to direct attack and defense'
        start_text = 'Press SPACE to start'
        sub_surface1 = self.subfont.render(movement_text, True, "white")
        sub_surface2 = self.subfont.render(atk_text, True, "white")
        sub_surface3 = self.subfont.render(def_text, True, "white")
        sub_surface4 = self.subfont.render(aim_text, True, "white")
        sub_surface5 = self.subfont.render(start_text, True, "white")
        sub_rect1 = sub_surface1.get_rect(center=(self.win_size[0] / 2, self.win_size[1] / 2 + 30))
        sub_rect2 = sub_surface2.get_rect(center=(self.win_size[0] / 2, self.win_size[1] / 2 + 60))
        sub_rect3 = sub_surface3.get_rect(center=(self.win_size[0] / 2, self.win_size[1] / 2 + 90))
        sub_rect4 = sub_surface4.get_rect(center=(self.win_size[0] / 2, self.win_size[1] / 2 + 120))
        sub_rect5 = sub_surface5.get_rect(center=(self.win_size[0] / 2, self.win_size[1] / 2 + 150))
        self.screen.blit(sub_surface1, sub_rect1)
        self.screen.blit(sub_surface2, sub_rect2)
        self.screen.blit(sub_surface3, sub_rect3)
        self.screen.blit(sub_surface4, sub_rect4)
        self.screen.blit(sub_surface5, sub_rect5)

        pygame.display.flip()
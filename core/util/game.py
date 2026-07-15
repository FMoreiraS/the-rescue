import pygame

from core.util.cutscene import Cutscene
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
        # pygame.display.set_caption("The Fortress")
        pygame.display.set_caption("O Resgate")

        # Font for UI
        # self.font = pygame.font.SysFont("Arial", 40)
        self.font = pygame.font.SysFont("Arial", 64)
        self.subfont = pygame.font.SysFont("Arial", 24)

        # Player
        self.player = Player(consts.START_POINT_LV1[0], consts.START_POINT_LV1[1])
        # self.player = Player(consts.START_POINT_LV2.x, consts.START_POINT_LV2.y)  # test
        self.player.rect.topleft = self.player.position.x, self.player.position.y

        # Game flow core
        self.current_level_index = 1
        # self.current_level_index = 2 # test
        self.level = Level(self.current_level_index, self.player)
        self.running = True
        # self.state = 'WAITING'  # Default
        self.state = 'PLAYING'  # Test

        self.hud = Hud('././assets/health_bar.png', 1, 9)
        self.active_cutscene = None
        self.current_track = None

        # Story texts
        self.intro_text = consts.INTRO_TEXT_PT
        self.outro_text = consts.OUTRO_TEXT_PT

        # Transition attributes
        self.fade_surface = pygame.Surface(self.win_size)
        self.fade_mode = None
        self.fade_alpha = 0
        self.fade_target_state = None
        self.fade_speed = 255 / 2

    def run(self):
        while self.running:
            # Delta time to make the screen updates related to a time
            # in seconds, not frame-rate dependent
            delta_time = self.clock.tick(60) / 1000

            self._handle_events()
            self._update(delta_time)
            self._manage_soundtrack()
            self._update_transitions(delta_time)
            self._render()

        pygame.quit()

    def reset_game(self):
        # Define player as global in the game
        self.player = Player(consts.START_POINT_LV1[0], consts.START_POINT_LV1[1])
        self.current_level_index = 1
        self.level = Level(self.current_level_index, self.player)
        self.state = 'PLAYING'

    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            # Waits player press space to start the game
            if self.state == "WAITING" and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and self.fade_mode is None:
                    pygame.mixer.music.fadeout(2000)
                    self.fade_mode = 'OUT'
                    self.fade_target_state = 'INTRO'
                    self.active_cutscene = Cutscene(self.intro_text, 'PLAYING')

            # If a cutscene is active, the game waits player to press ENTER/RETURN
            # to advance, until slides end, changing the game's state
            if self.state in ('INTRO', 'OUTRO') and self.active_cutscene:
                transition = self.active_cutscene.handle_input(event)
                if transition:
                    self.state = transition
                    self.active_cutscene = None

            # Check for input when the game is over
            if ((self.state == "GAME_OVER" or self.state == "VICTORY")
                    and event.type == pygame.KEYDOWN):
                if event.key == pygame.K_q:
                    self.state = 'WAITING'
                    self.reset_game()
                if event.key == pygame.K_r:
                    self.reset_game()

    def _update(self, delta_time):
        if self.state == 'PLAYING':
            self.player.update(delta_time)
            self.level.update(delta_time)

            if self.player.hp <= 0:
                # print('Player died')
                self.state = 'GAME_OVER'

            total_levels = 2
            if self.level.check_level_completion_trigger():
                if self.current_level_index < total_levels:
                    self.current_level_index += 1
                    # print(f"Player is advancing to floor {self.current_level_index}")
                    # Level is re-instantiated to bring a new floor layout.
                    self.level = Level(self.current_level_index, self.player)
                    # Player's position must be updated for the next floor
                    self.player.position = pygame.Vector2(consts.START_POINT_LV2[0], consts.START_POINT_LV2[1])
                    self.player.rect.topleft = self.player.position
                else:
                    pygame.mixer.music.fadeout(2000)
                    self.fade_mode = 'OUT'
                    self.fade_target_state = 'OUTRO'
                    self.fade_speed = 255 / 2
                    self.active_cutscene = Cutscene(self.outro_text, 'VICTORY')
                    # print("Victory! Starting final cutscene.")

    # Function to put all the images on the screen
    def _render(self):
        # self.screen.fill("ivory")
        self.screen.fill(consts.FLOOR_COLOR)
        self.level.draw(self.screen)
        self.player.draw(self.screen)

        # Initial screen
        if self.state == 'WAITING':
            self._render_home_screen()

        # Player's HP bar
        if self.state == 'PLAYING' or self.state == 'GAME_OVER':
            self.hud.draw(self.screen, self.player)

        # Cutscenes
        elif self.state in ('INTRO', 'OUTRO') and self.active_cutscene:
            self.active_cutscene.draw(self.screen, self.win_size)

        # Player's sword or shield, if active
        if self.state == 'PLAYING':
            if self.player.atk_duration > 0:
                pygame.draw.rect(self.screen, "black", self.player.atk_rect)
            elif self.player.is_defending:
                pygame.draw.rect(self.screen, "blue", self.player.shield_rect)

        # Final screens
        if self.state == "GAME_OVER":
            self._render_game_over_screen()
        elif self.state == "VICTORY":
            self._render_final_screen()

        # Fading transition
        if self.fade_alpha > 0:
            self.fade_surface.set_alpha(round(self.fade_alpha))
            self.screen.blit(self.fade_surface, (0, 0))

        pygame.display.flip()

    def _render_game_over_screen(self):
        """Draws a dark overlay and Game Over messages."""
        # Create a semi-transparent surface for a dark tint effect
        overlay = pygame.Surface((self.win_size[0], self.win_size[1]), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))  # Black with 180 alpha opacity
        self.screen.blit(overlay, (0, 0))

        # Render "GAME OVER" text
        # text_surface = self.font.render("GAME OVER", True, "red")
        text_surface = self.font.render("FIM DE JOGO", True, "red")
        text_rect = text_surface.get_rect(center=(self.win_size[0] / 2, self.win_size[1] / 2 - 30))
        self.screen.blit(text_surface, text_rect)

        # Render "Press R to Restart" subtext
        # sub_surface = self.subfont.render("Press 'R' to Restart", True, "white")
        sub_surface = self.subfont.render("Pressione R para recomeçar", True, "white")
        sub_rect = sub_surface.get_rect(center=(self.win_size[0] / 2, self.win_size[1] / 2 + 40))
        self.screen.blit(sub_surface, sub_rect)

        sub_surface2 = self.subfont.render("Pressione Q para retornar ao menu", True, "white")
        sub_rect2 = sub_surface.get_rect(center=(self.win_size[0] / 2, self.win_size[1] / 2 + 80))
        self.screen.blit(sub_surface2, sub_rect2)

    def _render_final_screen(self):
        overlay = pygame.Surface((self.win_size[0], self.win_size[1]), pygame.SRCALPHA)
        # overlay.fill((60, 0, 0))
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))

        # text_surface = self.font.render("VITÓRIA!", True, "gold")
        # text_surface = self.font.render("OBRIGADO POR JOGAR", True, "white")
        text_surface = self.font.render("O RESGATE", True, "white")
        text_rect = text_surface.get_rect(center=(self.win_size[0] / 2, self.win_size[1] / 2 - 20))
        self.screen.blit(text_surface, text_rect)

        sub_surface = self.subfont.render("Pressione R para recomeçar", True, "white")
        # sub_rect = sub_surface.get_rect(center=(self.win_size[0] / 2, self.win_size[1] / 2 + 30))
        sub_rect = sub_surface.get_rect(center=(self.win_size[0] / 2, self.win_size[1] - 60))
        self.screen.blit(sub_surface, sub_rect)

        sub_surface2 = self.subfont.render("Pressione Q para voltar ao menu", True, "white")
        sub_rect2 = sub_surface.get_rect(center=(self.win_size[0] / 2, self.win_size[1] - 20))
        self.screen.blit(sub_surface2, sub_rect2)

    # Draws the initial screen
    def _render_home_screen(self):
        image = pygame.Surface((self.win_size[0], self.win_size[1]))
        image.fill((0, 0, 0))  # Dark gray
        self.screen.blit(image, (0, 0))

        # Render the game's name
        text_surface = self.font.render("O RESGATE", True, "white")
        text_rect = text_surface.get_rect(center=(self.win_size[0] / 2, self.win_size[1] / 2 - 30))
        self.screen.blit(text_surface, text_rect)

        # Render game's controls subtext
        movement_text = 'Movimento: A, W, S, D'
        atk_text = 'Ataque: clique esquerdo'
        def_text = 'Defesa: clique direito'
        aim_text = 'Mova o mouse para direcionar ataques e defesas'
        start_text = 'Pressione ESPAÇO para começar'

        sub_surface1 = self.subfont.render(movement_text, True, "white")
        sub_surface2 = self.subfont.render(atk_text, True, "white")
        sub_surface3 = self.subfont.render(def_text, True, "white")
        sub_surface4 = self.subfont.render(aim_text, True, "white")
        sub_surface5 = self.subfont.render(start_text, True, "white")

        sub_rect1 = sub_surface1.get_rect(center=(self.win_size[0] / 2, self.win_size[1] / 2 + 60))
        sub_rect2 = sub_surface2.get_rect(center=(self.win_size[0] / 2, self.win_size[1] / 2 + 100))
        sub_rect3 = sub_surface3.get_rect(center=(self.win_size[0] / 2, self.win_size[1] / 2 + 140))
        sub_rect4 = sub_surface4.get_rect(center=(self.win_size[0] / 2, self.win_size[1] / 2 + 180))
        sub_rect5 = sub_surface5.get_rect(center=(self.win_size[0] / 2, self.win_size[1] / 2 + 220))

        self.screen.blit(sub_surface1, sub_rect1)
        self.screen.blit(sub_surface2, sub_rect2)
        self.screen.blit(sub_surface3, sub_rect3)
        self.screen.blit(sub_surface4, sub_rect4)
        self.screen.blit(sub_surface5, sub_rect5)

    # Method to play the soundtrack according the game state
    def _manage_soundtrack(self):
        menu_track = 'Old Forest'
        intro_track = 'Echoes of Solitude (loop)'
        # level1_track = 'Epic Quest (loop)'
        level1_track = 'Stealthy Infiltration (loop)'
        # boss_track = 'Battle of the Skies (loop)'
        # boss_track = 'Epic Quest (loop)'
        # boss_track = 'Cursed Citadel'
        boss_track = 'Twilight of the Harbinger (loop)'
        death_sfx = 'Death'
        death_track = 'Cold Night'
        # outro_track = 'Astral Serenity (loop)'
        # outro_track = 'Snowfall'
        outro_track = 'Red Clouds'
        # outro_track = 'Birds Fly'

        base_path = '././assets/music/name.mp3'

        target_track = None
        if self.state == 'WAITING':
            target_track = base_path.replace('name', menu_track)
        elif self.state == 'INTRO':
            target_track = base_path.replace('name', intro_track)
        elif self.state == 'PLAYING':
            if self.level.level_number == 1:
                target_track = base_path.replace('name', level1_track)
            if self.level.level_number == 2:
                target_track = base_path.replace('name', boss_track)
        elif self.state == 'GAME_OVER':
            target_track = base_path.replace('name', death_sfx)
        elif self.state == 'OUTRO':
            target_track = base_path.replace('name', outro_track)

        # Guarantee that Pygame's mixer will load and play a track only if
        # there is a track changing.
        if target_track and self.current_track != target_track:
            self.current_track = target_track
            try:
                pygame.mixer.music.load(target_track)
                # Adding other file to play after death sound effect, because queue()
                # would not work if used before load()
                if self.state == 'GAME_OVER':
                    next_track = base_path.replace('name', death_track)
                    pygame.mixer.music.play(0)
                    pygame.mixer.music.queue(next_track, 'Cold Night.mp3', -1)
                    return
                # skipped_secs = 7.25 if self.state == 'WAITING' else 0  # skipping silent in track
                skipped_secs = 0
                if self.state == 'WAITING':
                    skipped_secs = 7.25
                elif self.state == 'INTRO':
                    skipped_secs = 2
                elif self.state == 'OUTRO':
                    skipped_secs = 6

                pygame.mixer.music.play(-1, skipped_secs)
            except pygame.error as e:
                print(f"Could not load audio track: {e}")

    # Manage the fade in/out effects
    def _update_transitions(self, delta_time):
        max_alpha = 255 if not self.fade_target_state == 'GAME_OVER' else 180
        if self.fade_mode == 'OUT':
            # Fading to black
            self.fade_alpha += self.fade_speed * delta_time
            # if self.fade_alpha == max_alpha/2: self.state = self.fade_target_state
            if self.fade_alpha >= max_alpha:
                self.fade_alpha = max_alpha
                # Screen is completely black! Now safely swap the underlying game state
                self.state = self.fade_target_state
                # Immediately begin fading back in to show the new screen
                self.fade_mode = 'IN'

        elif self.fade_mode == 'IN':
            # Fading from black back to visible
            self.fade_alpha -= self.fade_speed * delta_time
            if self.fade_alpha == max_alpha/2: self.state = self.fade_target_state
            if self.fade_alpha <= 0:
                self.fade_alpha = 0
                self.fade_mode = None

import pygame.image
from pygame import Surface, Rect
from pygame.font import Font

from core.util.Constants import WIN_WIDTH, RED, WHITE  #, MENU_OPTION


class Menu:
    def __init__(self, window):
        self.window = window
        # self.surf = pygame.image.load('./assets/menuBg.png').convert_alpha()
        self.surf = window.fill(WHITE)
        self.rect = self.surf.get_rect(left=0, top=0)

    def run(self):
        # menu_option = 0
        # pygame.mixer_music.load('./assets/music/menu.mp3')
        # pygame.mixer_music.play(-1)
        while True:
            # DRAW IMAGES
            self.window.blit(source=self.surf, dest=self.rect)
            self.draw_text(50, "The", RED, ((WIN_WIDTH / 2), 70))
            self.draw_text(50, "Fortress", RED, ((WIN_WIDTH / 2), 120))
            #
            # for i in range(len(MENU_OPTION)):
            #     if i == menu_option:
            #         self.menu_text(20, MENU_OPTION[i], RED, ((WIN_WIDTH / 2), 200 + 25 * i))
            #     else:
            #         self.menu_text(20, MENU_OPTION[i], WHITE, ((WIN_WIDTH / 2), 200 + 25 * i))
            pygame.display.flip()

            # Check for all events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()  # Close Window
                    quit()  # end pygame
                # Space starts the game
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        return True
            # return False

    def draw_text(self, text_size: int, text: str, text_color: tuple, text_center_pos: tuple):
        text_font: Font = pygame.font.SysFont(name="Lucida Sans Typewriter", size=text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(center=text_center_pos)
        self.window.blit(source=text_surf, dest=text_rect)

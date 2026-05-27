import pygame, menu
from core.util import constants as consts


class Game:

    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode(size=(consts.WIN_WIDTH, consts.WIN_HEIGHT))
        pass

    def run(self):

        menu = Menu.Menu(self.window)
        menu_option = menu.run()
        running = True

        while running:
            menu_return = menu.run()

            if menu_return:
                print("Game started.")
            else:
                running = False
                pygame.quit()
                # quit
                # sys.exit()


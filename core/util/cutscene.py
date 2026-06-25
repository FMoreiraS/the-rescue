import pygame

class Cutscene:
    def __init__(self, slides: list[str], next_state: str):
        self.slides = slides
        self.next_state = next_state  # The state the game goes to after the cutscene ends
        self.current_slide_index = 0

        self.font = pygame.font.SysFont("Arial", 28)
        self.prompt_font = pygame.font.SysFont("Arial", 18)

    def handle_input(self, event):
        # Advances the slide on keypress. Returns the next game state if finished
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_RETURN):
                self.current_slide_index += 1

                # If we ran out of slides, return the target state to transition the game
                if self.current_slide_index >= len(self.slides):
                    return self.next_state
        return None

    # Draws the text centered on a black background
    def draw(self, screen: pygame.Surface, win_size: tuple[int, int]):
        screen.fill((10, 10, 10))  # Black background

        # Split text by newlines to handle multiple lines per slide nicely
        lines = self.slides[self.current_slide_index].split('\n')

        # Calculate total height of the block of text to center it vertically
        line_height = 36
        total_height = len(lines) * line_height
        start_y = (win_size[1] / 2) - (total_height / 2)

        # Render each line centered horizontally
        for i, line in enumerate(lines):
            text_surface = self.font.render(line, True, "white")
            text_rect = text_surface.get_rect(center=(win_size[0] / 2, start_y + (i * line_height)))
            screen.blit(text_surface, text_rect)

        # Draw a tiny dynamic prompt in the bottom right corner
        prompt_surface = self.prompt_font.render("Press SPACE to continue", True, "gray")
        prompt_rect = prompt_surface.get_rect(bottomright=(win_size[0] - 30, win_size[1] - 30))
        screen.blit(prompt_surface, prompt_rect)
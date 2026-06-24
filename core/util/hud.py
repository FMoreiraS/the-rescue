import pygame

class Hud:
    def __init__(self, path, columns, rows):
        self.sheet = pygame.image.load(path).convert_alpha()
        self.frames = []

        self.frame_width = self.sheet.get_width()
        # self.frame_height = self.sheet.get_height()
        self.frame_height = 16  # pixels

        for row in range(rows):
            for col in range(columns):
                rect = pygame.Rect(
                    col * self.frame_width,
                    row * self.frame_height,
                    self.frame_width,
                    self.frame_height
                )
                frame_surface = self.sheet.subsurface(rect)
                # If the bar is tiny, it can be scaled
                scaled_surface = pygame.transform.scale(
                    frame_surface,
                    (self.frame_width * 2, self.frame_height * 2))
                self.frames.append(scaled_surface)
                # self.frames.append(frame_surface)

        self.total_frames = len(self.frames)

    def draw(self, screen, player):
        max_hp = 8

        # health_ratio = max(0.0, min(1.0, player.hp / max_hp))
        health_ratio = player.hp / max_hp
        # If we use the original image, with many frames (for animation), we
        # would need to select frames, rather than calculating. The original
        # image must be edited, to contain just the frames with different
        # health ratios.
        frame_index = int((1 - health_ratio) * (self.total_frames - 1))
        # Ensuring the index is within limits
        frame_index = max(0, min(self.total_frames - 1, frame_index))

        screen.blit(self.frames[frame_index], (10, 5))
import pygame
from pygame.sprite import Sprite


class Bullet(Sprite):
    """Gəmidən atılan güllələri idarə edən sinif."""

    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.color = self.settings.bullet_color

        # Düzbucaqlını (0, 0)-da yaradıb sonra gəminin üstünə qoyuruq
        self.rect = pygame.Rect(0, 0, self.settings.bullet_width,
                                self.settings.bullet_height)
        self.rect.midtop = ai_game.ship.rect.midtop

        self.y = float(self.rect.y)

    def update(self):
        """Güllə yuxarı hərəkət edir."""
        self.y -= self.settings.bullet_speed
        self.rect.y = self.y

    def draw_bullet(self):
        pygame.draw.rect(self.screen, self.color, self.rect)

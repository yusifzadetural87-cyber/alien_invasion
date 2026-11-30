import pygame
from pygame.sprite import Sprite


class Alien(Sprite):
    """Donanmadakı tək bir yadplanetlini təmsil edən sinif."""

    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        self.image = self._make_image()
        self.rect = self.image.get_rect()

        # Başlanğıc mövqe: yuxarı sol küncə yaxın
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        self.x = float(self.rect.x)

    def _make_image(self):
        """Alieni özümüz çəkirik (şəkil faylı lazım deyil)."""
        image = pygame.Surface((50, 40), pygame.SRCALPHA)
        pygame.draw.ellipse(image, (120, 255, 120), (0, 6, 50, 28))     # bədən
        pygame.draw.circle(image, (0, 0, 0), (17, 18), 5)               # sol göz
        pygame.draw.circle(image, (0, 0, 0), (33, 18), 5)               # sağ göz
        pygame.draw.line(image, (120, 255, 120), (14, 8), (8, 0), 3)    # sol şüa
        pygame.draw.line(image, (120, 255, 120), (36, 8), (42, 0), 3)   # sağ şüa
        pygame.draw.line(image, (120, 255, 120), (12, 30), (8, 39), 3)  # sol ayaq
        pygame.draw.line(image, (120, 255, 120), (38, 30), (42, 39), 3) # sağ ayaq
        return image

    def check_edges(self):
        """Alien ekranın kənarındadırsa True qaytarır."""
        screen_rect = self.screen.get_rect()
        return self.rect.right >= screen_rect.right or self.rect.left <= 0

    def update(self):
        """Alieni sağa və ya sola hərəkət etdirir."""
        self.x += self.settings.alien_speed * self.settings.fleet_direction
        self.rect.x = self.x

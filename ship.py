import pygame
from pygame.sprite import Sprite


class Ship(Sprite):
    """Oyunçunun gəmisini idarə edən sinif."""

    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = ai_game.screen.get_rect()

        self.image = self._make_image()
        self.rect = self.image.get_rect()

        # Gəmini ekranın alt-ortasına qoyuruq
        self.rect.midbottom = self.screen_rect.midbottom

        # Rect yalnız tam ədəd saxlayır, ona görə dəqiq mövqeni float kimi saxlayırıq
        self.x = float(self.rect.x)

        # Hərəkət bayraqları
        self.moving_right = False
        self.moving_left = False

    def _make_image(self):
        """Şəkil faylı lazım olmasın deyə gəmini özümüz çəkirik."""
        image = pygame.Surface((60, 48), pygame.SRCALPHA)
        pygame.draw.polygon(image, (0, 190, 255),
                            [(30, 0), (60, 48), (30, 38), (0, 48)])
        pygame.draw.polygon(image, (255, 255, 255),
                            [(30, 12), (40, 34), (30, 30), (20, 34)])
        return image

    def update(self):
        """Gəminin mövqeyini bayraqlara görə yeniləyir (ekrandan çıxmasın)."""
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed
        self.rect.x = self.x

    def blitme(self):
        """Gəmini cari mövqedə çəkir."""
        self.screen.blit(self.image, self.rect)

    def center_ship(self):
        """Gəmini yenidən ekranın ortasına qaytarır."""
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)

import sys
from time import sleep

import pygame

from settings import Settings
from game_stats import GameStats
from scoreboard import Scoreboard
from button import Button
from ship import Ship
from bullet import Bullet
from alien import Alien


class AlienInvasion:
    """Oyunun əsas sinfi: bütün resursları və oyun dövrəsini idarə edir."""

    def __init__(self):
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Alien Invasion")

        self.stats = GameStats(self)
        self.sb = Scoreboard(self)

        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()
        self._create_fleet()

        self.play_button = Button(self, "Play")
        self.game_active = False        # oyun Play basılana qədər başlamır

    # ------------------------------------------------------------------
    # ƏSAS DÖVRƏ
    # ------------------------------------------------------------------
    def run_game(self):
        while True:
            self._check_events()
            if self.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()
            self._update_screen()
            self.clock.tick(60)         # saniyədə maksimum 60 kadr

    # ------------------------------------------------------------------
    # HADİSƏLƏR (klaviatura və siçan)
    # ------------------------------------------------------------------
    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self._quit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self._check_play_button(pygame.mouse.get_pos())

    def _check_keydown_events(self, event):
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()
        elif event.key == pygame.K_p and not self.game_active:
            self._start_game()
        elif event.key == pygame.K_q:
            self._quit()

    def _check_keyup_events(self, event):
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False

    def _check_play_button(self, mouse_pos):
        if self.play_button.rect.collidepoint(mouse_pos) and not self.game_active:
            self._start_game()

    def _quit(self):
        self.stats.save_high_score()
        pygame.quit()
        sys.exit()

    # ------------------------------------------------------------------
    # OYUNUN BAŞLAMASI
    # ------------------------------------------------------------------
    def _start_game(self):
        self.settings.initialize_dynamic_settings()
        self.stats.reset_stats()
        self.sb.prep_images()
        self.game_active = True

        self.bullets.empty()
        self.aliens.empty()
        self._create_fleet()
        self.ship.center_ship()

        pygame.mouse.set_visible(False)

    # ------------------------------------------------------------------
    # GÜLLƏLƏR
    # ------------------------------------------------------------------
    def _fire_bullet(self):
        if self.game_active and len(self.bullets) < self.settings.bullets_allowed:
            self.bullets.add(Bullet(self))

    def _update_bullets(self):
        self.bullets.update()

        # Ekrandan çıxan güllələri silirik
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)

        self._check_bullet_alien_collisions()

    def _check_bullet_alien_collisions(self):
        # True, True -> toqquşan həm güllə, həm də alien silinir
        collisions = pygame.sprite.groupcollide(
            self.bullets, self.aliens, True, True)

        if collisions:
            for hit_aliens in collisions.values():
                self.stats.score += self.settings.alien_points * len(hit_aliens)
            self.sb.prep_score()
            self.sb.check_high_score()

        # Bütün alienlər məhv olubsa -> yeni səviyyə
        if not self.aliens:
            self.bullets.empty()
            self._create_fleet()
            self.settings.increase_speed()

            self.stats.level += 1
            self.sb.prep_level()

    # ------------------------------------------------------------------
    # ALİENLƏR
    # ------------------------------------------------------------------
    def _create_fleet(self):
        """Alien donanmasını sətir-sətir yaradır."""
        self.settings.fleet_direction = 1      # donanma həmişə sağa başlayır
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size

        for row in range(self.settings.fleet_rows):
            current_x = alien_width
            current_y = 3 * alien_height + row * 2 * alien_height
            # Alien arasında bir alien genişliyi boşluq qoyuruq
            while current_x < (self.settings.screen_width - 2 * alien_width):
                self._create_alien(current_x, current_y)
                current_x += 2 * alien_width

    def _create_alien(self, x_position, y_position):
        new_alien = Alien(self)
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)

    def _update_aliens(self):
        self._check_fleet_edges()
        self.aliens.update()

        # Alien gəmiyə toxunsa -> gəmi itir
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()
            return

        self._check_aliens_bottom()

    def _check_fleet_edges(self):
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

    def _check_aliens_bottom(self):
        """Hər hansı alien ekranın altına çatıbsa, gəmi dəyibmiş kimi hesab olunur."""
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_height:
                self._ship_hit()
                break

    # ------------------------------------------------------------------
    # CAN İTİRMƏK VƏ OYUNUN BİTMƏSİ
    # ------------------------------------------------------------------
    def _ship_hit(self):
        self.stats.ships_left -= 1
        self.sb.prep_ships()

        if self.stats.ships_left > 0:
            self.bullets.empty()
            self.aliens.empty()
            self._create_fleet()
            self.ship.center_ship()
            sleep(0.5)                  # oyunçu nə baş verdiyini görsün
        else:
            self.game_active = False
            self.stats.save_high_score()
            pygame.mouse.set_visible(True)

    # ------------------------------------------------------------------
    # EKRANIN ÇƏKİLMƏSİ
    # ------------------------------------------------------------------
    def _update_screen(self):
        self.screen.fill(self.settings.bg_color)

        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.ship.blitme()
        self.aliens.draw(self.screen)

        self.sb.show_score()

        if not self.game_active:
            self.play_button.draw_button()

        pygame.display.flip()


if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()

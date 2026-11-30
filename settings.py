class Settings:
    """Oyunun bütün ayarlarını bir yerdə saxlayan sinif."""

    def __init__(self):
        # ---- Statik ayarlar (oyun boyu dəyişmir) ----
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (15, 15, 35)

        self.ship_limit = 3             # oyunçunun gəmi (can) sayı

        self.bullet_width = 5
        self.bullet_height = 18
        self.bullet_color = (255, 220, 60)
        self.bullets_allowed = 5        # ekranda eyni anda maksimum güllə sayı

        self.fleet_rows = 4             # donanmadakı sətir sayı
        self.fleet_drop_speed = 20      # kənara çatanda donanma neçə piksel enir

        self.speedup_scale = 1.15       # hər səviyyədə sürət artımı (+15%)
        self.score_scale = 1.5          # hər səviyyədə alien xalının artım əmsalı

        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        """Səviyyə ilə dəyişən ayarlar. Yeni oyun başlayanda sıfırlanır."""
        self.ship_speed = 6.0
        self.bullet_speed = 9.0
        self.alien_speed = 2.5
        self.fleet_direction = 1        # 1 = sağa, -1 = sola
        self.alien_points = 50

    def increase_speed(self):
        """Yeni səviyyəyə keçəndə sürətləri və xalı artırır."""
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale
        self.alien_points = int(self.alien_points * self.score_scale)

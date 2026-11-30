from pathlib import Path

# Rekord xalı oyun faylının yanındakı bu fayla yazılır
HIGH_SCORE_FILE = Path(__file__).with_name("high_score.txt")


class GameStats:
    """Oyunun statistikasını izləyir: xal, səviyyə, qalan gəmilər, rekord."""

    def __init__(self, ai_game):
        self.settings = ai_game.settings
        self.high_score = self._load_high_score()
        self.reset_stats()

    def reset_stats(self):
        """Hər yeni oyunun əvvəlində sıfırlanan dəyərlər."""
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1

    def _load_high_score(self):
        try:
            return int(HIGH_SCORE_FILE.read_text().strip())
        except (FileNotFoundError, ValueError):
            return 0

    def save_high_score(self):
        try:
            HIGH_SCORE_FILE.write_text(str(self.high_score))
        except OSError:
            pass  # fayla yaza bilmirsə oyun dayanmasın

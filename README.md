# 👾 Alien Invasion

A classic 2D arcade shooter built with **Python** and **Pygame**. Pilot your ship, blast the descending alien fleet, and survive as long as you can while the game gets faster and harder with every level.

> Homework 3 team project.

---

## Table of Contents

- [Features](#features)
- [Getting Started](#getting-started)
- [How to Play](#how-to-play)
- [Game Mechanics](#game-mechanics)
- [How It Works](#how-it-works)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Troubleshooting](#troubleshooting)
- [Future Improvements](#future-improvements)
- [Team](#team)
- [License](#license)

---

## Features

- **Smooth gameplay** at a steady 60 FPS
- **Progressive difficulty**: every cleared fleet speeds up the ship, bullets, and aliens by 15%
- **Score system** with increasing alien point values on each level
- **Persistent high score** saved between sessions
- **Lives system**: three ships, shown as icons in the top-left corner
- **Play button** and keyboard shortcuts for starting and quitting
- **No external assets needed**: the ship and aliens are drawn in code with Pygame's drawing tools, so the game runs right after cloning
- **Clean object-oriented design**: each game element lives in its own class and module

---

## Getting Started

### Requirements

- Python 3.8 or newer
- Pygame

### Installation

```bash
# 1. Clone the repository
git clone <your-repository-url>
cd alien_invasion

# 2. Install Pygame
pip install pygame

# 3. Run the game
python alien_invasion.py
```

---

## How to Play

Destroy every alien in the fleet before it reaches your ship or the bottom of the screen.

| Key / Action | Result |
|---|---|
| `←` / `→` | Move the ship left / right |
| `Space` | Fire a bullet |
| `P` or click **Play** | Start a new game |
| `Q` | Quit the game (high score is saved) |

---

## Game Mechanics

- **Fleet movement**: the alien fleet moves sideways. When any alien touches a screen edge, the whole fleet drops down and reverses direction.
- **Bullets**: you can have up to **5 bullets** on screen at once, so aim carefully.
- **Losing a life**: you lose one ship if an alien collides with your ship or reaches the bottom of the screen. When all 3 ships are gone, the game ends.
- **Leveling up**: destroying the whole fleet creates a new one and increases the difficulty.

| Setting | Starting value | Change per level |
|---|---|---|
| Ship speed | 6.0 | × 1.15 |
| Bullet speed | 9.0 | × 1.15 |
| Alien speed | 2.5 | × 1.15 |
| Points per alien | 50 | × 1.5 |

---

## How It Works

The `AlienInvasion` class in `alien_invasion.py` creates every game object and runs the main loop. Each frame does the following:

1. **Check events**: read keyboard and mouse input.
2. **Update objects** (only while the game is active): move the ship, bullets, and aliens.
3. **Handle collisions**: bullet vs. alien (score points) and alien vs. ship (lose a life).
4. **Redraw the screen**: draw the background, ship, bullets, aliens, scoreboard, and the Play button if the game is not running.
5. **Limit the frame rate** to 60 FPS.

A few implementation details worth knowing:

- **Sprites and groups**: `Ship`, `Bullet`, and `Alien` inherit from `pygame.sprite.Sprite`. Bullets and aliens are stored in `pygame.sprite.Group` objects, which makes updating, drawing, and collision detection simple.
- **Smooth movement**: Pygame's `Rect` only stores whole numbers, so each object also keeps its exact position as a float and copies it to the rect every frame.
- **Collision detection**: `groupcollide` removes both the bullet and the alien on a hit, and `spritecollideany` checks whether an alien touched the ship.
- **Dynamic difficulty**: settings that change per level are kept in `Settings.initialize_dynamic_settings()` and increased by `Settings.increase_speed()`.
- **High score persistence**: the record is read from and written to `high_score.txt`, and the game keeps running even if the file cannot be written.

---

## Project Structure

```
alien_invasion/
├── alien_invasion.py   # Main game class and game loop
├── settings.py         # All game settings (static and dynamic)
├── ship.py             # Player ship: drawing and movement
├── bullet.py           # Bullets fired by the ship
├── alien.py            # A single alien and its movement
├── button.py           # The "Play" button
├── game_stats.py       # Score, level, lives, and high-score storage
└── scoreboard.py       # On-screen score, level, high score, and lives
```

| File | Responsibility |
|---|---|
| `alien_invasion.py` | Creates all game objects, handles input events, collisions, fleet creation, and screen rendering |
| `settings.py` | Central place for screen size, colors, speeds, and difficulty scaling |
| `game_stats.py` | Tracks game statistics and saves the high score to `high_score.txt` |
| `scoreboard.py` | Renders the score, high score, level, and remaining ships |
| `ship.py`, `bullet.py`, `alien.py` | Sprite classes for the game objects |
| `button.py` | Draws the Play button and its label |

---

## Configuration

You can tune the game by editing the values in `settings.py`:

```python
self.screen_width = 1200     # window width
self.screen_height = 800     # window height
self.ship_limit = 3          # number of lives
self.bullets_allowed = 5     # max bullets on screen
self.fleet_rows = 4          # rows of aliens
self.speedup_scale = 1.15    # difficulty increase per level
self.score_scale = 1.5       # point value increase per level
```

The high score is stored in `high_score.txt` next to the game files. Delete this file to reset the record.

---

## Troubleshooting

| Problem | Solution |
|---|---|
| `ModuleNotFoundError: No module named 'pygame'` | Run `pip install pygame` |
| `python` command not found | Try `python3 alien_invasion.py` |
| Window is too big for your screen | Lower `screen_width` and `screen_height` in `settings.py` |
| Game does not respond to keys | Click the game window first so it has focus |

---

## Future Improvements

- Sound effects and background music
- Power-ups (rapid fire, shield, extra life)
- Different alien types and boss fights
- Pause menu and difficulty selection
- Online leaderboard
- Replace the drawn shapes with custom artwork

---

## Team

| # | Name |
|---|---|
| 1 | Turaldı Yusufzadə |
| 2 | Eşqin Hacıyev |
| 3 | Nurlan Abdullayev |
| 4 | Nigar Nuruzadə |
| 5 | Zahid Zeynalov |

---

## License

This project was created for educational purposes as part of a university course assignment. Feel free to use it as a learning resource.

---

Made with ❤️ using Python and Pygame.

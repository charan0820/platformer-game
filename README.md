# 🥷 Ninja Fury

A fast-paced 2D platformer built with Python and Pygame. Fight through 5 levels of enemies, dash past projectiles, and race against the clock to reach the end.


## 🎮 Gameplay

- Defeat all enemies in each level to advance to the next
- Dodge enemy projectiles — one hit and you're dead
- Use your **dash** to become temporarily invincible and close gaps fast
- Clear all 5 levels to win
- Your stats (kills, respawns, time per level) are saved to `game_summary.txt` on exit

---

## 🕹️ Controls

| Key | Action |
|-----|--------|
| `←` / `→` | Move left / right |
| `↑` | Jump (also enables wall jump) |
| `X` | Dash |
| `ESC` | Quit and save stats |

---

## ✨ Features

- **5 handcrafted levels** with tile-based maps (JSON format)
- **Animated sprites** — player has idle, run, jump, slide, and wall-slide states; enemies have idle and run animations
- **Enemy AI** — enemies patrol, detect the player, and shoot projectiles
- **Dash mechanic** — grants brief invincibility, letting you phase through projectiles
- **Wall jumping** — slide down walls and launch off them
- **Particle effects** — falling leaves, hit sparks, death particles
- **Parallax clouds** scrolling in the background
- **Screen shake** on player death
- **Smooth camera** that follows the player with lerp scrolling
- **Level transition** animations (circle wipe)
- **HUD** showing enemies killed, enemies remaining, current level, and a live timer
- **Win screen** on completing all levels
- **Post-game summary** written to `game_summary.txt` tracking kills, respawns, level times, and whether you beat the game
- **Background music** and sound effects (jump, dash, shoot, hit, ambience)
- **Pixel-style fonts** (PixelPurl and Broken Console Bold)

---

## 📁 Project Structure

```
ninja-fury/
├── menu.py               # Entry point — shows main menu, then launches Game
├── game.py               # Core game loop, rendering, input, HUD, level loading
├── editor.py             # Level editor
├── game_summary.txt      # Auto-generated on exit with run stats
│
├── scripts/
│   ├── entities.py       # PhysicsEntity base class, Player, Enemy
│   ├── tilemap.py        # Tile-based map loading, rendering, collision
│   ├── clouds.py         # Parallax scrolling cloud system
│   ├── particle.py       # Leaf and particle effects
│   ├── spark.py          # Spark effect on projectile hits / player death
│   └── utils.py          # Image loading helpers and Animation class
│
└── data/
    ├── music.wav          # Background music
    ├── fonts/             # PixelPurl.ttf, Broken Console Bold.ttf
    ├── sfx/               # jump, dash, hit, shoot, ambience sounds
    ├── images/
    │   ├── background.png
    │   ├── gun.png / projectile.png
    │   ├── clouds/        # cloud_1.png, cloud_2.png
    │   ├── entities/
    │   │   ├── player/    # idle (22 frames), run, jump, slide, wall_slide
    │   │   └── enemy/     # idle (16 frames), run (8 frames)
    │   ├── particles/     # leaf (18 frames), particle (4 frames)
    │   └── tiles/         # grass, stone, decor, large_decor, spawners
    ├── maps/              # Levels 0–4 (JSON)
    └── maps_new/          # Alternate/updated map versions
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Pygame

### Installation

```bash
pip install pygame
```

### Running the Game

```bash
python menu.py
```

This opens the main menu. Click **Start** to begin or **Quit to Desktop** to exit.

To launch directly into the game (skipping the menu):

```bash
python game.py
```

### Running the Level Editor

```bash
python editor.py
```

---

## 📊 Game Summary

On quitting (via `ESC` or closing the window), a `game_summary.txt` file is written with:

```
Level 1 time: 42 seconds
Level 2 time: 31 seconds
...
Total kills: 17
Total respawns: 3
Final level reached: 4
Congratulations! You beat the game!
```

---

## 🛠️ Built With

- [Python 3](https://www.python.org/)
- [Pygame](https://www.pygame.org/)

---

## 👤 Author

**Charan Bojja**
- GitHub: [github.com/charan0820](https://github.com/charan0820)
- LinkedIn: [linkedin.com/in/charan-bojja](https://www.linkedin.com/in/charan-bojja)
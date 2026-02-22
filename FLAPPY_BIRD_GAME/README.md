# 🐦 Flappy Bird

A Python remake of the classic **Flappy Bird** game built with **Pygame** by EKANK.

---

## 📸 Preview

Navigate the bird through gaps between pipes without hitting them or the ground!

---

## 🎮 How to Play

| Key | Action |
|-----|--------|
| `Space` or `↑` | Flap / Jump |
| `Esc` | Quit the game |

- Press **Space** or **↑** on the welcome screen to start
- Fly through the gaps between pipes to score points
- Hitting a pipe or the ground ends the game

---

## ✨ Features

- Smooth bird physics with gravity and flap mechanics
- Randomly generated pipe pairs with consistent gaps
- Live score display using sprite number images
- Sound effects: wing flap, point scored, and collision hit
- Welcome / "Get Ready" screen before each game
- Ground collision and pipe collision detection

---

## 🛠️ Requirements

- Python 3.x
- Pygame

Install Pygame with:

```bash
pip install pygame
```

---

## 🚀 Running the Game

```bash
python main.py
```

Make sure you run from the project root directory so the asset paths resolve correctly.

---

## 📁 Project Structure

```
Flappy_Bird/
│
├── main.py                  # Main game logic
│
└── gallery/
    ├── sprites/
    │   ├── bird.png         # Player sprite
    │   ├── background.png   # Background image
    │   ├── pipe.png         # Pipe sprite
    │   ├── base.png         # Ground sprite
    │   ├── message.png      # "Get Ready" screen
    │   └── 0-9.png          # Score digit sprites
    │
    └── audio/
        ├── wing.mp3         # Flap sound
        ├── point.mp3        # Score sound
        ├── hit.mp3          # Collision sound
        ├── die.mp3          # Death sound
        └── swoosh.mp3       # Swoosh sound
```

---

## ⚙️ Configuration

You can tweak these constants in `main.py`:

| Constant | Default | Description |
|----------|---------|-------------|
| `FPS` | `32` | Frames per second |
| `GAME_WIDTH` | `289` | Window width (px) |
| `GAME_HEIGHT` | `511` | Window height (px) |
| `pipeVelX` | `-4` | Pipe scroll speed |
| `gap` | `150` | Gap between pipes (px) |

---

## 👤 Author

Made by **Ekank**

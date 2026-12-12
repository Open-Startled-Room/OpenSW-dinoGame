# OpenSW-dinoGame

## Overview

A Python/Pygame runner game built by a five-member team for an Open Source Software course. Jump over obstacles, duck, and survive to earn points.

Features include scrolling terrain, cactus and bird obstacles, collision detection, score tracking, and restart. The best score is kept until the program closes.

## Screenshots

| Start | Gameplay | Game Over |
| --- | --- | --- |
| ![Start](docs/images/start.png) | ![Gameplay](docs/images/gameplay.png) | ![Game Over](docs/images/game-over.png) |

## Requirements

Tested with **Python 3.12.10** and **Pygame 2.6.1**. Pygame is the only external package required.

## Installation and Run

Install Python and Git, then run:

```bash
git clone https://github.com/Open-Startled-Room/OpenSW-dinoGame.git
cd OpenSW-dinoGame
python -m pip install -r requirements.txt
python main.py
```

Alternatively, download and extract the repository ZIP, open a terminal in that folder, and run the last two commands.

| Key | Action |
| --- | --- |
| Space | Start / Jump / Restart |
| Hold Down Arrow | Duck / Fall faster while airborne |
| Esc | Quit |

## Inspiration

Inspired by Google Chrome's Dinosaur Game.

Play the original by entering `chrome://dino` in Chrome, or try this [online version](https://dinosaur.game/) (third-party).

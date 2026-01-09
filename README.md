# SUNKEN TREASURE CHEST DEFENSE ULTRA

Sunken Treasure Chest Defense Ultra is a terminal and web-based game where you defend your treasure chest from waves of enemies using various weapons and strategies.

Demo video: https://www.youtube.com/watch?v=dQw4w9WgXcQ


Having Python 3.8+ installed, you can run the game in two different modes: terminal or web.
But before that, install the required dependencies:

```bash
pip install -r requirements.txt
```

## Terminal version

Make sure your terminal window is wide enough to accommodate the game display. Minimal recommended size is 100x30 characters.

In the root folder of the repository, run:

```bash
make cli
```

## Web version

In the root folder of the repository, run:

```bash
make web
```

Then open your browser and navigate to `http://localhost:8000`.

![Dude](src/web/static/assets/duuude.jpg)

## The AI

There is three differents AI that control the monsters

Runner AI: Go to the chest grab the treasure, go back to base
Smart AI : Same as runner but will avoid traps
Attack AI: If there is any buildings will try to destroy it
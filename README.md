# Turtle Catch 🐢

A small arcade game built with Python's `turtle` module. Steer a turtle around the arena, catch the ball, avoid the walls, and shoot the red enemy turtles.

<!-- Add a screenshot or GIF here: ![Gameplay](screenshot.png) -->

## Gameplay

- Your green turtle moves forward all the time, like in Snake.
- Catch the orange ball to score points. After each catch it appears at a new random position.
- Hitting the wall costs you points and sends you back to the center.
- Red turtles wander around the arena. Shoot them to score points, but touching one costs you points.
- There are 3 levels. Reach the target score of a level (10, 15, then 20 points) to move on; the score restarts from 0 each level.
- Every level has more and faster enemies. Complete all 3 levels to win.
- You lose if your score drops to -10.

### Scoring

| Event                  | Points |
|------------------------|--------|
| Catch the ball         | +1     |
| Shoot a red turtle     | +2     |
| Hit the wall           | -3     |
| Touch a red turtle     | -2     |

## Controls

| Key       | Action                            |
|-----------|-----------------------------------|
| ← / →     | Turn 15° left / right             |
| Space     | Shoot in the direction you face   |
| R         | Restart                           |

Click inside the game window first if the keys do not respond.

## Requirements

- Python 3.8 or newer
- `tkinter` (included with most Python installations; on some Linux distributions install it with `sudo apt install python3-tk`)

No other dependencies.

## Run

```bash
python turtle_game.py
```

## Configuration

All game settings are constants at the top of `turtle_game.py`:

| Constant           | Meaning                                  |
|--------------------|------------------------------------------|
| `SPEED`            | Player speed (pixels per frame)          |
| `TURN_ANGLE`       | Degrees turned per key press             |
| `LEVELS`           | Target score, enemy count and enemy speed for each level |
| `WALL_PENALTY`     | Points lost on hitting the wall          |
| `ENEMY_PENALTY`    | Points lost on touching an enemy         |
| `GAME_OVER_SCORE`  | Score at which the game ends             |

## Ideas for improvement

- Save and show a high score
- Sound effects
- Power-ups

## License

MIT — see [LICENSE](LICENSE).

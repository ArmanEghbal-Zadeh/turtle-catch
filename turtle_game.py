import turtle
import random

# ---------------- Game settings ----------------
BORDER = 270          # half the size of the play area
SPEED = 5             # player speed (pixels per frame)
TURN_ANGLE = 15       # degrees turned per Left/Right key press
BULLET_SPEED = 14
BALL_POINTS = 1       # points for catching the ball
WALL_PENALTY = 3      # penalty for hitting the wall
ENEMY_PENALTY = 2     # penalty for touching an enemy
ENEMY_KILL_POINTS = 2 # points for killing an enemy
GAME_OVER_SCORE = -10 # the game is lost when the score drops to this value
LEVEL_PAUSE_MS = 2000 # pause between levels
FRAME_MS = 30

# Each level: score needed to pass it, number of enemies, enemy speed.
# The score starts again from 0 at the beginning of every level.
LEVELS = [
    {"target": 10, "enemies": 3, "enemy_speed": 2},
    {"target": 15, "enemies": 5, "enemy_speed": 3},
    {"target": 20, "enemies": 7, "enemy_speed": 4},
]

# ---------------- Screen ----------------
screen = turtle.Screen()
screen.title("Turtle Catch")
screen.bgcolor("#f4f1de")
screen.setup(width=640, height=680)
screen.tracer(0)


def make_turtle(shape="turtle", color="green"):
    t = turtle.Turtle()
    t.penup()
    t.speed(0)
    t.shape(shape)
    t.color(color)
    return t


# Arena border
border = turtle.Turtle()
border.hideturtle()
border.speed(0)
border.color("#3d405b")
border.pensize(4)
border.penup()
border.goto(-BORDER, -BORDER)
border.pendown()
for _ in range(4):
    border.forward(BORDER * 2)
    border.left(90)

# Score display
pen = turtle.Turtle()
pen.hideturtle()
pen.penup()
pen.color("#3d405b")

# Center-screen message
msg = turtle.Turtle()
msg.hideturtle()
msg.penup()
msg.color("#e63946")

# Player
player = make_turtle("turtle", "#2a9d8f")
player.shapesize(1.5, 1.5)

# Ball
ball = make_turtle("circle", "#f4a261")
ball.shapesize(0.9, 0.9)

enemies = []
bullets = []
state = {
    "score": 0,
    "level": 0,       # index into LEVELS
    "over": False,    # game lost
    "won": False,     # all levels completed
    "paused": False,  # waiting between levels
    "gen": 0,         # incremented on restart to cancel pending timers
}


def active():
    """True while the game is actually being played."""
    return not (state["over"] or state["won"] or state["paused"])


def current_level():
    return LEVELS[state["level"]]


def update_score():
    level = current_level()
    pen.clear()
    pen.goto(0, BORDER + 35)
    pen.write(f"Level {state['level'] + 1}/{len(LEVELS)}    "
              f"Score: {state['score']}/{level['target']}",
              align="center", font=("Arial", 14, "bold"))
    pen.goto(0, BORDER + 12)
    pen.write("Left/Right: turn | Space: shoot | R: restart",
              align="center", font=("Arial", 10, "normal"))


def random_point(margin=40):
    limit = BORDER - margin
    return random.randint(-limit, limit), random.randint(-limit, limit)


def place_ball():
    while True:
        x, y = random_point()
        if player.distance(x, y) > 80:
            ball.goto(x, y)
            return


def spawn_enemy():
    e = make_turtle("turtle", "#d62828")
    e.shapesize(1.3, 1.3)
    while True:
        x, y = random_point()
        if player.distance(x, y) > 150:
            break
    e.goto(x, y)
    e.setheading(random.randint(0, 359))
    enemies.append(e)


def reset_player():
    player.goto(0, 0)
    player.setheading(0)


def remove_turtle(t, collection):
    t.hideturtle()
    t.goto(1000, 1000)
    if t in collection:
        collection.remove(t)


def clear_arena():
    for b in bullets[:]:
        remove_turtle(b, bullets)
    for e in enemies[:]:
        remove_turtle(e, enemies)


def start_level(index):
    """Set up a fresh arena for the given level."""
    msg.clear()
    clear_arena()
    state["level"] = index
    state["score"] = 0
    state["paused"] = False
    reset_player()
    place_ball()
    for _ in range(current_level()["enemies"]):
        spawn_enemy()
    update_score()


def restart():
    """Start the whole game again from level 1."""
    state["gen"] += 1
    state["over"] = False
    state["won"] = False
    start_level(0)


def game_over():
    state["over"] = True
    msg.color("#e63946")
    msg.goto(0, -30)
    msg.write("GAME OVER\nPress R to try again", align="center",
              font=("Arial", 26, "bold"))


def win_game():
    state["won"] = True
    clear_arena()
    msg.color("#2a9d8f")
    msg.goto(0, -50)
    msg.write("YOU WIN!\nAll 3 levels completed.\nPress R to play again",
              align="center", font=("Arial", 24, "bold"))


def level_complete():
    if state["level"] == len(LEVELS) - 1:
        win_game()
        return
    state["paused"] = True
    finished = state["level"] + 1
    msg.color("#2a9d8f")
    msg.goto(0, -30)
    msg.write(f"Level {finished} complete!\nGet ready for level {finished + 1}...",
              align="center", font=("Arial", 22, "bold"))
    gen = state["gen"]

    def next_level():
        # Ignore the timer if the game was restarted in the meantime
        if state["gen"] == gen and state["paused"]:
            start_level(finished)

    screen.ontimer(next_level, LEVEL_PAUSE_MS)


def add_score(points):
    state["score"] += points
    update_score()
    if state["score"] >= current_level()["target"]:
        level_complete()
    elif state["score"] <= GAME_OVER_SCORE:
        game_over()


# ---------------- Controls ----------------
def turn_left():
    if active():
        player.left(TURN_ANGLE)


def turn_right():
    if active():
        player.right(TURN_ANGLE)


def shoot():
    if not active() or len(bullets) >= 5:
        return
    b = make_turtle("circle", "#264653")
    b.shapesize(0.4, 0.4)
    b.goto(player.xcor(), player.ycor())
    b.setheading(player.heading())
    bullets.append(b)


screen.listen()
screen.onkeypress(turn_left, "Left")
screen.onkeypress(turn_right, "Right")
screen.onkeypress(shoot, "space")
screen.onkeypress(restart, "r")
screen.onkeypress(restart, "R")


# ---------------- Main game loop ----------------
def move_enemies():
    enemy_speed = current_level()["enemy_speed"]
    for e in enemies:
        if random.random() < 0.02:
            e.setheading(e.heading() + random.randint(-60, 60))
        e.forward(enemy_speed)
        # turn back from the wall
        if abs(e.xcor()) > BORDER - 15 or abs(e.ycor()) > BORDER - 15:
            e.setheading(e.towards(0, 0) + random.randint(-30, 30))
            e.forward(enemy_speed * 2)


def move_bullets():
    for b in bullets[:]:
        b.forward(BULLET_SPEED)
        if abs(b.xcor()) > BORDER or abs(b.ycor()) > BORDER:
            remove_turtle(b, bullets)
            continue
        for e in enemies[:]:
            if b.distance(e) < 22:
                remove_turtle(b, bullets)
                remove_turtle(e, enemies)
                add_score(ENEMY_KILL_POINTS)
                if active():
                    spawn_enemy()
                break
        if not active():
            return


def game_loop():
    if active():
        player.forward(SPEED)

        # wall collision
        if abs(player.xcor()) > BORDER or abs(player.ycor()) > BORDER:
            reset_player()
            add_score(-WALL_PENALTY)

        # catching the ball
        if active() and player.distance(ball) < 22:
            add_score(BALL_POINTS)
            if active():
                place_ball()

        if active():
            move_enemies()
            move_bullets()

        # enemy collision
        for e in enemies[:]:
            if active() and player.distance(e) < 25:
                remove_turtle(e, enemies)
                add_score(-ENEMY_PENALTY)
                if active():
                    spawn_enemy()

    screen.update()
    screen.ontimer(game_loop, FRAME_MS)


restart()
game_loop()
screen.mainloop()

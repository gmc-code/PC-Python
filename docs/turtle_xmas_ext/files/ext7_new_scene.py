import turtle
import random

# ---------- set up the screen ----------
screen = turtle.Screen()
screen.setup(700, 700)            # window size in pixels
screen.title("Christmas Scene")
screen.bgcolor("midnightblue")
screen.tracer(0)                  # draw everything at once (see screen.update())

# ---------- set up the turtle ----------
t = turtle.Turtle()
t.speed(0)                        # 0 = fastest
t.hideturtle()

# ---------- colour lists ----------
BALL_COLOURS = ["red", "gold", "deepskyblue", "magenta", "orange", "white"]
BOX_COLOURS = ["red", "royalblue", "purple", "seagreen", "orange", "deeppink"]
RIBBON_COLOURS = ["gold", "white", "lime", "silver"]

# ---------- areas: where each kind of thing must fit ----------
TREE_LEFT, TREE_RIGHT, TREE_BOTTOM, TREE_TOP = -340, 60, -200, -175
SNOWMAN_LEFT, SNOWMAN_RIGHT, SNOWMAN_BOTTOM, SNOWMAN_TOP = 90, 340, -235, -195
PRESENT_LEFT, PRESENT_RIGHT, PRESENT_BOTTOM, PRESENT_TOP = -330, 270, -330, -255

# ---------- functions ----------

def rectangle(x, y, width, height, colour):
    # draws a filled rectangle with its bottom-left corner at (x, y)
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.color(colour)
    t.begin_fill()
    t.pendown()
    for i in range(2):
        t.forward(width)
        t.left(90)
        t.forward(height)
        t.left(90)
    t.end_fill()

def triangle(x, y, width, height, colour):
    # draws a filled triangle with its bottom-middle at (x, y)
    t.penup()
    t.goto(x - width / 2, y)
    t.color(colour)
    t.begin_fill()
    t.pendown()
    t.goto(x + width / 2, y)
    t.goto(x, y + height)
    t.goto(x - width / 2, y)
    t.end_fill()

def ball(x, y, size, colour):
    # a Christmas ball is just a big dot
    t.penup()
    t.goto(x, y)
    t.dot(size, colour)

def star(x, y, side, colour):
    # a 5-pointed star; (x, y) is its top point
    t.penup()
    t.goto(x, y)
    t.setheading(-72)                 # face down-right so the star is upright
    t.color(colour)
    t.begin_fill()
    t.pendown()
    for i in range(5):
        t.forward(side)
        t.left(72)                    # inner corner
        t.forward(side)
        t.right(144)                  # star point
    t.end_fill()

def present(x, y, size, box_colour, ribbon_colour):
    # a square box with a ribbon cross and a bow on top
    # the ribbon and bow grow and shrink with the size of the box
    ribbon = size / 6                # ribbon width
    bow = size / 4                   # bow dot size
    rectangle(x, y, size, size, box_colour)
    rectangle(x + size / 2 - ribbon / 2, y, ribbon, size, ribbon_colour)
    rectangle(x, y + size / 2 - ribbon / 2, size, ribbon, ribbon_colour)
    ball(x + size / 2 - bow / 2, y + size + bow / 3, bow, ribbon_colour)
    ball(x + size / 2 + bow / 2, y + size + bow / 3, bow, ribbon_colour)

def snowball(x, y, radius):
    # a white circle sitting on the point (x, y)
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.color("white")
    t.begin_fill()
    t.pendown()
    t.circle(radius)
    t.end_fill()

def tree(x, y, s):
    # a decorated Christmas tree; (x, y) is the bottom-middle of the trunk
    # s is the scale: 1 = full size, 0.5 = half size
    rectangle(x - 20 * s, y, 40 * s, 45 * s, "saddlebrown")      # trunk
    triangle(x, y + 40 * s, 260 * s, 110 * s, "darkgreen")       # bottom layer
    triangle(x, y + 110 * s, 210 * s, 100 * s, "forestgreen")    # middle layer
    triangle(x, y + 180 * s, 160 * s, 110 * s, "green")          # top layer
    star(x, y + 323 * s, 19 * s, "gold")                         # star on top
    ball(x - 70 * s, y + 60 * s, 18 * s, random.choice(BALL_COLOURS))
    ball(x - 20 * s, y + 80 * s, 18 * s, random.choice(BALL_COLOURS))
    ball(x + 40 * s, y + 65 * s, 18 * s, random.choice(BALL_COLOURS))
    ball(x + 80 * s, y + 50 * s, 18 * s, random.choice(BALL_COLOURS))
    ball(x - 50 * s, y + 130 * s, 18 * s, random.choice(BALL_COLOURS))
    ball(x + 5 * s, y + 145 * s, 18 * s, random.choice(BALL_COLOURS))
    ball(x + 55 * s, y + 125 * s, 18 * s, random.choice(BALL_COLOURS))
    ball(x - 30 * s, y + 205 * s, 16 * s, random.choice(BALL_COLOURS))
    ball(x + 20 * s, y + 215 * s, 16 * s, random.choice(BALL_COLOURS))
    ball(x - 5 * s, y + 255 * s, 14 * s, random.choice(BALL_COLOURS))

def snowman(x, y, s):
    # a snowman; (x, y) is the bottom-middle of his body
    # s is the scale: 1 = full size, 0.5 = half size
    snowball(x, y, 50 * s)                           # body
    snowball(x, y + 95 * s, 35 * s)                  # middle
    snowball(x, y + 160 * s, 25 * s)                 # head
    ball(x - 9 * s, y + 193 * s, 6 * s, "black")     # eyes
    ball(x + 9 * s, y + 193 * s, 6 * s, "black")
    triangle(x, y + 187 * s, 10 * s, -12 * s, "orange")   # carrot nose
    ball(x, y + 145 * s, 7 * s, "black")             # buttons
    ball(x, y + 127 * s, 7 * s, "black")
    ball(x, y + 109 * s, 7 * s, "black")
    rectangle(x - 25 * s, y + 208 * s, 50 * s, 6 * s, "firebrick")    # hat brim
    rectangle(x - 15 * s, y + 213 * s, 30 * s, 32 * s, "firebrick")   # hat top

def draw_scene():
    # draws a new random scene
    t.clear()                     # rub out the old scene
    # ---------- snowy ground ----------
    rectangle(-350, -350, 700, 170, "linen")

    # ---------- snowflakes in the sky ----------
    for i in range(random.randint(40, 80)):
        x = random.randint(-345, 345)
        y = random.randint(-170, 345)
        ball(x, y, random.randint(3, 7), "white")

    # ---------- trees: one in each slot ----------
    count = random.randint(2, 3)
    gap = (TREE_RIGHT - TREE_LEFT) / count        # width of each slot
    biggest = gap / 260                           # a tree is 260 wide at scale 1
    for i in range(count):
        x = TREE_LEFT + i * gap + gap / 2         # middle of slot number i
        y = random.randint(TREE_BOTTOM, TREE_TOP)
        s = biggest * random.randint(7, 10) / 10  # 70% to 100% of the biggest that fits
        tree(x, y, s)

    # ---------- snowmen: one in each slot ----------
    count = random.randint(1, 3)
    gap = (SNOWMAN_RIGHT - SNOWMAN_LEFT) / count
    biggest = gap / 100                           # a snowman is 100 wide at scale 1
    if biggest > 0.6:
        biggest = 0.6                             # not bigger than the trees
    for i in range(count):
        x = SNOWMAN_LEFT + i * gap + gap / 2
        y = random.randint(SNOWMAN_BOTTOM, SNOWMAN_TOP)
        s = biggest * random.randint(7, 10) / 10
        snowman(x, y, s)

    # ---------- presents ----------
    for i in range(random.randint(3, 8)):
        x = random.randint(PRESENT_LEFT, PRESENT_RIGHT)
        y = random.randint(PRESENT_BOTTOM, PRESENT_TOP)
        size = random.randint(25, 50)
        present(x, y, size, random.choice(BOX_COLOURS), random.choice(RIBBON_COLOURS))

    screen.update()                   # show everything that was drawn

# ---------- start ----------
draw_scene()                      # draw the first scene
screen.onkey(draw_scene, "space") # press Space to draw a new scene
screen.listen()                   # listen for key presses

# ---------- finish ----------
turtle.done()                     # keep the window open

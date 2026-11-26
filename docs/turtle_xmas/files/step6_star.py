import turtle

# ---------- set up the screen ----------
screen = turtle.Screen()
screen.setup(700, 700)            # window size in pixels
screen.title("Christmas Scene")
screen.bgcolor("midnightblue")

# ---------- set up the turtle ----------
t = turtle.Turtle()
t.speed(0)                        # 0 = fastest
t.hideturtle()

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

# ---------- snowy ground ----------
rectangle(-350, -350, 700, 170, "linen")

# ---------- the tree ----------
rectangle(-100, -200, 40, 45, "saddlebrown")      # trunk
triangle(-80, -160, 260, 110, "darkgreen")        # bottom layer
triangle(-80, -90, 210, 100, "forestgreen")       # middle layer
triangle(-80, -20, 160, 110, "green")             # top layer

# ---------- star on top ----------
star(-80, 123, 19, "gold")

# ---------- hanging balls ----------
ball(-150, -140, 18, "red")
ball(-100, -120, 18, "gold")
ball(-40, -135, 18, "deepskyblue")
ball(0, -150, 18, "magenta")
ball(-130, -70, 18, "deepskyblue")
ball(-75, -55, 18, "red")
ball(-25, -75, 18, "gold")
ball(-110, 5, 16, "magenta")
ball(-60, 15, 16, "red")
ball(-85, 55, 14, "gold")

# ---------- finish ----------
turtle.done()                     # keep the window open

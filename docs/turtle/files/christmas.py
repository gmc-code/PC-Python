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

# ---------- helper functions ----------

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

def star(x, y, size, colour):
    # a 5-pointed star centred near (x, y)
    t.penup()
    t.goto(x - size / 2, y)
    t.setheading(0)
    t.color(colour)
    t.begin_fill()
    t.pendown()
    for i in range(5):
        t.forward(size)
        t.right(144)
    t.end_fill()

def present(x, y, size, box_colour, ribbon_colour):
    # a square box with a ribbon cross and a bow on top
    rectangle(x, y, size, size, box_colour)
    rectangle(x + size / 2 - 4, y, 8, size, ribbon_colour)
    rectangle(x, y + size / 2 - 4, size, 8, ribbon_colour)
    ball(x + size / 2 - 7, y + size + 4, 12, ribbon_colour)
    ball(x + size / 2 + 7, y + size + 4, 12, ribbon_colour)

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

# ---------- snowy ground ----------
rectangle(-400, -400, 800, 220, "linen")

# ---------- the tree ----------
rectangle(-100, -200, 40, 45, "saddlebrown")      # trunk
triangle(-80, -160, 260, 110, "darkgreen")        # bottom layer
triangle(-80, -90, 210, 100, "forestgreen")       # middle layer
triangle(-80, -20, 160, 110, "green")             # top layer

# ---------- star on top ----------
star(-80, 105, 50, "gold")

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

# ---------- presents under the tree ----------
present(-230, -215, 50, "red", "gold")
present(-50, -215, 45, "royalblue", "white")
present(5, -215, 35, "purple", "lime")

# ---------- snowman ----------
snowball(170, -215, 50)    # body
snowball(170, -120, 35)    # middle
snowball(170, -55, 25)     # head

ball(161, -22, 6, "black")     # eyes
ball(179, -22, 6, "black")
triangle(170, -28, 10, -12, "orange")   # carrot nose (points down)

ball(170, -70, 7, "black")     # buttons
ball(170, -88, 7, "black")
ball(170, -106, 7, "black")

rectangle(145, -7, 50, 6, "black")     # hat brim
rectangle(155, -2, 30, 32, "black")    # hat top

# ---------- finish ----------
turtle.done()                     # keep the window open

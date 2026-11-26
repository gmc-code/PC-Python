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

# ---------- snowy ground ----------
t.penup()
t.goto(-350, -350)
t.setheading(0)
t.color("linen")
t.begin_fill()
t.pendown()
for i in range(2):
    t.forward(700)
    t.left(90)
    t.forward(170)
    t.left(90)
t.end_fill()

# ---------- finish ----------
turtle.done()                     # keep the window open

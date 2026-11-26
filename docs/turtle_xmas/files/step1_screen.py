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

# ---------- finish ----------
turtle.done()                     # keep the window open

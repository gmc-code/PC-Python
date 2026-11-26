import turtle

screen = turtle.Screen()
screen.setup(700, 540)
screen.bgcolor("midnightblue")
t = turtle.Turtle()
t.speed(0)
t.hideturtle()

def star(x, y, points, side, colour, spikiness=2):
    # (x, y) is the top point of the star
    point_turn = 360 * spikiness / points          # sharp turn at each point
    inner_turn = 360 * (spikiness - 1) / points    # turn back out at each inner corner
    t.penup()
    t.goto(x, y)
    t.setheading(-point_turn / 2)                  # so the star is upright
    t.color(colour)
    t.begin_fill()
    t.pendown()
    for i in range(points):
        t.forward(side)
        t.left(inner_turn)
        t.forward(side)
        t.right(point_turn)
    t.end_fill()

def label(x, y, text):
    t.penup(); t.goto(x, y); t.color("white")
    t.write(text, align="center", font=("Arial", 11, "normal"))

star(-230, 200, 5, 40, "gold");        label(-230, 45, "5 points, spikiness 2")
star(0, 200, 7, 35, "gold");           label(0, 45, "7 points, spikiness 2")
star(230, 200, 7, 45, "gold", 3);      label(230, 45, "7 points, spikiness 3")
star(-230, -20, 9, 30, "gold");        label(-230, -230, "9 points, spikiness 2")
star(0, -20, 9, 40, "gold", 3);        label(0, -230, "9 points, spikiness 3")
star(230, -20, 9, 50, "gold", 4);      label(230, -230, "9 points, spikiness 4")

turtle.done()

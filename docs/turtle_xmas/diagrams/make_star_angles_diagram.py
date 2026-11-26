"""
Makes the diagram that explains the turning angles of the 5-pointed star (Level 6).

Shows the turtle's path round the star outline, the right turn of 144 degrees
at a star point, the left turn of 72 degrees at an inner corner, and the
angle algebra: 144 - 72 = 72, and 5 x 72 = 360.

Makes two versions:
  ../images/star_angles_diagram.png          (5-pointed star only)
  ../images/star_angles_general_diagram.png  (adds the general rule for any star)

Run:  python make_star_angles_diagram.py
"""

import os
import math
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, FancyArrowPatch, Arc

POINTS = 5
SPIKINESS = 2
POINT_TURN = 360 * SPIKINESS / POINTS            # 144
INNER_TURN = 360 * (SPIKINESS - 1) / POINTS      # 72

GOLD = "#ffd54f"
GOLD_EDGE = "#c79100"
RED = "#c62828"
BLUE = "#1565c0"
ORANGE = "#e65100"
GREY = "#757575"
MONO = "DejaVu Sans Mono"

# ---------- corners of the star, going clockwise from the top point ----------
R = 5                                           # distance to the points
r = R * math.cos(math.radians(72)) / math.cos(math.radians(36))   # to inner corners
corners = []
for i in range(POINTS):
    a = math.radians(90 - 72 * i)               # a star point
    corners.append((R * math.cos(a), R * math.sin(a)))
    a = math.radians(90 - 36 - 72 * i)          # the inner corner after it
    corners.append((r * math.cos(a), r * math.sin(a)))


def direction(p, q):
    # heading (in degrees) when moving from p to q
    return math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))


def point_along(p, angle, dist):
    a = math.radians(angle)
    return (p[0] + dist * math.cos(a), p[1] + dist * math.sin(a))


def draw(general, filename):
    fig = plt.figure(figsize=(12, 9.2 if general else 6.6), dpi=150)
    ax = fig.add_axes([0.0, 0.0, 0.6, 1.0])
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_xlim(-6.6, 6.6)
    ax.set_ylim(-5.4, 8.0)

    # ---------- the star and the turtle's path ----------
    ax.add_patch(Polygon(corners, closed=True, facecolor=GOLD,
                         edgecolor=GOLD_EDGE, linewidth=2.5))
    n = len(corners)
    for i in range(n):
        p, q = corners[i], corners[(i + 1) % n]
        m1 = (p[0] + (q[0] - p[0]) * 0.40, p[1] + (q[1] - p[1]) * 0.40)
        m2 = (p[0] + (q[0] - p[0]) * 0.62, p[1] + (q[1] - p[1]) * 0.62)
        ax.add_patch(FancyArrowPatch(m1, m2, arrowstyle="-|>", mutation_scale=13,
                                     color=GOLD_EDGE, linewidth=1.5, shrinkA=0, shrinkB=0))
    for i, c in enumerate(corners):
        ax.plot(*c, "o", color=RED if i % 2 == 0 else BLUE, markersize=7, zorder=5)

    def show_turn(corner_index, colour, label, label_pos, turn_right):
        prev_c = corners[corner_index - 1]
        c = corners[corner_index]
        next_c = corners[(corner_index + 1) % n]
        d_in = direction(prev_c, c)
        d_out = direction(c, next_c)

        # dashed line: where the turtle would go if it didn't turn
        ahead = point_along(c, d_in, 2.4)
        ax.plot([c[0], ahead[0]], [c[1], ahead[1]], color=colour,
                linestyle=(0, (4, 3)), linewidth=1.6)
        ax.text(*point_along(c, d_in, 2.6), "straight on", fontsize=9,
                color=colour, ha="center", va="center", rotation=0)

        # the new direction
        new = point_along(c, d_out, 2.4)
        ax.add_patch(FancyArrowPatch(c, new, arrowstyle="-|>", mutation_scale=16,
                                     color=colour, linewidth=2.2, shrinkA=0, shrinkB=0))

        # arc showing the turn
        if turn_right:
            a1, a2 = d_out, d_in
        else:
            a1, a2 = d_in, d_out
        ax.add_patch(Arc(c, 2.2, 2.2, theta1=a1, theta2=a2, color=colour, linewidth=2.2))
        ax.text(*label_pos, label, fontsize=12, color=colour, fontweight="bold",
                ha="center", va="center", family=MONO,
                bbox=dict(facecolor="white", edgecolor=colour, boxstyle="round,pad=0.3"))


    # right turn at the top point
    show_turn(0, RED, f"turn right\n{POINT_TURN:g}°", (3.2, 6.7), turn_right=True)
    # left turn at the inner corner after the top point
    show_turn(1, BLUE, f"turn left\n{INNER_TURN:g}°", (4.9, 3.0), turn_right=False)

    # key
    ax.plot(-6.0, -4.6, "o", color=RED, markersize=8)
    ax.text(-5.7, -4.6, "star point", va="center", fontsize=11)
    ax.plot(-6.0, -5.15, "o", color=BLUE, markersize=8)
    ax.text(-5.7, -5.15, "inner corner", va="center", fontsize=11)

    # ---------- the angle algebra ----------
    tx = fig.add_axes([0.6, 0.0, 0.4, 1.0])
    tx.axis("off")
    tx.set_xlim(0, 10)
    tx.set_ylim(-3.8 if general else 0, 10)

    lines = [
        ("The turtle goes round the star", "black", "bold", 13.5),
        ("doing the same 2 turns 5 times.", "black", "normal", 12),
        ("", None, None, 0),
        (f"At each star point:    right {POINT_TURN:g}°", RED, "bold", 12),
        (f"At each inner corner:  left  {INNER_TURN:g}°", BLUE, "bold", 12),
        ("", None, None, 0),
        ("Each time round the loop:", "black", "bold", 12),
        (f"   {POINT_TURN:g}° right - {INNER_TURN:g}° left", "black", "normal", 12),
        (f"   = {POINT_TURN - INNER_TURN:g}° right", "black", "normal", 12),
        ("", None, None, 0),
        ("After 5 times round:", "black", "bold", 12),
        (f"   5 × {POINT_TURN - INNER_TURN:g}° = {POINTS * (POINT_TURN - INNER_TURN):g}°", "black", "normal", 12),
        ("   a full turn, so the star closes up", "black", "normal", 12),
    ]
    y = 9.5
    for text, colour, weight, size in lines:
        if text:
            tx.text(0.2, y, text, fontsize=size, color=colour, fontweight=weight,
                    family=MONO, va="top")
        y -= 0.55

    if general:
        general_rule(tx)

    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "..", "images", filename)
    plt.savefig(out, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("Saved", os.path.normpath(out))


def general_rule(tx):
    # box explaining the turns for a star with any number of points
    tx.add_patch(plt.Rectangle((0.05, -3.55), 9.6, 4.2, facecolor="#f5f5f5",
                               edgecolor=GREY, linewidth=1))
    rows = [
        ("Any star", "black", "bold", 12),
        ("spikiness = how many points each long", "black", "normal", 10),
        ("line would skip (a 5-pointed star is 2)", "black", "normal", 10),
        ("", None, None, 0),
        ("point turn = 360 × spikiness ÷ points", RED, "bold", 10),
        ("inner turn = 360 × (spikiness - 1) ÷ points", BLUE, "bold", 10),
        ("", None, None, 0),
        ("e.g. 7 points, spikiness 3:", "black", "bold", 10),
        ("  right 360 × 3 ÷ 7 = 154.3°", RED, "normal", 10),
        ("  left  360 × 2 ÷ 7 = 102.9°", BLUE, "normal", 10),
        ("  each loop: 154.3 - 102.9 = 51.4° = 360 ÷ 7", "black", "normal", 10),
    ]
    y = 0.45
    for text, colour, weight, size in rows:
        if text:
            tx.text(0.25, y, text, fontsize=size, color=colour, fontweight=weight,
                    family=MONO, va="top")
        y -= 0.36


draw(general=False, filename="star_angles_diagram.png")
draw(general=True, filename="star_angles_general_diagram.png")

"""
Makes the diagram for "The triangle function" (Level 4).

Shows how triangle(x, y, width, height, colour) works out its three corners
from the bottom-middle point (x, y), the width and the height.

Run:  python make_triangle_diagram.py
Saves: ../images/triangle_function_diagram.png
"""

import os
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, FancyArrowPatch

# ---------- triangle measurements (any values work) ----------
X, Y = 0, 0          # bottom-middle point
WIDTH = 8
HEIGHT = 6

left = (X - WIDTH / 2, Y)
right = (X + WIDTH / 2, Y)
top = (X, Y + HEIGHT)

GREEN = "#2e7d32"
RED = "#c62828"
BLUE = "#1565c0"
ORANGE = "#e65100"
MONO = "DejaVu Sans Mono"

fig, ax = plt.subplots(figsize=(8, 6.4), dpi=150)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-8.2, 8.2)
ax.set_ylim(-3.2, 8.3)

# ---------- the triangle ----------
ax.add_patch(Polygon([left, right, top], closed=True,
                     facecolor="#a5d6a7", edgecolor=GREEN, linewidth=3))

# the path the turtle takes, drawn just inside the triangle
cx = (left[0] + right[0] + top[0]) / 3
cy = (left[1] + right[1] + top[1]) / 3

def inset(p, amount=0.22):
    return (p[0] + (cx - p[0]) * amount, p[1] + (cy - p[1]) * amount)

def path_arrow(a, b, label, dx=0):
    a, b = inset(a), inset(b)
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=18,
                                 color=ORANGE, linewidth=1.8,
                                 linestyle=(0, (5, 3)), shrinkA=6, shrinkB=6))
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    mx, my = mx + (cx - mx) * 0.35, my + (cy - my) * 0.35
    ax.text(mx + dx, my, label, ha="center", va="center", fontsize=10,
            family=MONO, color=ORANGE, fontweight="bold")

path_arrow(left, right, "goto 1", dx=-1.4)
path_arrow(right, top, "goto 2")
path_arrow(top, left, "goto 3")

# ---------- corner dots and labels ----------
for point in (left, right, top):
    ax.plot(*point, "o", color=GREEN, markersize=11, zorder=5)

ax.text(left[0] - 0.25, left[1] + 0.35, "turtle starts here",
        ha="right", va="bottom", fontsize=10, color=ORANGE, fontweight="bold")

ax.text(left[0] - 0.3, left[1] - 0.15, "bottom-left\n(x - width / 2, y)",
        ha="right", va="top", fontsize=11, family=MONO)
ax.text(right[0] + 0.3, right[1] - 0.15, "bottom-right\n(x + width / 2, y)",
        ha="left", va="top", fontsize=11, family=MONO)
ax.text(top[0], top[1] + 0.45, "top point\n(x, y + height)",
        ha="center", va="bottom", fontsize=11, family=MONO)

# ---------- the bottom-middle point (x, y) ----------
ax.plot(X, Y, "o", color=RED, markersize=12, zorder=6)
ax.text(X, Y - 0.45, "(x, y)\nbottom-middle", ha="center", va="top",
        fontsize=11, family=MONO, color=RED, fontweight="bold")

# ---------- width measurements under the base ----------
def measure(a, b, label, ypos, colour):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="<|-|>", mutation_scale=14,
                                 color=colour, linewidth=1.6,
                                 shrinkA=0, shrinkB=0))
    ax.text((a[0] + b[0]) / 2, ypos, label, ha="center", va="center",
            fontsize=11, family=MONO, color=colour,
            bbox=dict(facecolor="white", edgecolor="none", pad=1))

measure((left[0], -2.0), (X, -2.0), "width / 2", -2.0, BLUE)
measure((X, -2.0), (right[0], -2.0), "width / 2", -2.0, BLUE)
measure((left[0], -2.85), (right[0], -2.85), "width", -2.85, BLUE)
for xv in (left[0], X, right[0]):
    ax.plot([xv, xv], [-0.3 if xv != X else -1.6, -3.0], color=BLUE,
            linewidth=0.8, linestyle=":")

# ---------- height: straight up from (x, y) ----------
ax.add_patch(FancyArrowPatch((X, Y), (X, top[1]), arrowstyle="<|-|>",
                             mutation_scale=14, color=BLUE, linewidth=1.6,
                             shrinkA=8, shrinkB=8))
ax.text(X + 0.2, Y + HEIGHT * 0.62, "height", ha="left", va="center",
        fontsize=11, family=MONO, color=BLUE,
        bbox=dict(facecolor="#a5d6a7", edgecolor="none", pad=1))

# ---------- save ----------
here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(here, "..", "images", "triangle_function_diagram.png")
plt.savefig(out, bbox_inches="tight", facecolor="white")
print("Saved", os.path.normpath(out))

"""
Makes the diagram for "The present function" (Level 7).

Shows how present(x, y, size, box_colour, ribbon_colour) builds a present
from 3 rectangles and 2 balls, and where each one goes.

Run:  python make_present_diagram.py
Saves: ../images/present_function_diagram.png
"""

import os
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyArrowPatch

# ---------- present measurements (same numbers as the turtle code) ----------
X, Y = 0, 0
SIZE = 100
RIBBON = 8          # ribbon thickness
BOW = 12            # bow dot size (width)

BOX = "#e53935"
RIB = "#fbc02d"
RED = "#b71c1c"
BLUE = "#1565c0"
GREY = "#616161"
MONO = "DejaVu Sans Mono"
NUM_COLOURS = ["#6a1b9a", "#00838f", "#2e7d32", "#ef6c00", "#ef6c00"]

fig = plt.figure(figsize=(14, 6.8), dpi=150)
ax = fig.add_axes([0.0, 0.0, 0.56, 1.0])
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-95, 172)
ax.set_ylim(-42, 150)


def number(xc, yc, n):
    # a numbered circle that matches a line of code
    ax.add_patch(Circle((xc, yc), 5.2, facecolor=NUM_COLOURS[n - 1],
                        edgecolor="white", linewidth=1.5, zorder=10))
    ax.text(xc, yc, str(n), color="white", fontsize=10, fontweight="bold",
            ha="center", va="center", zorder=11)


def measure(a, b, label, colour, text_offset=(0, 0), rotation=0):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="<|-|>", mutation_scale=11,
                                 color=colour, linewidth=1.3, shrinkA=0, shrinkB=0))
    mx, my = (a[0] + b[0]) / 2 + text_offset[0], (a[1] + b[1]) / 2 + text_offset[1]
    ax.text(mx, my, label, ha="center", va="center", fontsize=10, family=MONO,
            color=colour, rotation=rotation,
            bbox=dict(facecolor="white", edgecolor="none", pad=1))


middle = X + SIZE / 2

# ---------- 1. the box ----------
ax.add_patch(Rectangle((X, Y), SIZE, SIZE, facecolor=BOX, edgecolor="black", linewidth=1))
# ---------- 2. ribbon going up ----------
ax.add_patch(Rectangle((middle - RIBBON / 2, Y), RIBBON, SIZE, facecolor=RIB,
                       edgecolor="black", linewidth=0.8))
# ---------- 3. ribbon going across ----------
ax.add_patch(Rectangle((X, Y + SIZE / 2 - RIBBON / 2), SIZE, RIBBON, facecolor=RIB,
                       edgecolor="black", linewidth=0.8))
# ---------- 4 and 5. the bow ----------
bow_y = Y + SIZE + 4
for dx in (-7, 7):
    ax.add_patch(Circle((middle + dx, bow_y), BOW / 2, facecolor=RIB,
                        edgecolor="black", linewidth=0.8))

number(22, 78, 1)
number(middle, 22, 2)
number(84, Y + SIZE / 2, 3)
number(middle - 22, bow_y + 2, 4)
number(middle + 22, bow_y + 2, 5)

# ---------- (x, y) ----------
ax.plot(X, Y, "o", color=RED, markersize=9, zorder=12)
ax.text(X - 3, Y - 4, "(x, y)", ha="right", va="top", fontsize=12,
        family=MONO, color=RED, fontweight="bold")

# ---------- size: width and height ----------
measure((X, -16), (X + SIZE, -16), "size", BLUE)
measure((-16, Y), (-16, Y + SIZE), "size", BLUE, rotation=90)
ax.plot([X, X], [Y, -20], color=BLUE, linewidth=0.7, linestyle=":")
ax.plot([X + SIZE, X + SIZE], [Y, -20], color=BLUE, linewidth=0.7, linestyle=":")
ax.plot([X, -20], [Y + SIZE, Y + SIZE], color=BLUE, linewidth=0.7, linestyle=":")

# ---------- size / 2: the middle ----------
measure((X, -30), (middle, -30), "size / 2", GREY)
ax.plot([middle, middle], [Y, -34], color=GREY, linewidth=0.7, linestyle=":")

# ---------- ribbon going up: starts 4 left of the middle ----------
ax.annotate("left edge:\nx + size / 2 - 4\n(4 left of the middle)",
            xy=(middle - RIBBON / 2, Y + 8), xytext=(-92, 30),
            fontsize=9.5, family=MONO, color=NUM_COLOURS[1], va="center",
            arrowprops=dict(arrowstyle="->", color=NUM_COLOURS[1], lw=1.2))
ax.text(middle + 6, Y + 8, "8 wide", fontsize=9.5, family=MONO,
        color=NUM_COLOURS[1], va="center", fontweight="bold",
        bbox=dict(facecolor="white", edgecolor="none", pad=1))

# ---------- ribbon going across: starts 4 below the middle ----------
ax.annotate("bottom edge:\ny + size / 2 - 4\n(4 below the middle)",
            xy=(X + SIZE, Y + SIZE / 2 - RIBBON / 2), xytext=(SIZE + 8, 28),
            fontsize=9.5, family=MONO, color=NUM_COLOURS[2], va="center",
            arrowprops=dict(arrowstyle="->", color=NUM_COLOURS[2], lw=1.2))
ax.text(SIZE + 8, Y + SIZE / 2 + 4, "8 high", fontsize=9.5, family=MONO,
        color=NUM_COLOURS[2], va="center", fontweight="bold")

# ---------- bow ----------
ax.plot([middle, middle], [Y + SIZE, bow_y + 14], color=GREY, linewidth=0.7, linestyle=":")
ax.annotate("bow dots: 7 left and 7 right\nof the middle, 4 above the box",
            xy=(middle + 7, bow_y + BOW / 2), xytext=(middle + 18, bow_y + 24),
            fontsize=9.5, family=MONO, color=NUM_COLOURS[3], va="center",
            arrowprops=dict(arrowstyle="->", color=NUM_COLOURS[3], lw=1.2))

# ---------- the code, with matching numbers ----------
tx = fig.add_axes([0.57, 0.0, 0.43, 1.0])
tx.axis("off")
tx.set_xlim(0, 10)
tx.set_ylim(0, 10)

tx.text(0.1, 9.4, "def present(x, y, size, box_colour, ribbon_colour):",
        fontsize=10, family=MONO, fontweight="bold", va="top")

code = [
    ("rectangle(x, y, size, size, box_colour)",
     "the box: a square, size by size"),
    ("rectangle(x + size / 2 - 4, y, 8, size, ribbon_colour)",
     "ribbon going up: 8 wide, size high"),
    ("rectangle(x, y + size / 2 - 4, size, 8, ribbon_colour)",
     "ribbon going across: size wide, 8 high"),
    ("ball(x + size / 2 - 7, y + size + 4, 12, ribbon_colour)",
     "left bow dot: 12 wide"),
    ("ball(x + size / 2 + 7, y + size + 4, 12, ribbon_colour)",
     "right bow dot: 12 wide"),
]
y = 8.5
for i, (line, note) in enumerate(code):
    tx.add_patch(Circle((0.35, y - 0.17), 0.22, facecolor=NUM_COLOURS[i],
                        edgecolor="none", transform=tx.transData))
    tx.text(0.35, y - 0.17, str(i + 1), color="white", fontsize=9,
            fontweight="bold", ha="center", va="center")
    tx.text(0.75, y, line, fontsize=9.3, family=MONO, va="top")
    tx.text(0.75, y - 0.45, note, fontsize=9.3, color=NUM_COLOURS[i], va="top")
    y -= 1.25

tx.text(0.1, y - 0.2, "Why - 4?  The ribbon is 8 wide. Starting 4 before the",
        fontsize=9.5, family=MONO, va="top", color=GREY)
tx.text(0.1, y - 0.65, "middle puts half the ribbon on each side, so it is centred.",
        fontsize=9.5, family=MONO, va="top", color=GREY)

# ---------- save ----------
here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(here, "..", "images", "present_function_diagram.png")
plt.savefig(out, bbox_inches="tight", facecolor="white")
print("Saved", os.path.normpath(out))

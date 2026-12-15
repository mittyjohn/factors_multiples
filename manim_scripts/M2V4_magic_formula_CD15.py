"""
Module 2: Making Connections
Part 3: The Magic Formula
=====================================================================

Render (Manim Community Edition):
    manim -pql module2_part3_magic_formula_CD15.py Module2Part3MagicFormula   (quick preview)
    manim -pqh module2_part3_magic_formula_CD15.py Module2Part3MagicFormula   (final quality)

Storyboard (in order):
    1. Recap ............ "When does LCM(a,b) = a x b?"  ->  "When GCF(a,b) = 1!"
    2. Pattern chart .... LCM / a x b / GCF table for (5,7), (6,8), (6,9), (8,12);
                          (a x b) / GCF = LCM; the column titles slide into the formula
    3. "But why?" ....... "To get an idea, let's look at some rectangles and our factor tiles."
    4. 5 x 7 ............ box a = 5, b = 7, f = ?; "Since GCF(5,7) = 1, we can only cover this
                          rectangle with 1x1 tiles, which just gives us the same rectangle!"
                          (orange 1x1 tiles, f = 1) -> "That's not very helpful... we'll come
                          back to this rectangle later"
    5. 6 x 8 ............ "Since GCF(6,8) = 2... we can cover this in 2x2 tiles!"; 2x2 GCF tiles
                          (f = 2) squish -> 8 x 3 = 24 = 6 x 4 = LCM(6,8)
    6. 6 x 9 ............ 3x3 GCF tiles (f = 3) squish -> 9 x 2 = 18 = 6 x 3 = LCM(6,9)
    7. 8 x 12 ........... tiles list (2x2, 4x4), f = 2, 4; 2x2 -> 48 (a common multiple,
                          NOT the least); 4x4 -> 24 = LCM
    8. Transition ....... "Factor Tiles --> Common Areas" -> "Biggest Factor Tiles -->
                          Smallest Common Area"; then "You might be wondering..." / "Can we really KNOW ...?" (left-aligned,
                          moved up); ONE rectangle flashes through 40 sizes (speeding up) as
                          its a / b box jumps through numbers; "Let's look at the math behind
                          factors and multiples!"
    9. Algebra proof .... M = a x ? and M = b x ?; f (yellow) is a common factor;
                          a/f = L ("L = the LENGTH of our vertically smushed rectangles",
                          the 8x12 smushes vertically, centered); b/f = W ("W = the WIDTH of our
                          horizontally smushed rectangles", they smush horizontally);
                          a x W = (a x b)/f = b x L; arrows from a and b to the boxes;
                          the fraction becomes M
   10. Formula returns .. "Dividing products by common factors gives us common multiples!";
                          [M = (a x b)/f] --?--> [LCM formula] (matching boxes); the formula
                          moves to the center; bigger denominators -> smaller numbers
                          (formula lower, smaller and faded during 1/2 vs 1/100); GCF
                          bigger / LCM smaller; back into the boxes
   11. f --> GCF ........ the "?" lifts and becomes a boxed "f --> GCF(a,b)"; M = (a x b)/f
                          -> 48 = (8 x 12)/2 with the 8/12/f=2 box; left: 48 = 8 x (12/2),
                          48 = 8 x 6, 8 x 12 outline with a purple 8 x 6 (W = 6); right:
                          48 = 12 x (8/2), 48 = 12 x 4, 8 x 12 outline with a purple 4 x 12
                          (L = 4); "2 --> GCF(8,12)" -> "2 --> 4" as every 2 below a fraction
                          bar becomes 4, 48 -> 24, W = 6 -> w = 3, L = 4 -> l = 2;
                          8 x 3 = 24 = 12 x 2 under 8 x 6 = 48 = 12 x 4
   12. Inequalities ..... 12 x 2 < 12 x 4 (top), 8 x 3 < 8 x 6, 24 < 48 -> a x w <= a x W,
                          b x l <= b x L, LCM(a,b) <= M -> w <= W, l <= L -> b/GCF <= b/f,
                          a/GCF <= a/f, (a x b)/GCF <= (a x b)/f -> b/GCF = w, a/GCF = l,
                          (a x b)/GCF = LCM(a,b); GCFs grow, right sides shrink;
                          a/GCF = l with the examples smushing vertically as the GCF grows
                          ("Our BIGGEST factor tiles ... l: the smallest length..."); then
                          b/GCF = w, horizontally ("... w: the smallest width...");
                          "Horizontal smush --> a x w" / "Vertical smush --> b x l" with
                          animated examples -> a x w = LCM(a,b) = b x l
   13. Back to 5 x 7 .... "Let's go back to the 5x7 rectangle..."; "When the biggest tile
                          available is 1x1 ..."; 5 x 7/1 and 5/1 x 7 turn purple (same size);
                          the rectangles become a x b, a x w, b x l -> a x w = a x b = b x l
                          -> a x b = LCM(a,b) ("Always true IF GCF(a,b) = 1...")
                          -> a x b = (a x b)/GCF(a,b) -> a x b = (a x b)/1
   14. Wrap-up .......... formula; "It works!" -> "Better yet..." -> "It's basically three
                          formulas in one!"; LCM x GCF = a x b; GCF = (a x b)/LCM;
                          "Go ahead and apply this formula to some examples!"

Notes on formatting (from the lesson plan):
    * Stacked equations / inequalities keep their "=" (or "<", "<=") signs lined up,
      and both sides sit the same distance from the sign.
    * Every "/" is typeset as a LaTeX \\dfrac fraction.
    * Products live in numerators unless the lesson plan shows parentheses.
    * In the equations under the rectangles, a number keeps its a (blue) / b (green)
      color; when a side is divided, only its QUOTIENT turns purple (the fraction keeps
      the a/b color on top and the tile color on the bottom). Every times sign is teal.

Timing:
    Each narration line is marked with "# NARRATION:" and followed by
    self.wait(...) placeholders sized at roughly 2.5 words per second.
    Once the audio is recorded, adjust the wait() / run_time values so each
    visual lines up with its narration.

Color conventions (shared across Module 2):
    a = blue, b = green, times sign = teal (same as the website), LCM = purple,
    GCF = reddish-orange, f / factors = yellow, a common multiple M (and the L, W, l, w, "?"
    that build it) = purple, vertical = blue, horizontal = green, tiles: 1x1 white ->
    yellow -> red; GCF tiles reddish-orange. L = a/f, W = b/f (any common factor f);
    l = a/GCF, w = b/GCF (the smallest length / width).
"""


# =====================================================================
# Windows "Application Control" workaround (no-Pango mode)
# =====================================================================
# On some Windows setups, Smart App Control / Application Control blocks one of
# ManimPango's DLLs, and `import manim` fails before any scene code runs. This
# video only needs ManimPango for one thing: the title text. So if ManimPango
# can't be imported, we install a harmless stand-in for it and draw the title
# with LaTeX instead. Everything else (all the math, shapes and animations)
# does not use ManimPango.
#
# IMPORTANT: in that situation `python -m manim ...` cannot work (manim itself
# fails to start), so run this file directly instead:
#       python module2_part3_magic_formula_CD15.py
# (see the bottom of the file; it renders at 1080p60 and opens the video).
import sys
import types

try:
    import manimpango  # noqa: F401  (just testing whether it loads)
    HAVE_PANGO = True
except Exception:
    HAVE_PANGO = False

    def _dummy_attr(name):
        # Any name that manim imports from manimpango becomes a do-nothing class.
        if name.startswith("__"):
            raise AttributeError(name)
        return type(name, (), {"__init__": lambda self, *a, **k: None})

    _stub = types.ModuleType("manimpango")
    _stub.__version__ = "0.0.0"
    _stub.__getattr__ = _dummy_attr
    sys.modules["manimpango"] = _stub

from manim import *

# =====================================================================
# LaTeX setup
# =====================================================================
# Some Manim versions don't load the xcolor package by default, and this file
# uses \textcolor to color pieces of expressions (e.g. just the "a" in a/f).
# Adding xcolor to the preamble makes \textcolor available everywhere.
_tex_template = TexTemplate()
_tex_template.add_to_preamble(r"\usepackage{xcolor}")
config.tex_template = _tex_template

# --------------------------------------------------------------------------
# COLOR-BLIND FRIENDLY PALETTE (shared by every video and the website)
#   a #6FA8FF blue | b #009E73 bluish green | times / "groups of" #29EAFF cyan
#   factors #F2E15C yellow | GCF and tiles #FF7F0E orange
#   multiples #FFAABB pink | LCM #9D4EDD violet | red X #E6194B | check #66FFB2
# --------------------------------------------------------------------------
# =====================================================================
# Colors (hex strings so they can also be used inside LaTeX \textcolor)
# =====================================================================
A_COLOR = "#6FA8FF"     # a (blue)
B_COLOR = "#009E73"     # b (bluish green)
AB_COLOR = "#29EAFF"    # the a x b column: the same cyan as the times sign
TIMES_COLOR = "#29EAFF" # every times sign (cyan, the same as on the website)
LCM_COLOR = "#9D4EDD"   # least common multiple (violet)
GCF_COLOR = "#FF7F0E"   # greatest common factor (orange, same as the 4x4 tiles)
F_COLOR = "#F2E15C"     # factors: the common factor f (yellow, same as the website)
M_COLOR = "#FFAABB"     # a general common multiple M (pink; the LCM is violet)
# Smushed areas: pink when divided by a general common factor, violet when
# divided by the GCF (that area IS the LCM). Violet is darker, so its fill is
# a little more opaque to stay as visible as the pink one.
M_FILL_OPACITY = 0.55
LCM_FILL_OPACITY = 0.75
RECT_FILL = "#236B8E"   # soft fill for the rectangle

# Colors of the "?" in "M = a x ?" and "M = b x ?": pink, like the r and c
# (numbers of rows / columns) that later fill them in.
QMARK_A_COLOR = M_COLOR
QMARK_B_COLOR = M_COLOR

# Tile colors: 1x1 white, then yellow -> orange (bigger = more orange).
# Keep in sync with the Square Tile Game page and the Part 1 videos.
TILE_COLORS = {
    1: "#FF7F0E",   # orange (in this video the 1x1 tiles are GCF tiles for 5x7)
    2: "#F2E15C",   # factor yellow
    3: "#F9B035",   # amber (halfway)
    4: "#FF7F0E",   # GCF orange
    5: "#FF7F0E",   # GCF orange
}

# =====================================================================
# Rectangle geometry (the 8 x 12 rectangle in the geometry section)
# =====================================================================
UNIT = 0.45                     # screen length of one grid unit
ROWS, COLS = 8, 12              # a = 8 (height), b = 12 (base)
RECT_CENTER = UP * 0.45

# The smaller rectangles (5x7, 6x8, 6x9) shown before the 8x12 one. Their
# a always gives the height (rows) and b the base (columns), as with 8x12.
RECT2_CENTER = ORIGIN           # center of the 5x7 / 6x8 / 6x9 rectangles

# The box in the top-right corner of the geometry scene. It holds three lines:
# a = 8, b = 12, and (later) the equation for f.
GEOM_BOX_CENTER = RIGHT * 5.15 + UP * 1.3
GEOM_BOX_W = 2.4                        # the box is centered on the lines' "=" signs
GEOM_BOX_LINE_YS = [2.0, 1.3, 0.6]      # y of the a-line, b-line and f-line

# Where expressions sit underneath the rectangle
EXPR_Y = -2.85
EXPR_CENTER = DOWN * 2.85
EXPR_LEFT = LEFT * 3.6 + DOWN * 2.85
EXPR_RIGHT = RIGHT * 3.6 + DOWN * 2.85

# Algebra-proof layout
BOX_A_POS = LEFT * 3.8 + UP * 1.9       # "M = a x ?" box (top left)
BOX_B_POS = RIGHT * 3.8 + UP * 1.9      # "M = b x ?" box (top right)
SIDE_A_POS = LEFT * 4.0 + UP * 0.5      # where the letter a / "a/f = L" lives
SIDE_B_POS = RIGHT * 4.0 + UP * 0.5     # where the letter b / "b/f = W" lives
F_POS = DOWN * 2.45                     # where the common factor f sits during the proof
ROW_Y = -1.2                            # y of the "a x W = (a x b)/f = b x L" row

# Under-the-rectangle text for the 5x7 rectangle
CAPTION_Y = -2.75

# Transition before the algebra: ONE rectangle flashes through sizes
WONDER_TOP_Y = 2.0                      # the two "You might be wondering" lines move up here
FLASH_UNIT = 0.2                        # grid unit of the flashing rectangle
FLASH_RECT_POS = LEFT * 1.6 + DOWN * 0.45
FLASH_BOX_POS = RIGHT * 2.9 + DOWN * 0.45   # the "a = , b = " box beside it
FLASH_BOX_W = 2.4                       # width of that box ("=" signs at its center)
FLASH_RATE = 1.3                        # starting speed: new (a, b) pairs per second...
FLASH_TIME = 11.0                       # ...speeding up steadily so all the pairs fit in this many seconds
FLASH_TEXT_AT = 6.5                     # "Let's look at the math ..." starts this many seconds in
FLASH_PAIRS = [(6, 9), (4, 11), (12, 7), (3, 14), (15, 5), (9, 12), (5, 13), (14, 4),
               (7, 15), (10, 10), (2, 8), (13, 6), (8, 3), (11, 14), (15, 15), (4, 6),
               (9, 2), (12, 12), (5, 8), (14, 10), (3, 5), (11, 9), (7, 2), (13, 13),
               (2, 12), (10, 4), (6, 15), (15, 8), (4, 3), (9, 14), (12, 2), (5, 11),
               (14, 7), (8, 8), (3, 10), (11, 6), (2, 2), (13, 15), (7, 12), (10, 5)]
MOVING_TEXT_Y = -2.95                   # "Let's look at the math behind factors and multiples!"

# Algebra: the f arrows, the L / W lines and the two smush demos
F_ARROW_GAP = 0.3                       # room between the arrows' ends and f / a / b
LW_TEXT_Y = -0.6                        # "L = the LENGTH ..." / "W = the WIDTH ..."
DEMO_RECTS = [(8, 12, 2, TILE_COLORS[2])]   # (a, b, tile, tile color): just the 8x12, centered
DEMO_X = 3.6                            # 6x9 at -DEMO_X, 8x12 at +DEMO_X
DEMO_Y = -2.15
DEMO_UNIT = 0.24

# Back to the formula
DIV_TEXT_Y = 1.55                       # "Dividing products by common factors ..."
COMPARE_Y = -0.5                        # [M box] --?--> [LCM box]
COMPARE_EXTRA_W = 1.5                   # the box row may be this much wider than the text
DEMO_FORMULA_SHRINK = 0.85              # the formula shrinks a little during 1/2 vs 1/100
DEMO_FORMULA_Y = 2.0                    # ...and sits this far below the center

# f --> GCF(a,b) and the 8x12 example
FG_Y = 2.05                             # the boxed "f --> GCF(a,b)"
FG_SCALE = 1.15                         # about the size of the "?" (1.2); clears the title's underline
FG_ARROW_LEN = 1.2
M_CENTER_Y = 0.72                       # M = (a x b)/f  ->  48 = (8 x 12)/2
ABF_SCALE = 0.75                        # the a/b/f box, shrunk...
ABF_POS = RIGHT * 5.3 + UP * 1.6        # ...and moved to the top-right corner
COL_X = 3.6                             # the left / right columns
COL_LINE_YS = [-0.35, -1.35]            # 48 = 8 x (12/2)  and  48 = 8 x 6
COL_RECT_Y = -2.7                       # center height of the 8 x 12 rectangles (purple part + empty part)
COL_UNIT = 0.17
PAIR_ROW_YS = [0.9, -0.9]               # 8 x 6 = 48 = 12 x 4  /  8 x 3 = 24 = 12 x 2

# The inequalities: 8 x 3 < 8 x 6 -> a x w <= a x W -> w <= W -> b/GCF(a,b) <= b/f -> b/GCF(a,b) = w
# (one line each for w, l and the LCM; the relation signs line up at x = 0)
INEQ_YS = [1.7, 0.05, -1.65]
INEQ_SCALE = 1.1

# One equation (a/GCF = l, then b/GCF = w) at the top with the three examples below
TEXT_SCALE = 0.9
EXAMPLES = [(6, 8, 2), (6, 9, 3), (8, 12, 4)]   # (a, b, GCF)
EX_XS = [-4.3, -0.4, 3.6]
EX_UNIT = 0.17
FOCUS_Y = 1.85                          # the enlarged equation ("=" at x = 0)
FOCUS_SCALE = 1.5
FOCUS_GCF_GROW = 1.6                    # the GCF grows this much while the rectangles smush
EX_ROW_Y = -0.4                         # the examples (bottom edges line up)
TEXT_BIG_Y = -2.65                      # "Our BIGGEST factor tiles ..."

# Horizontal smush --> a x w  /  Vertical smush --> b x l
SMUSH_H_Y = 2.25
SMUSH_H_ROW_Y = 0.6
SMUSH_V_Y = -1.0
SMUSH_V_ROW_Y = -2.75
SMUSH_UNIT = 0.15

# Back to the 5x7 rectangle
BACK_UNIT = 0.33
BACK_TOP_Y = 1.3
BACK_TEXT_Y = -1.6
BACK_LOW_X = 3.5
BACK_LOW_Y = -1.45
BACK_EQ_Y = -0.4                        # a x w = a x b = b x l  ->  a x b = LCM(a,b) ...
BACK_IF_Y = 1.4                         # "Always true IF GCF(a,b) = 1..."

# Wrap-up: three formulas in one
WRAP_SCALE = 1.2
WRAP_YS = [1.6, -0.35, -2.35]
WRAP_TIGHT_YS = [0.85, -0.75, -2.3]
GO_TEXT_Y = 2.15


# =====================================================================
# Small LaTeX helpers
# =====================================================================
def tc(color, text):
    """Wrap `text` in a LaTeX \\textcolor so a piece of an expression can be colored."""
    return rf"\textcolor[HTML]{{{color.lstrip('#')}}}{{{text}}}"


def dfrac(num, den):
    """LaTeX \\dfrac{num}{den}."""
    return rf"\dfrac{{{num}}}{{{den}}}"


# A times sign in the teal used on the website. \mathbin keeps the normal
# spacing around it even though it is wrapped in a color command.
TIMES = r"\mathbin{" + tc(TIMES_COLOR, r"\times") + "}"

# Which numbers are "a" (blue) and "b" (green) in the rectangle on screen.
_SIDES = {}


def set_sides(a, b):
    """Tell side_num() which numbers are a and b for the current rectangle."""
    _SIDES.clear()
    _SIDES.update({a: A_COLOR, b: B_COLOR})


def side_num(n):
    """Color a number like a (blue) or b (green) if it is one of the current sides."""
    return tc(_SIDES[n], str(n)) if n in _SIDES else str(n)


def den_num(d, color=None):
    """A tile side length used as a denominator, colored like its tile."""
    return tc(color or TILE_COLORS[d], str(d))


def frac_expr(first, second, d, dcolor=None):
    """first x second / d, with the product in the numerator: \\dfrac{first x second}{d}."""
    return dfrac(rf"{side_num(first)} {TIMES} {side_num(second)}", den_num(d, dcolor))


def paren_expr(first, second, d, dcolor=None):
    """first x (second / d)."""
    return rf"{side_num(first)} {TIMES} \left({dfrac(side_num(second), den_num(d, dcolor))}\right)"


def result_expr(first, quotient, color=None):
    """first x quotient (e.g. 12 x 4): the undivided side keeps its a/b color and
    only the quotient (the divided side's new length) is colored: pink when we
    divided by a general common factor, violet (LCM_COLOR) when it was the GCF."""
    return rf"{side_num(first)} {TIMES} {tc(color or M_COLOR, quotient)}"


purple_result = result_expr     # older name, still used in the 8x12 section


def gcf_or_general(a, b, f):
    """Color of an area smushed by f: violet if f is the GCF (the area is the LCM),
    pink if f is just a common factor."""
    return LCM_COLOR if np.gcd(a, b) == f else M_COLOR

class Module2Part3MagicFormula(Scene):
    # =================================================================
    # Helper methods
    # =================================================================
    def fn_tex(self, name, a, b):
        """LaTeX for a two-argument function: fn_tex("LCM", 8, 12) -> \\text{LCM}(8,12)."""
        return rf"\text{{{name}}}({a},{b})"

    def build_formula(self, scale=1.4):
        """Build  LCM(a,b) = (a x b) / GCF(a,b)  out of separate pieces.

        The pieces are separate mobjects (not one big MathTex) so that the chart's
        column titles can slide into place, and so the GCF / LCM can be enlarged
        or shrunk individually later on.

        Returns (formula_group, parts) where parts is a dict with the keys
        'lcm', 'eq', 'num', 'bar', 'den'.
        """
        lcm = MathTex(self.fn_tex("LCM", "a", "b"), color=LCM_COLOR).scale(scale)
        eq = MathTex("=").scale(scale)
        num = MathTex("a", r"\times", "b").scale(scale)
        num[0].set_color(A_COLOR)
        num[1].set_color(TIMES_COLOR)
        num[2].set_color(B_COLOR)
        den = MathTex(self.fn_tex("GCF", "a", "b"), color=GCF_COLOR).scale(scale)
        bar = Line(LEFT, RIGHT, color=WHITE, stroke_width=4)
        bar.set_width(max(num.width, den.width) + 0.3)

        fraction = VGroup(num, bar, den).arrange(DOWN, buff=0.18)
        formula = VGroup(lcm, eq, fraction).arrange(RIGHT, buff=0.35)
        lcm.match_y(bar)        # keep "LCM(a,b) =" level with the fraction bar
        eq.match_y(bar)
        return formula, {"lcm": lcm, "eq": eq, "num": num, "bar": bar, "den": den}

    def make_check(self, color="#66FFB2"):
        """A hand-drawn checkmark."""
        check = VMobject(stroke_color=color, stroke_width=8)
        check.set_points_as_corners([[-0.2, 0, 0], [-0.07, -0.15, 0], [0.22, 0.2, 0]])
        return check

    def make_arrow(self, start, end, color=WHITE):
        return Arrow(start, end, buff=0, stroke_width=4, color=color,
                     max_tip_length_to_length_ratio=0.12)

    def flash_enlarge(self, mobs, hold=1.0, extra=None, factor=1.3):
        """Briefly ENLARGE each mobject in `mobs` (each grows around its own
        center), hold, then shrink it back. `extra` is an optional list of
        animations that play at the same time as the enlarging."""
        originals = [m.copy() for m in mobs]
        enlarged = [m.copy().scale(factor) for m in mobs]
        self.play(*[Transform(m, e) for m, e in zip(mobs, enlarged)], *(extra or []), run_time=0.6)
        self.wait(hold)
        self.play(*[Transform(m, o) for m, o in zip(mobs, originals)], run_time=0.5)

    def clear_stage(self, title_parts, run_time=1):
        """Fade out everything on screen except the title (and its underline)."""
        leftovers = [m for m in self.mobjects if m not in title_parts]
        if leftovers:
            self.play(*[FadeOut(m) for m in leftovers], run_time=run_time)

    # ---- rectangle & tiles --------------------------------------------
    def make_gridlines(self, rect):
        """Thin gridlines every 1 unit inside a rectangle."""
        left, right = rect.get_left()[0], rect.get_right()[0]
        bottom, top = rect.get_bottom()[1], rect.get_top()[1]
        n_cols, n_rows = round(rect.width / UNIT), round(rect.height / UNIT)
        lines = VGroup()
        for i in range(1, n_cols):
            x = left + i * UNIT
            lines.add(Line([x, bottom, 0], [x, top, 0]))
        for j in range(1, n_rows):
            y = bottom + j * UNIT
            lines.add(Line([left, y, 0], [right, y, 0]))
        lines.set_stroke(WHITE, width=1, opacity=0.45)
        return lines

    def make_tile_set(self, size, color=None):
        """Every `size` x `size` tile needed to cover the rectangle (reading order).
        `color` defaults to the tile's usual color (TILE_COLORS).

        Each tile remembers its place in the tile grid (grid_row, grid_col) and
        its original center (home) so we can squish it and later restore it.
        """
        tiles = VGroup()
        top_left = self.rect.get_corner(UL)
        for row in range(0, self.rows, size):
            for col in range(0, self.cols, size):
                tile = Square(
                    side_length=size * UNIT,
                    fill_color=color or TILE_COLORS[size], fill_opacity=1,
                    stroke_color=BLACK, stroke_width=1.5,
                )
                tile.move_to(top_left + RIGHT * (col + size / 2) * UNIT
                             + DOWN * (row + size / 2) * UNIT)
                tile.grid_row = row // size
                tile.grid_col = col // size
                tile.home = tile.get_center().copy()
                tiles.add(tile)
        return tiles

    def squish_rows(self, tiles, size, factor):
        """Animations that squish every tile's HEIGHT by `factor`, packing the
        rows DOWNWARD toward the bottom edge of the rectangle."""
        new_h = size * UNIT / factor
        bottom = self.rect.get_bottom()[1]
        n_rows = self.rows // size                 # rows of tiles in the full cover
        return [
            t.animate.stretch_to_fit_height(new_h).move_to(
                [t.home[0], bottom + (n_rows - t.grid_row - 0.5) * new_h, 0])
            for t in tiles
        ]

    def squish_cols(self, tiles, size, factor):
        """Animations that squish every tile's WIDTH by `factor`, packing the
        columns leftward toward the left edge of the rectangle."""
        new_w = size * UNIT / factor
        left = self.rect.get_left()[0]
        return [
            t.animate.stretch_to_fit_width(new_w).move_to(
                [left + (t.grid_col + 0.5) * new_w, t.home[1], 0])
            for t in tiles
        ]

    def restore_tiles(self, tiles, size, color=None):
        """Animations that put every tile back to its original size and place."""
        return [
            t.animate.stretch_to_fit_width(size * UNIT)
                     .stretch_to_fit_height(size * UNIT)
                     .move_to(t.home)
                     .set_fill(color or TILE_COLORS[size], opacity=0.55)
            for t in tiles
        ]

    def make_black_grid(self, x_cells, y_cells):
        """Black gridlines laid over the part of the rectangle that the squished
        tiles cover: the left `x_cells` columns and the bottom `y_cells` rows.
        The white gridlines in the uncovered part of the rectangle stay white."""
        left = self.rect.get_left()[0]
        bottom = self.rect.get_bottom()[1]
        x_max = left + x_cells * UNIT
        y_max = bottom + y_cells * UNIT
        lines = VGroup()
        for i in range(1, x_cells):                       # vertical lines
            x = left + i * UNIT
            lines.add(Line([x, bottom, 0], [x, y_max, 0]))
        for j in range(1, y_cells):                       # horizontal lines
            y = bottom + j * UNIT
            lines.add(Line([left, y, 0], [x_max, y, 0]))
        lines.set_stroke(BLACK, width=1.5, opacity=0.9)
        return lines

    def show_grid_through_tiles(self, tiles, gridlines):
        """Make tiles see-through and bring the gridlines in front, so the
        squish can be read against the original grid."""
        self.bring_to_front(gridlines)
        return tiles.animate.set_fill(opacity=0.55)

    # ---- labels on the rectangle's sides --------------------------------
    def left_label(self, tex, y=None, color=A_COLOR):
        if r"\dfrac" in tex:          # a fraction: its bar stays white
            color = WHITE
        lab = MathTex(tex, color=color).scale(1.2)
        lab.next_to(self.rect, LEFT, buff=0.3)
        if y is not None:
            lab.set_y(y)
        return lab

    def bottom_label(self, tex, x=None, color=B_COLOR):
        if r"\dfrac" in tex:          # a fraction: its bar stays white
            color = WHITE
        lab = MathTex(tex, color=color).scale(1.2)
        lab.next_to(self.rect, DOWN, buff=0.3)
        if x is not None:
            lab.set_x(x)
        return lab

    def swap_left(self, tex, y=None, color=A_COLOR):
        """Animation that swaps the left-side label for a new one."""
        new = self.left_label(tex, y, color)
        anim = ReplacementTransform(self.left_lab, new)
        self.left_lab = new
        return anim

    def swap_bottom(self, tex, x=None, color=B_COLOR):
        """Animation that swaps the bottom label for a new one."""
        new = self.bottom_label(tex, x, color)
        anim = ReplacementTransform(self.bottom_lab, new)
        self.bottom_lab = new
        return anim

    def swap_expr(self, tex):
        """Animation that swaps the centered expression under the rectangle."""
        new = MathTex(tex).scale(1.1).move_to(EXPR_CENTER)
        anim = ReplacementTransform(self.expr, new)
        self.expr = new
        return anim

    # ---- the smaller rectangles (5x7, 6x8, 6x9) --------------------------
    # ---- the a / b / f box (top right), used by every rectangle ---------
    def box_line(self, mob, y):
        """Place 'letter = value' on one of the box's lines with its "=" at the box's
        center, so the three "=" signs line up and the box is balanced around them."""
        mob.move_to([GEOM_BOX_CENTER[0], y, 0])
        mob.shift(RIGHT * (GEOM_BOX_CENTER[0] - mob[1].get_center()[0]))
        return mob

    def box_val(self, letter, value, color, line):
        """'a = 5' / 'b = 7': the letter and its number in the side's color."""
        tex = MathTex(letter, "=", str(value)).scale(1.1)
        tex[0].set_color(color)
        tex[2].set_color(color)
        return self.box_line(tex, GEOM_BOX_LINE_YS[line])

    def box_f(self, value="?", color=WHITE):
        """'f = ?' or 'f = 2'; once f has a value, f and the value take the tile's color."""
        # "{?}" keeps the normal space after "=" (a bare "?" would hug it)
        tex = MathTex("f", "=", "{?}" if value == "?" else str(value)).scale(1.1)
        if value != "?":
            tex[0].set_color(color)
            tex[2].set_color(color)
        return self.box_line(tex, GEOM_BOX_LINE_YS[2])

    def build_rect(self, rows, cols, center=RECT2_CENTER):
        """A rectangle `rows` tall and `cols` wide, in the same style as the 8x12 one."""
        return Rectangle(
            width=cols * UNIT, height=rows * UNIT,
            stroke_color=WHITE, stroke_width=4,
            fill_color=RECT_FILL, fill_opacity=0.35,
        ).move_to(center)

    def caption(self, mob, y=EXPR_Y):
        """Place a line of text under the rectangle (where the equations go)."""
        if mob.width > 12.8:
            mob.scale(12.8 / mob.width)
        return mob.move_to([0, y, 0])

    def change_rect(self, rows, cols, extra=None):
        """The box's a and b, the rectangle, its gridlines and side labels all change
        to rows x cols, and the box's f line goes back to 'f = ?'."""
        new_a = self.box_val("a", rows, A_COLOR, 0)
        new_b = self.box_val("b", cols, B_COLOR, 1)
        new_f = self.box_f()
        old_rect, old_grid = self.rect, self.gridlines
        self.rows, self.cols = rows, cols
        set_sides(rows, cols)
        self.rect = self.build_rect(rows, cols)
        self.gridlines = self.make_gridlines(self.rect)
        new_left, new_bottom = self.left_label(str(rows)), self.bottom_label(str(cols))
        self.play(
            ReplacementTransform(self.val_a, new_a),
            ReplacementTransform(self.val_b, new_b),
            ReplacementTransform(self.f_line, new_f),
            ReplacementTransform(old_rect, self.rect),
            FadeOut(old_grid), FadeIn(self.gridlines),
            ReplacementTransform(self.left_lab, new_left),
            ReplacementTransform(self.bottom_lab, new_bottom),
            *(extra or []),
            run_time=1.5,
        )
        self.val_a, self.val_b, self.f_line = new_a, new_b, new_f
        self.left_lab, self.bottom_lab = new_left, new_bottom

    def gcf_squish(self, g, extra=None):
        """Cover the rectangle with g x g GCF tiles (reddish-orange) while the box's
        'f = ?' becomes 'f = g', then squish them both ways -- the same steps as the
        8x12 / 4x4 sequence. Returns what is still on screen at the end (except the
        box, labels and rectangle)."""
        a, b = self.rows, self.cols
        lcm_val = a * b // g
        tiles = self.make_tile_set(g, GCF_COLOR)
        new_f = self.box_f(g, GCF_COLOR)
        self.play(
            ReplacementTransform(self.f_line, new_f),
            LaggedStart(*[FadeIn(t) for t in tiles], lag_ratio=0.2),
            *(extra or []),
            run_time=2,
        )
        self.f_line = new_f
        self.wait(1)

        # [Show:] (below rectangle) b x a / g
        self.expr = MathTex(frac_expr(b, a, g, GCF_COLOR)).scale(1.1).move_to(EXPR_CENTER)
        self.play(Write(self.expr), run_time=1.2)
        self.wait(2)

        # NARRATION: "We can think of our fraction as b being multiplied by a over g
        #             and squish the side of length a by a factor of g..."
        left_expr = MathTex(paren_expr(b, a, g, GCF_COLOR)).scale(1.1).move_to(EXPR_LEFT)
        self.play(
            ReplacementTransform(self.expr, left_expr),
            self.swap_left(dfrac(side_num(a), den_num(g, GCF_COLOR))),
            run_time=1.2,
        )
        self.wait(1.5)
        # Squish DOWN; the "a / g" label glides down so it stays centered on the tiles.
        stack_y = self.rect.get_bottom()[1] + (a / g) * UNIT / 2
        self.play(self.show_grid_through_tiles(tiles, self.gridlines), run_time=1)
        self.play(*self.squish_rows(tiles, g, g), self.left_lab.animate.set_y(stack_y), run_time=2.5)

        # [Show:] (below + left) b x (a/g) -> b x (a/g as a number); only the quotient is purple
        left_res = MathTex(result_expr(b, a // g, LCM_COLOR)).scale(1.1).move_to(EXPR_LEFT)
        bg_rows = self.make_black_grid(b, a // g)
        self.play(
            ReplacementTransform(left_expr, left_res),
            self.swap_left(str(a // g), y=stack_y, color=LCM_COLOR),
            tiles.animate.set_fill(LCM_COLOR, opacity=LCM_FILL_OPACITY),   # violet: smushed by the GCF
            FadeIn(bg_rows),                                    # black gridlines under the squished tiles
            run_time=1.2,
        )
        self.wait(3)

        # NARRATION: "Alternatively, we can think of our fraction as a being multiplied
        #             by b over g and squish the other side by a factor of g..."
        self.play(
            self.swap_left(str(a)),
            *self.restore_tiles(tiles, g, GCF_COLOR),
            FadeOut(bg_rows),
            run_time=1.5,
        )
        right_expr = MathTex(paren_expr(a, b, g, GCF_COLOR)).scale(1.1).move_to(EXPR_RIGHT)
        self.play(
            FadeIn(right_expr),
            self.swap_bottom(dfrac(side_num(b), den_num(g, GCF_COLOR))),
            run_time=1.2,
        )
        self.wait(1.5)
        # The "b / g" label glides left so it stays centered on the squished tiles.
        stack_x = self.rect.get_left()[0] + (b / g) * UNIT / 2
        self.play(*self.squish_cols(tiles, g, g), self.bottom_lab.animate.set_x(stack_x), run_time=2.5)

        # [Show:] (below + right) a x (b/g) -> a x (b/g as a number)
        right_res = MathTex(result_expr(a, b // g, LCM_COLOR)).scale(1.1).move_to(EXPR_RIGHT)
        bg_cols = self.make_black_grid(b // g, a)
        self.play(
            ReplacementTransform(right_expr, right_res),
            self.swap_bottom(str(b // g), x=stack_x, color=LCM_COLOR),
            tiles.animate.set_fill(LCM_COLOR, opacity=LCM_FILL_OPACITY),
            FadeIn(bg_cols),
            run_time=1.2,
        )
        self.wait(2.5)

        # [Show:] b x (a/g) = LCM value = a x (b/g)
        # NARRATION: "Either way, the result is <LCM>"
        eq = MathTex(result_expr(b, a // g, LCM_COLOR), "=", str(lcm_val), "=", result_expr(a, b // g, LCM_COLOR)
                     ).scale(1.3).move_to(EXPR_CENTER)
        eq[2].set_color(LCM_COLOR)
        # The two expressions on screen slide into the equation.
        self.play(
            left_res.animate.scale(1.3 / 1.1).move_to(eq[0].get_center()),
            right_res.animate.scale(1.3 / 1.1).move_to(eq[4].get_center()),
            FadeIn(eq[1]), FadeIn(eq[2]), FadeIn(eq[3]),
            run_time=1.5,
        )
        eq_items = [left_res, eq[1], eq[2], eq[3], right_res]
        self.wait(1)

        # [Show:] LCM value = LCM(a,b)
        # NARRATION: "And since we squished with the GREATEST common factor, this is
        #             our Least Common Multiple."
        is_lcm = MathTex(str(lcm_val), "=", self.fn_tex("LCM", a, b)).scale(1.3).move_to(EXPR_CENTER)
        is_lcm[0].set_color(LCM_COLOR)
        is_lcm[2].set_color(LCM_COLOR)
        self.wait(3)
        self.play(*[FadeOut(p) for p in eq_items], FadeIn(is_lcm), run_time=1.2)
        self.wait(3)
        return [tiles, bg_cols, is_lcm]

    # ---- small rectangles drawn at their own unit size --------------------
    def unit_grid(self, rect, rows, cols, unit, color, opacity, width=1):
        """Gridlines every `unit` inside `rect` (rows x cols cells)."""
        left, right = rect.get_left()[0], rect.get_right()[0]
        bottom, top = rect.get_bottom()[1], rect.get_top()[1]
        grid = VGroup(
            *[Line([left + i * unit, bottom, 0], [left + i * unit, top, 0]) for i in range(1, cols)],
            *[Line([left, bottom + j * unit, 0], [right, bottom + j * unit, 0]) for j in range(1, rows)],
        )
        return grid.set_stroke(color, width=width, opacity=opacity)

    def grid_rect(self, rows, cols, unit, fill=None, fill_opacity=None,
                  grid_color=BLACK, grid_opacity=0.9):
        """A rows x cols rectangle with unit gridlines. By default it is a "smushed"
        rectangle: purple, partly see-through, with black gridlines."""
        if fill_opacity is None:
            fill_opacity = LCM_FILL_OPACITY if fill == LCM_COLOR else M_FILL_OPACITY
        rect = Rectangle(width=cols * unit, height=rows * unit, stroke_color=WHITE, stroke_width=3,
                         fill_color=fill or M_COLOR, fill_opacity=fill_opacity)
        grid = self.unit_grid(rect, rows, cols, unit, grid_color, grid_opacity,
                              width=1.5 if grid_color == BLACK else 1)
        return VGroup(rect, grid)

    def purple_rect(self, rows, cols, unit, anchor, fill=None):
        """A smushed rectangle (pink, or violet if fill=LCM_COLOR) whose bottom-left
        corner sits at `anchor`."""
        return self.grid_rect(rows, cols, unit, fill=fill).move_to(np.array([*anchor[:2], 0]), aligned_edge=DL)

    def mini_tiles(self, rect, rows, cols, f, unit, color):
        """f x f tiles covering a rows x cols rectangle drawn at `unit` size."""
        tiles = VGroup()
        top_left = rect.get_corner(UL)
        for r in range(rows // f):
            for c in range(cols // f):
                tile = Square(side_length=f * unit, fill_color=color, fill_opacity=1,
                              stroke_color=BLACK, stroke_width=1.5)
                tile.move_to(top_left + RIGHT * (c + 0.5) * f * unit + DOWN * (r + 0.5) * f * unit)
                tile.grid_row, tile.grid_col = r, c
                tile.home = tile.get_center().copy()
                tiles.add(tile)
        return tiles

    def mini_squish(self, tiles, rect, f, unit, vertical, color=None):
        """Squish every tile by f, vertically (packed down) or horizontally (packed
        left); the squished tiles turn purple."""
        op = LCM_FILL_OPACITY if color == LCM_COLOR else M_FILL_OPACITY
        if vertical:
            n_rows = max(t.grid_row for t in tiles) + 1
            bottom = rect.get_bottom()[1]
            return [t.animate.stretch_to_fit_height(unit)
                     .move_to([t.home[0], bottom + (n_rows - t.grid_row - 0.5) * unit, 0])
                     .set_fill(color or M_COLOR, opacity=op) for t in tiles]
        left = rect.get_left()[0]
        return [t.animate.stretch_to_fit_width(unit)
                 .move_to([left + (t.grid_col + 0.5) * unit, t.home[1], 0])
                 .set_fill(color or M_COLOR, opacity=op) for t in tiles]

    def mini_restore(self, tiles, f, unit, color):
        """Put squished tiles back to full size and color."""
        return [t.animate.stretch_to_fit_width(f * unit).stretch_to_fit_height(f * unit)
                 .move_to(t.home).set_fill(color, opacity=1) for t in tiles]

    # ---- text helpers ------------------------------------------------------
    def left_block(self, lines, y, scale=TEXT_SCALE):
        """Several lines of text, left-aligned with each other; the block is centered.
        Each line is a list of (text, color) pieces (color None = white)."""
        block = VGroup()
        for pieces in lines:
            line = Tex(*[p for p, _ in pieces])
            for i, (_, color) in enumerate(pieces):
                if color:
                    line[i].set_color(color)
            block.add(line)
        block.arrange(DOWN, buff=0.22, aligned_edge=LEFT).scale(scale)
        if block.width > 12.8:
            block.scale(12.8 / block.width)
        return block.move_to([0, y, 0])

    # ---- the [M box] --?--> [LCM box] layout --------------------------------
    def build_compare(self, text_w):
        """[box: M = (a x b)/f]  --?-->  [box: LCM formula], laid out symmetrically:
        both boxes are the same size and the same distance from the centered arrow,
        so the outer edges are the same distance from the sides of the screen. The
        whole row is about as wide as the text above it (`text_w`)."""
        num_ab = rf"{tc(A_COLOR, 'a')} {TIMES} {tc(B_COLOR, 'b')}"
        m_eq = MathTex(tc(M_COLOR, "M"), "=", dfrac(num_ab, tc(F_COLOR, "f")))
        formula, parts = self.build_formula(scale=1.0)
        pad, gap, arrow_len = 0.25, 0.3, 1.0
        inner = max(m_eq.width, formula.width)
        s = (text_w + COMPARE_EXTRA_W - arrow_len - 2 * gap - 4 * pad) / (2 * inner)
        s = max(0.6, min(1.1, s))
        m_eq.scale(s)
        formula.scale(s)
        box_w = max(m_eq.width, formula.width) + 2 * pad
        box_h = max(m_eq.height, formula.height) + 2 * pad
        x_c = arrow_len / 2 + gap + box_w / 2
        m_box = Rectangle(width=box_w, height=box_h, stroke_color=WHITE, stroke_width=3)
        m_box.move_to([-x_c, COMPARE_Y, 0])
        lcm_box = m_box.copy().move_to([x_c, COMPARE_Y, 0])
        m_eq.move_to(m_box)
        formula.move_to(lcm_box)
        q_arrow = Arrow([-arrow_len / 2, COMPARE_Y, 0], [arrow_len / 2, COMPARE_Y, 0], buff=0,
                        stroke_width=5, color=WHITE, max_tip_length_to_length_ratio=0.2)
        q_mark = MathTex("?").scale(1.2).next_to(q_arrow, UP, buff=0.15)
        return m_eq, m_box, q_arrow, q_mark, formula, parts, lcm_box, s

    def gradient_arrow(self, length):
        """An arrow that fades from yellow (f) at its start to reddish-orange (GCF) at its tip."""
        arrow = Arrow(LEFT * length / 2, RIGHT * length / 2, buff=0, stroke_width=7,
                      max_tip_length_to_length_ratio=0.25)
        arrow.set_stroke(color=[F_COLOR, GCF_COLOR], family=False)
        arrow.set_sheen_direction(RIGHT)
        arrow.tip.set_fill(GCF_COLOR, opacity=1).set_stroke(GCF_COLOR)
        return arrow

    def fg_label(self, left_tex, left_color, right_tex, right_color):
        """Boxed, centered 'left --> right' with the gradient arrow (e.g. f --> GCF(a,b))."""
        left = MathTex(tc(left_color, left_tex)).scale(FG_SCALE)
        right = MathTex(tc(right_color, right_tex)).scale(FG_SCALE)
        group = VGroup(left, self.gradient_arrow(FG_ARROW_LEN), right).arrange(RIGHT, buff=0.3)
        group.move_to([0, FG_Y, 0])
        box = SurroundingRectangle(group, color=WHITE, buff=0.25, stroke_width=3)
        return group, box

    def place_abf(self, mob):
        """Shrink something built for the usual a/b/f box and move it to the
        corner spot used in the final 8x12 example."""
        mob.scale(ABF_SCALE, about_point=GEOM_BOX_CENTER)
        mob.shift(ABF_POS - GEOM_BOX_CENTER)
        return mob

    def show_small_rectangles(self, keep):
        """5x7 with 1x1 tiles, then 6x8 with 2x2 GCF tiles, then 6x9 with 3x3 GCF tiles.
        Each rectangle's a, b and f are shown in the box at the top right."""
        # ---------------------------------------------------------- 5 x 7
        # [Show:] (in the box) a = 5, b = 7
        self.rows, self.cols = 5, 7
        set_sides(5, 7)
        self.geom_box = Rectangle(width=GEOM_BOX_W, height=2.6, stroke_color=WHITE, stroke_width=4)
        self.geom_box.move_to(GEOM_BOX_CENTER)
        self.val_a = self.box_val("a", 5, A_COLOR, 0)
        self.val_b = self.box_val("b", 7, B_COLOR, 1)
        self.play(Create(self.geom_box), Write(self.val_a), Write(self.val_b), run_time=1.5)
        self.wait(1)

        # The 5x7 rectangle appears; its side labels come from the box's numbers.
        self.rect = self.build_rect(5, 7)
        self.gridlines = self.make_gridlines(self.rect)
        self.left_lab = self.left_label("5")
        self.bottom_lab = self.bottom_label("7")
        self.play(Create(self.rect), run_time=1)
        self.play(
            Create(self.gridlines, lag_ratio=0.05),
            TransformFromCopy(self.val_a[2], self.left_lab),
            TransformFromCopy(self.val_b[2], self.bottom_lab),
            run_time=1.5,
        )
        # [Show:] (in the box) f = ?
        self.f_line = self.box_f()
        self.play(Write(self.f_line), run_time=1)
        self.wait(1)

        # [Show:] (left-aligned, under the rectangle)
        #   Since GCF(5,7) = 1, we can only cover this rectangle with
        #   1x1 tiles, which just gives us the same rectangle!
        since_1 = Tex("Since ", r"$\text{GCF}(5,7)$", " $=$ ", "$1$", ", we can only cover this rectangle with")
        since_1[1].set_color(GCF_COLOR)
        since_1[3].set_color(GCF_COLOR)
        since_2 = Tex(r"$1 \times 1$ tiles, which just gives us the same rectangle!")
        since_text = VGroup(since_1, since_2).arrange(DOWN, buff=0.22, aligned_edge=LEFT).scale(0.95)
        self.caption(since_text, CAPTION_Y)
        self.play(Write(since_1), run_time=2)
        self.play(Write(since_2), run_time=2)
        self.wait(0.5)

        # Orange 1x1 tiles cover the rectangle while f = ? becomes f = 1 in the box.
        tiles1 = self.make_tile_set(1)
        f_one = self.box_f(1, TILE_COLORS[1])
        self.play(
            LaggedStart(*[FadeIn(t) for t in tiles1], lag_ratio=0.04),
            ReplacementTransform(self.f_line, f_one),
            run_time=2.5,
        )
        self.f_line = f_one
        self.wait(2)

        # [Show:] -> That's not very helpful... we'll come back to this rectangle later
        not_helpful = self.caption(
            Tex(r"That's not very helpful\dots we'll come back to this rectangle later").scale(0.95),
            CAPTION_Y)
        self.play(ReplacementTransform(since_text, not_helpful), run_time=1.5)
        self.wait(3)

        # ---------------------------------------------------------- 6 x 8
        # [Show:] the box becomes a = 6, b = 8, f = ?, and the rectangle grows to 6 x 8
        self.change_rect(6, 8, extra=[FadeOut(tiles1), FadeOut(not_helpful)])
        self.wait(1)

        # [Show:] Since GCF(6,8) = 2... we can cover this in 2x2 tiles!
        not_yet = Tex("Since ", r"$\text{GCF}(6,8) = 2$", r"\dots{} we can cover this in ",
                      r"$2 \times 2$ tiles", "!").scale(1.1)
        not_yet[1].set_color(GCF_COLOR)
        not_yet[3].set_color(GCF_COLOR)
        self.caption(not_yet)
        self.play(Write(not_yet), run_time=1.5)
        self.wait(3)

        # f = ? becomes f = 2 (reddish-orange) as the 2x2 GCF tiles cover the rectangle
        leftovers = self.gcf_squish(2, extra=[FadeOut(not_yet)])

        # ---------------------------------------------------------- 6 x 9
        # [Show:] the box becomes a = 6, b = 9, f = ?; the 6x8 tiles and text clear first
        self.play(*[FadeOut(m) for m in leftovers], run_time=1)
        self.change_rect(6, 9)
        self.wait(1.5)

        # f = ? becomes f = 3 (reddish-orange) as the 3x3 GCF tiles cover the rectangle
        leftovers = self.gcf_squish(3)

        # ---------------------------------------------------------- on to 8 x 12
        # Everything but the title and the box clears.
        self.play(
            *[FadeOut(m) for m in leftovers],
            FadeOut(self.rect), FadeOut(self.gridlines),
            FadeOut(self.left_lab), FadeOut(self.bottom_lab),
            run_time=1,
        )
        self.wait(0.5)


    # =================================================================
    # The video
    # =================================================================
    def construct(self):
        self.camera.background_color = BLACK

        # -------------------------------------------------------------
        # [ShowTitle:] The Magic Formula  (stays for the whole video)
        # -------------------------------------------------------------
        if HAVE_PANGO:
            title = Text("The Magic Formula", weight=BOLD).scale(0.9)
        else:
            # No-Pango mode: bold LaTeX text (looks slightly different from Text).
            title = Tex(r"\textbf{The Magic Formula}").scale(1.0)
        title.to_edge(UP, buff=0.4)
        underline = Line(LEFT, RIGHT).set_width(title.width + 0.6)
        underline.next_to(title, DOWN, buff=0.15).set_stroke(GREY_B, 2)
        keep = [title, underline]      # clear_stage() leaves these alone

        self.play(Write(title), Create(underline))
        self.wait(1)

        # =============================================================
        # SECTION 1: Recap - when is LCM(a,b) = a x b ?
        # =============================================================
        # NARRATION: "We wanted to figure out when the Least Common Multiple is
        #             the same as a times b..."
        question = MathTex(
            r"\text{When does }", self.fn_tex("LCM", "a", "b"), "=", "a", r"\times", "b", "?"
        ).scale(1.4)
        question[1].set_color(LCM_COLOR)
        question[3].set_color(A_COLOR)
        question[5].set_color(B_COLOR)
        question[4].set_color(TIMES_COLOR)   # the multiplication symbol
        question.move_to(UP * 0.8)
        self.play(Write(question), run_time=1.5)
        self.wait(4)

        # NARRATION: "...And you should have seen that our Least Common Multiple is
        #             the same as our product whenever our Greatest Common Factor
        #             is equal to 1."
        answer = MathTex(r"\text{When }", self.fn_tex("GCF", "a", "b"), "=", "1", "!").scale(1.6)
        answer[1].set_color(GCF_COLOR)
        answer.move_to(DOWN * 1.0)
        self.wait(4)
        self.play(Write(answer), run_time=1.2)
        self.wait(3.5)

        # [Clear non-title text]
        self.clear_stage(keep)

        # =============================================================
        # SECTION 2: The chart and the pattern
        # =============================================================
        # Table layout: four columns (the pair, LCM, a x b, GCF), four rows.
        # Same pairs as the Video 2 Review chart on the website.
        col_x = {"pair": -4.9, "lcm": -1.7, "prod": 1.5, "gcf": 4.7}
        header_y = 1.7
        row_ys = [0.55, -0.4, -1.35, -2.3]
        data = [  # (a, b, LCM, a x b, GCF)
            (5, 7, 35, 35, 1),
            (6, 8, 24, 48, 2),
            (6, 9, 18, 54, 3),
            (8, 12, 24, 96, 4),
        ]

        # Column titles. These same mobjects later slide into the formula.
        pair_title = MathTex("(a,b)").scale(0.9).move_to([col_x["pair"], header_y, 0])
        lcm_title = MathTex(self.fn_tex("LCM", "a", "b"), color=LCM_COLOR).scale(0.9)
        prod_title = MathTex("a", r"\times", "b").scale(0.9)
        prod_title[0].set_color(A_COLOR)
        prod_title[1].set_color(TIMES_COLOR)
        prod_title[2].set_color(B_COLOR)
        gcf_title = MathTex(self.fn_tex("GCF", "a", "b"), color=GCF_COLOR).scale(0.9)
        lcm_title.move_to([col_x["lcm"], header_y, 0])
        prod_title.move_to([col_x["prod"], header_y, 0])
        gcf_title.move_to([col_x["gcf"], header_y, 0])

        h_line = Line([-6.4, 1.25, 0], [6.4, 1.25, 0]).set_stroke(GREY_B, 2)
        v_line = Line([-3.3, 2.05, 0], [-3.3, -2.75, 0]).set_stroke(GREY_B, 2)

        # Entries, built row by row and also grouped by column for highlighting.
        row_groups = []
        columns = {"lcm": [lcm_title], "prod": [prod_title], "gcf": [gcf_title]}
        for (a, b, lcm_val, prod_val, gcf_val), y in zip(data, row_ys):
            cells = [
                MathTex(f"({a},{b})").scale(0.9).move_to([col_x["pair"], y, 0]),
                MathTex(str(lcm_val), color=LCM_COLOR).move_to([col_x["lcm"], y, 0]),
                MathTex(str(prod_val), color=AB_COLOR).move_to([col_x["prod"], y, 0]),
                MathTex(str(gcf_val), color=GCF_COLOR).move_to([col_x["gcf"], y, 0]),
            ]
            columns["lcm"].append(cells[1])
            columns["prod"].append(cells[2])
            columns["gcf"].append(cells[3])
            row_groups.append(VGroup(*cells))

        # [Show:] the chart (headers first, then one row at a time)
        self.play(
            Write(pair_title), Write(lcm_title), Write(prod_title), Write(gcf_title),
            Create(h_line), Create(v_line),
            run_time=1.5,
        )
        for row in row_groups:
            self.play(FadeIn(row, shift=UP * 0.15), run_time=0.8)
        self.wait(1)

        # NARRATION: "You may have spotted an even deeper pattern... if we divide
        #             the numbers in the second column by the numbers in the third
        #             column, we get the numbers in the first column..."
        self.wait(2)

        # [Show:] temporarily ENLARGE each column's text, one column at a time:
        # second column, third column, then first column.
        # Second column (a x b)
        self.flash_enlarge(columns["prod"], hold=2)

        # Third column (GCF). Division symbols appear, centered between the 2nd
        # and 3rd column entries, as this column is enlarged.
        div_x = (col_x["prod"] + col_x["gcf"]) / 2
        div_signs = VGroup(*[MathTex(r"\div").move_to([div_x, y, 0]) for y in row_ys])
        self.flash_enlarge(columns["gcf"], hold=2, extra=[FadeIn(div_signs)])

        # First column (LCM). Equal signs appear, centered between the 1st and
        # 2nd column entries, just before this column is enlarged.
        eq_x = (col_x["lcm"] + col_x["prod"]) / 2
        equal_signs = VGroup(*[MathTex("=").move_to([eq_x, y, 0]) for y in row_ys])
        self.play(FadeIn(equal_signs), run_time=0.8)
        self.wait(0.7)
        self.flash_enlarge(columns["lcm"], hold=2.5)

        # NARRATION: "This pattern is suggesting a certain formula! A formula where
        #             the Least Common Multiple of a and b is equal to their
        #             product divided by their Greatest Common Factor."
        self.wait(2)

        # The whole chart (everything except the three column titles) disappears
        # completely BEFORE the formula is shown.
        chart_rest = [pair_title, h_line, v_line, div_signs, equal_signs] + list(row_groups)
        self.play(*[FadeOut(m) for m in chart_rest], run_time=1.2)
        self.wait(1)

        # [Show:] the column titles move into the equation
        formula, parts = self.build_formula(scale=1.4)
        formula.move_to(UP * 0.3)
        self.play(
            ReplacementTransform(lcm_title, parts["lcm"]),
            ReplacementTransform(prod_title, parts["num"]),
            ReplacementTransform(gcf_title, parts["den"]),
            FadeIn(parts["eq"]),
            Create(parts["bar"]),
            run_time=2,
        )
        self.wait(5)

        # =============================================================
        # SECTION 3: "But why?"
        # =============================================================
        # NARRATION: "But let's not get ahead of ourselves. Why should we expect
        #             this type of connection between common factors and common
        #             multiples?"
        self.wait(4.5)
        but_why = Tex("But why?").scale(1.6)
        but_why.move_to(DOWN * 2.0)
        self.play(Write(but_why), run_time=1)
        self.wait(1.5)

        # "But why?" is removed first, then the lead-in to the rectangles.
        self.play(FadeOut(but_why), run_time=0.8)
        # NARRATION: "To get an idea, let's look at some rectangles."
        idea = Tex("To get an idea, let's look at some rectangles and our factor tiles.").scale(1.15)
        if idea.width > 12.8:                       # safety: never wider than the screen
            idea.scale(12.8 / idea.width)
        idea.move_to(DOWN * 2.0)
        self.play(Write(idea), run_time=2)
        self.wait(3)
        self.clear_stage(keep)

        # =============================================================
        # SECTION 4: Rectangles 5x7, 6x8 (2x2 GCF tiles) and 6x9 (3x3 GCF tiles)
        # =============================================================
        self.show_small_rectangles(keep)

        # =============================================================
        # SECTION 5: The 8 x 12 rectangle (as before)
        # =============================================================
        self.rows, self.cols = ROWS, COLS
        set_sides(8, 12)
        box_line = self.box_line

        # [Show:] (in the box) a = 8, b = 12, f = ?   and the labelled 8x12 rectangle.
        # NARRATION: "Let's look at one more example: a = 8 and b = 12."
        val_a = self.box_val("a", 8, A_COLOR, 0)
        val_b = self.box_val("b", 12, B_COLOR, 1)
        f_eq = self.box_f()
        self.play(
            ReplacementTransform(self.val_a, val_a),
            ReplacementTransform(self.val_b, val_b),
            ReplacementTransform(self.f_line, f_eq),
            run_time=1.2,
        )
        self.wait(1)

        self.rect = Rectangle(
            width=self.cols * UNIT, height=self.rows * UNIT,
            stroke_color=WHITE, stroke_width=4,
            fill_color=RECT_FILL, fill_opacity=0.35,
        ).move_to(RECT_CENTER)
        gridlines = self.make_gridlines(self.rect)
        self.left_lab = self.left_label("8")
        self.bottom_lab = self.bottom_label("12")

        self.play(Create(self.rect), run_time=1)
        self.play(
            Create(gridlines, lag_ratio=0.05),
            TransformFromCopy(val_a[2], self.left_lab),
            TransformFromCopy(val_b[2], self.bottom_lab),
            run_time=1.5,
        )
        self.wait(1)

        # NARRATION: "But what should our factor f be?"   (the f = ? line is already in the box)
        self.play(Indicate(f_eq, color=WHITE, scale_factor=1.15), run_time=1)
        self.wait(2)

        # =============================================================
        # SECTION 5b: The tiles that worked (1x1, 2x2, 4x4)
        # =============================================================
        # NARRATION: "We saw in the first part of this module that 2x2 and 4x4
        #             tiles worked to cover this rectangle"
        self.wait(2)
        # The two tiles stack beside the rectangle, centered on it vertically.
        tile_list = VGroup()
        for size in (2, 4):
            demo = Square(
                side_length=size * UNIT,
                fill_color=TILE_COLORS[size], fill_opacity=1,
                stroke_color=BLACK, stroke_width=1.5,
            )
            demo_label = MathTex(rf"{size} \times {size}", color=TILE_COLORS[size]).scale(0.8)
            demo_label.next_to(demo, RIGHT, buff=0.3)
            tile_list.add(VGroup(demo, demo_label))
        tile_list.arrange(DOWN, buff=0.55, aligned_edge=LEFT)
        tile_list.move_to([-5.2, self.rect.get_center()[1], 0])
        for item in tile_list:
            self.play(FadeIn(item[0]), Write(item[1]), run_time=1)
            self.wait(0.8)
        self.wait(1)

        # [Show:] (in the box) f = 2, 4, with the numbers color-coded like the tiles
        # NARRATION: "So this means that f could be 2 or 4."
        f_vals = MathTex("f", "=", "2", ",", "4").scale(1.1)
        f_vals[2].set_color(TILE_COLORS[2])
        f_vals[4].set_color(TILE_COLORS[4])
        box_line(f_vals, GEOM_BOX_LINE_YS[2])
        self.play(ReplacementTransform(f_eq, f_vals), run_time=1.2)
        self.wait(2.5)

        # =============================================================
        # SECTION 5c: Dividing by 2 with 2x2 tiles
        # =============================================================
        # NARRATION: "We can use these tiles to help us visualize the division we
        #             were talking about before. Let's start with the 2x2 tile"
        self.wait(5)
        tiles2 = self.make_tile_set(2)
        # "f = 1, 2, 4" becomes "f = 2", with f (and the 2) in the 2x2 tile's yellow.
        f_two = MathTex("f", "=", "2").scale(1.1)
        f_two[0].set_color(TILE_COLORS[2])
        f_two[2].set_color(TILE_COLORS[2])
        box_line(f_two, GEOM_BOX_LINE_YS[2])
        self.play(
            FadeOut(tile_list),
            LaggedStart(*[FadeIn(t) for t in tiles2], lag_ratio=0.08),
            ReplacementTransform(f_vals, f_two),
            run_time=2.5,
        )
        self.wait(1)

        # [Show:] (below rectangle) 12 x 8 / 2
        self.expr = MathTex(frac_expr(12, 8, 2)).scale(1.1).move_to(EXPR_CENTER)
        self.play(Write(self.expr), run_time=1.2)
        self.wait(1.5)

        # [Show:] 12 x (8 / 2) -- and "8 / 2" replaces the 8 on the rectangle
        # NARRATION: "If we were to think of our fraction as 12 being multiplied by 8 / 2"
        # The first equation slides to the lower LEFT (the same layout the 4x4
        # scene uses), so it never collides with the "12 / 2" label that will
        # sit under the rectangle later.
        left_expr = MathTex(paren_expr(12, 8, 2)).scale(1.1).move_to(EXPR_LEFT)
        self.play(
            ReplacementTransform(self.expr, left_expr),
            self.swap_left(dfrac(tc(A_COLOR, "8"), den_num(2))),
            run_time=1.2,
        )
        self.wait(3)

        # [Show:] gridlines through the tiles; every 2x2 tile squishes DOWN to 2 wide x 1 tall.
        # NARRATION: "This would look like squishing our 2x2 tiles by a factor of 2
        #             on the side with length 8"
        # While the tiles squish, the "8 / 2" label glides down so it stays
        # centered on the squished stack of tiles the whole time.
        stack_center_y = self.rect.get_bottom()[1] + (self.rows / 2) * UNIT / 2
        self.play(self.show_grid_through_tiles(tiles2, gridlines), run_time=1)
        self.play(
            *self.squish_rows(tiles2, 2, 2),
            self.left_lab.animate.set_y(stack_center_y),
            run_time=2.5,
        )
        self.wait(4)

        # [Show:] 12 x (8/2) -> 12 x 4, and 4 replaces 8/2 on the rectangle
        # NARRATION: "And this leaves us with 4 rows of 12, in other words: a
        #             multiple of 12!"
        left_res = MathTex(purple_result(12, 4)).scale(1.1).move_to(EXPR_LEFT)
        bg_rows2 = self.make_black_grid(self.cols, self.rows // 2)    # black grid under the squished tiles
        # The squished tiles turn purple: squishing gives us a common multiple.
        self.play(
            ReplacementTransform(left_expr, left_res),
            self.swap_left("4", y=stack_center_y, color=M_COLOR),
            tiles2.animate.set_fill(M_COLOR, opacity=0.55),   # pink, still partially transparent
            FadeIn(bg_rows2),                                    # black gridlines under the squished tiles
            run_time=1.2,
        )
        self.wait(3)

        # [Show:] 8 x 12 / 2   (tiles return to full size; the new equation appears lower RIGHT)
        right_expr = MathTex(frac_expr(8, 12, 2)).scale(1.1).move_to(EXPR_RIGHT)
        self.play(
            FadeIn(right_expr),
            self.swap_left("8"),
            *self.restore_tiles(tiles2, 2),
            FadeOut(bg_rows2),
            run_time=1.5,
        )
        self.wait(1)

        # [Show:] 8 x 12 / 2 -> 8 x (12 / 2); "12 / 2" replaces the 12 on the rectangle
        # NARRATION: "On the other hand, we can think of our fraction as 8 being
        #             multiplied by 12 / 2"
        right_paren = MathTex(paren_expr(8, 12, 2)).scale(1.1).move_to(EXPR_RIGHT)
        self.play(
            ReplacementTransform(right_expr, right_paren),
            self.swap_bottom(dfrac(tc(B_COLOR, "12"), den_num(2))),
            run_time=1.2,
        )
        self.wait(3.5)

        # [Show:] each 2x2 tile squishes to 1 wide x 2 tall (leftward) -> 6 columns
        # NARRATION: "This would look like squishing our 2x2 tiles by a factor of 2
        #             on the side with length 12"
        # The "12 / 2" label glides left with the squish, staying centered on the tiles.
        stack_center_x = self.rect.get_left()[0] + (self.cols / 2) * UNIT / 2
        self.play(
            *self.squish_cols(tiles2, 2, 2),
            self.bottom_lab.animate.set_x(stack_center_x),
            run_time=2.5,
        )
        self.wait(5)

        # [Show:] 8 x (12/2) -> 8 x 6; 6 replaces 12/2 on the rectangle
        # NARRATION: "And this leaves us with 6 columns of 8, in other words: a
        #             multiple of 8!"
        right_res = MathTex(purple_result(8, 6)).scale(1.1).move_to(EXPR_RIGHT)
        bg_cols2 = self.make_black_grid(self.cols // 2, self.rows)
        self.play(
            ReplacementTransform(right_paren, right_res),
            self.swap_bottom("6", x=stack_center_x, color=M_COLOR),
            tiles2.animate.set_fill(M_COLOR, opacity=0.55),   # pink, still partially transparent
            FadeIn(bg_cols2),                                    # black gridlines under the squished tiles
            run_time=1.2,
        )
        self.wait(4.8)

        # NARRATION: "Whether we think of our fraction as 8x6 ... Or as 12x4"
        # The two expressions already on screen (12 x 4 on the left, 8 x 6 on the
        # right) stay where they are; they are NOT erased and redisplayed.
        self.wait(4.4)

        # [Show:] 12 x 4 = 48 = 8 x 6
        # NARRATION: "The result is 48, which is a common multiple of 8 and 12."
        # eq48 is built only to find where each piece belongs. The two expressions
        # already on screen simply SLIDE toward the middle (they are not
        # transformed), while "= 48 =" fades in between them -- the same way the
        # 24 equation is made at the end.
        eq48 = MathTex(
            result_expr(12, 4), "=", "48", "=", result_expr(8, 6)
        ).scale(1.3).move_to(EXPR_CENTER)
        eq48[2].set_color(M_COLOR)               # 48 is pink
        self.play(
            left_res.animate.scale(1.3 / 1.1).move_to(eq48[0].get_center()),
            right_res.animate.scale(1.3 / 1.1).move_to(eq48[4].get_center()),
            FadeIn(eq48[1]), FadeIn(eq48[2]), FadeIn(eq48[3]),
            run_time=1.5,
        )
        eq48_items = [left_res, eq48[1], eq48[2], eq48[3], right_res]
        self.wait(3.5)

        # [Show:] 48 IS a common multiple... but 48 =/= LCM(8,12)   (all purple)
        # NARRATION: "It is NOT the LEAST common multiple, though."
        not_lcm = MathTex(
            "48", r"\text{ IS a }", r"\text{common multiple}", r"\dots\text{ but }",
            "48", r"\neq", self.fn_tex("LCM", 8, 12)
        ).scale(0.95).move_to(EXPR_CENTER)
        for i in (0, 2, 4):                      # both 48s and "common multiple": pink
            not_lcm[i].set_color(M_COLOR)
        not_lcm[6].set_color(LCM_COLOR)          # LCM(8,12): violet
        not_lcm_items = list(not_lcm)
        # (the pieces are individual scene members, so each piece is faded separately)
        self.play(
            *[FadeOut(piece) for piece in eq48_items],
            *[FadeIn(m) for m in not_lcm_items[:4]],
            run_time=1.2,
        )
        self.wait(1.5)
        self.play(*[FadeIn(m) for m in not_lcm_items[4:]], run_time=1)
        self.wait(2)

        # =============================================================
        # SECTION 5d: Dividing by 4 with 4x4 tiles (the GREATEST common factor)
        # =============================================================
        # NARRATION: "Remember, the greater our denominator, the smaller our number
        #             will be. If we use the GREATEST common factor: 4, this will work."
        self.wait(5)
        tiles4 = self.make_tile_set(4)
        # "f = 2" becomes "f = 4", with f (and the 4) in the 4x4 tile's reddish-orange.
        f_four = MathTex("f", "=", "4").scale(1.1)
        f_four[0].set_color(TILE_COLORS[4])
        f_four[2].set_color(TILE_COLORS[4])
        box_line(f_four, GEOM_BOX_LINE_YS[2])
        self.play(
            *[FadeOut(m) for m in not_lcm_items],
            FadeOut(tiles2),
            FadeOut(bg_cols2),
            ReplacementTransform(f_two, f_four),
            self.swap_left("8"),
            self.swap_bottom("12"),
            run_time=1,
        )
        self.play(LaggedStart(*[FadeIn(t) for t in tiles4], lag_ratio=0.2), run_time=2)

        # [Show:] (below rectangle) 12 x 8 / 4
        self.expr = MathTex(frac_expr(12, 8, 4)).scale(1.1).move_to(EXPR_CENTER)
        self.play(Write(self.expr), run_time=1.2)
        self.wait(2)

        # NARRATION: "Similarly to before, we can think of our fraction as 12 being
        #             multiplied by 8 over 4 and squish the side of length 8 by a
        #             factor of 4, giving us 12 times 2"
        # The expression slides below + left and becomes 12 x (8/4).
        left_expr4 = MathTex(paren_expr(12, 8, 4)).scale(1.1).move_to(EXPR_LEFT)
        self.play(
            ReplacementTransform(self.expr, left_expr4),
            self.swap_left(dfrac(tc(A_COLOR, "8"), den_num(4))),
            run_time=1.2,
        )
        self.wait(1.5)
        # Squish DOWN; the "8 / 4" label glides down so it stays centered on the tiles.
        stack_center_y4 = self.rect.get_bottom()[1] + (self.rows / 4) * UNIT / 2
        self.play(self.show_grid_through_tiles(tiles4, gridlines), run_time=1)
        self.play(
            *self.squish_rows(tiles4, 4, 4),
            self.left_lab.animate.set_y(stack_center_y4),
            run_time=2.5,
        )

        # [Show:] (below + left) 12 x (8/4) -> 12 x 2; 2 replaces 8/4 on the rectangle
        left_res4 = MathTex(purple_result(12, 2, LCM_COLOR)).scale(1.1).move_to(EXPR_LEFT)
        bg_rows4 = self.make_black_grid(self.cols, self.rows // 4)
        self.play(
            ReplacementTransform(left_expr4, left_res4),
            self.swap_left("2", y=stack_center_y4, color=LCM_COLOR),
            tiles4.animate.set_fill(LCM_COLOR, opacity=LCM_FILL_OPACITY),   # violet: smushed by the GCF
            FadeIn(bg_rows4),                                    # black gridlines under the squished tiles
            run_time=1.2,
        )
        self.wait(3)

        # NARRATION: "Alternatively, we can think of our fraction as 8 being
        #             multiplied by 12 over 4 and squish the other side by a factor
        #             of 4, giving us 8 times 3"
        # Tiles return to full size, then squish the other direction.
        self.play(
            self.swap_left("8"),
            *self.restore_tiles(tiles4, 4),
            FadeOut(bg_rows4),
            run_time=1.5,
        )
        right_expr4 = MathTex(paren_expr(8, 12, 4)).scale(1.1).move_to(EXPR_RIGHT)
        self.play(
            FadeIn(right_expr4),
            self.swap_bottom(dfrac(tc(B_COLOR, "12"), den_num(4))),
            run_time=1.2,
        )
        self.wait(1.5)
        # The "12 / 4" label glides left so it stays centered on the squished tiles.
        stack_center_x4 = self.rect.get_left()[0] + (self.cols / 4) * UNIT / 2
        self.play(
            *self.squish_cols(tiles4, 4, 4),
            self.bottom_lab.animate.set_x(stack_center_x4),
            run_time=2.5,
        )

        # [Show:] (below + right) 8 x (12/4) -> 8 x 3; 3 replaces 12/4 on the rectangle
        right_res4 = MathTex(purple_result(8, 3, LCM_COLOR)).scale(1.1).move_to(EXPR_RIGHT)
        bg_cols4 = self.make_black_grid(self.cols // 4, self.rows)
        self.play(
            ReplacementTransform(right_expr4, right_res4),
            self.swap_bottom("3", x=stack_center_x4, color=LCM_COLOR),
            tiles4.animate.set_fill(LCM_COLOR, opacity=LCM_FILL_OPACITY),   # violet: smushed by the GCF
            FadeIn(bg_cols4),                                    # black gridlines under the squished tiles
            run_time=1.2,
        )
        self.wait(2.5)

        # [Show:] 12 x 2 = 24 = 8 x 3
        # NARRATION: "Either way, the result is 24"
        eq24 = MathTex(
            result_expr(12, 2, LCM_COLOR), "=", "24", "=", result_expr(8, 3, LCM_COLOR)
        ).scale(1.3).move_to(EXPR_CENTER)
        eq24[2].set_color(LCM_COLOR)
        # As with 48: the two expressions on screen slide into the equation.
        self.play(
            left_res4.animate.scale(1.3 / 1.1).move_to(eq24[0].get_center()),
            right_res4.animate.scale(1.3 / 1.1).move_to(eq24[4].get_center()),
            FadeIn(eq24[1]), FadeIn(eq24[2]), FadeIn(eq24[3]),
            run_time=1.5,
        )
        eq24_items = [left_res4, eq24[1], eq24[2], eq24[3], right_res4]
        self.wait(1)

        # [Show:] 24 = LCM(8,12)
        # NARRATION: "And since we picked the biggest tile to squish down our
        #             rectangle, we know that this has to be our Least Common Multiple."
        is_lcm = MathTex("24", "=", self.fn_tex("LCM", 8, 12)).scale(1.3).move_to(EXPR_CENTER)
        is_lcm[0].set_color(LCM_COLOR)
        is_lcm[2].set_color(LCM_COLOR)
        self.wait(4)
        self.play(*[FadeOut(piece) for piece in eq24_items], FadeIn(is_lcm), run_time=1.2)
        self.wait(3)
        # =============================================================
        # SECTION 6: The algebra
        # =============================================================
        self.clear_stage(keep)

        # [Show:] Factor Tiles --> Common Areas   (yellow, pink)
        #   ->  Biggest Factor Tiles --> Smallest Common Area   (orange, violet)
        def tiles_areas(left, right, left_color, right_color):
            row = VGroup(Tex(left, color=left_color), MathTex(r"\longrightarrow"),
                         Tex(right, color=right_color)).arrange(RIGHT, buff=0.4).scale(1.25)
            if row.width > 12.8:
                row.scale(12.8 / row.width)
            return row.move_to(UP * 0.2)
        ta_1 = tiles_areas("Factor Tiles", "Common Areas", F_COLOR, M_COLOR)
        ta_2 = tiles_areas("Biggest Factor Tiles", "Smallest Common Area", GCF_COLOR, LCM_COLOR)
        self.play(Write(ta_1[0]), run_time=1)
        self.play(GrowFromEdge(ta_1[1], LEFT), Write(ta_1[2]), run_time=1.2)
        self.wait(2.5)
        self.play(*[ReplacementTransform(ta_1[i], ta_2[i]) for i in range(3)], run_time=1.5)
        self.wait(3)
        self.play(FadeOut(ta_2), run_time=0.8)
        self.wait(0.5)

        # [Show:] You might be wondering...
        #         "Can we really KNOW that this works for EVERY rectangle?"
        # The two lines are left-aligned with each other.
        wondering = VGroup(
            Tex(r"You might be wondering\dots"),
            Tex(r"``Can we really KNOW that this works for EVERY rectangle?''"),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).scale(1.05)
        if wondering.width > 12.8:                  # safety: never wider than the screen
            wondering.scale(12.8 / wondering.width)
        wondering.move_to(UP * 0.4)
        self.play(Write(wondering[0]), run_time=1.2)
        self.wait(1)
        self.play(Write(wondering[1]), run_time=2)
        self.wait(2)

        # The two lines move up to make room for the rectangles.
        self.play(wondering.animate.scale(0.9).move_to(UP * WONDER_TOP_Y), run_time=1)

        # [Show:] ONE a x b rectangle with an "a = , b = " box beside it. a and b jump
        # through different whole numbers (2 to 15) and the rectangle switches to the
        # matching size at the same moment -- no fading or morphing between rectangles.
        pick = ValueTracker(0)

        def current_pair():
            return FLASH_PAIRS[int(pick.get_value()) % len(FLASH_PAIRS)]

        def build_flash_rect():
            a_val, b_val = current_pair()
            rect = Rectangle(width=b_val * FLASH_UNIT, height=a_val * FLASH_UNIT,
                             stroke_color=WHITE, stroke_width=3,
                             fill_color=RECT_FILL, fill_opacity=0.35)
            rect.move_to(FLASH_RECT_POS)
            left, bottom = rect.get_left()[0], rect.get_bottom()[1]
            grid = VGroup(
                *[Line([left + i * FLASH_UNIT, bottom, 0], [left + i * FLASH_UNIT, rect.get_top()[1], 0])
                  for i in range(1, b_val)],
                *[Line([left, bottom + j * FLASH_UNIT, 0], [rect.get_right()[0], bottom + j * FLASH_UNIT, 0])
                  for j in range(1, a_val)],
            ).set_stroke(WHITE, width=1, opacity=0.45)
            return VGroup(rect, grid)

        def build_flash_box():
            a_val, b_val = current_pair()
            a_line = MathTex("a", "=", str(a_val)).scale(1.1)
            b_line = MathTex("b", "=", str(b_val)).scale(1.1)
            for line, color, dy in ((a_line, A_COLOR, 0.38), (b_line, B_COLOR, -0.38)):
                line[0].set_color(color)
                line[2].set_color(color)
                # the "=" signs line up at the box's center
                line.move_to(FLASH_BOX_POS + UP * dy)
                line.shift(RIGHT * (FLASH_BOX_POS[0] - line[1].get_center()[0]))
            return VGroup(a_line, b_line)

        flash_box = Rectangle(width=FLASH_BOX_W, height=1.9, stroke_color=WHITE, stroke_width=4).move_to(FLASH_BOX_POS)
        flash_rect = always_redraw(build_flash_rect)
        flash_vals = always_redraw(build_flash_box)
        flashing = VGroup(flash_rect, flash_box, flash_vals)

        # The pairs change at FLASH_RATE per second at first and speed up steadily,
        # so that all of FLASH_PAIRS go by in FLASH_TIME seconds.
        n_jumps = len(FLASH_PAIRS) - 1
        accel = 2 * (n_jumps - FLASH_RATE * FLASH_TIME) / FLASH_TIME ** 2

        def flash_index(t):
            return FLASH_RATE * t + accel * t * t / 2

        def keep_flashing(t0, t1, *anims):
            """a and b keep jumping (faster and faster) from time t0 to t1 while `anims` play."""
            i0, i1 = flash_index(t0), flash_index(t1)
            self.play(
                pick.animate(rate_func=lambda u: (flash_index(t0 + u * (t1 - t0)) - i0) / (i1 - i0)
                             ).set_value(i1 + 1e-6),
                *anims, run_time=t1 - t0,
            )

        self.play(FadeIn(flashing), run_time=0.8)
        keep_flashing(0, FLASH_TEXT_AT)

        # [Show:] (below, while the rectangles keep changing)
        #         Let's look at the math behind factors and multiples!
        math_text = Tex("Let's look at the math behind ", "factors", " and ", "multiples", "!").scale(1.1)
        math_text[1].set_color(F_COLOR)          # factors: yellow
        math_text[3].set_color(M_COLOR)          # multiples: pink
        if math_text.width > 12.8:
            math_text.scale(12.8 / math_text.width)
        math_text.move_to([0, MOVING_TEXT_Y, 0])
        keep_flashing(FLASH_TEXT_AT, FLASH_TEXT_AT + 2, Write(math_text))
        keep_flashing(FLASH_TEXT_AT + 2, FLASH_TIME)
        self.wait(1.5)

        flash_rect.clear_updaters()
        flash_vals.clear_updaters()
        self.play(FadeOut(wondering), FadeOut(flashing), FadeOut(math_text), run_time=1)

        # -------------------------------------------------------------
        # Common Multiples of a and b: ..., M, ...
        # -------------------------------------------------------------
        # NARRATION: "To understand this connection, let's think about what common
        #             multiples are. Let's say M is a common multiple of a and b."
        cm_label = Tex("Common Multiples of ", "$a$", " and ", "$b$", ":")
        cm_label[1].set_color(A_COLOR)
        cm_label[3].set_color(B_COLOR)
        cm_expr = MathTex(r"\dots,\ ", "M", r",\ \dots").scale(1.1)
        cm_expr[1].set_color(M_COLOR)
        VGroup(cm_label, cm_expr).arrange(RIGHT, buff=0.35).move_to(UP * 1.8)

        self.play(Write(cm_label), run_time=1.2)
        self.play(FadeIn(cm_expr, shift=LEFT * 0.2), run_time=1)
        self.wait(6)

        # NARRATION: "This means that M is equal to a multiplied by some number..."
        eq_a = MathTex("M", "=", "a", r"\times", "{?}").scale(1.4)
        eq_a[0].set_color(M_COLOR)
        eq_a[2].set_color(A_COLOR)
        eq_a[3].set_color(TIMES_COLOR)
        eq_a[4].set_color(QMARK_A_COLOR)     # color-coded "?"
        eq_a.move_to(UP * 0.2)
        self.play(Write(eq_a), run_time=1.2)
        self.wait(3.8)

        # NARRATION: "... and M must also be equal to b multiplied by some number"
        eq_b = MathTex("M", "=", "b", r"\times", "{?}").scale(1.4)
        eq_b[0].set_color(M_COLOR)
        eq_b[2].set_color(B_COLOR)
        eq_b[3].set_color(TIMES_COLOR)
        eq_b[4].set_color(QMARK_B_COLOR)     # color-coded "?"
        eq_b.move_to(DOWN * 1.0)
        eq_b.shift(RIGHT * (eq_a[1].get_center()[0] - eq_b[1].get_center()[0]))   # "=" under "="
        self.play(Write(eq_b), run_time=1.2)
        self.wait(3.8)

        # NARRATION: "So far, so good!"
        # The a-equation moves to the top left and the b-equation to the top right,
        # each in a box; the list is erased.
        target_a = eq_a.copy().scale(1 / 1.4).move_to(BOX_A_POS)
        target_b = eq_b.copy().scale(1 / 1.4).move_to(BOX_B_POS)
        box_a = SurroundingRectangle(target_a, color=A_COLOR, buff=0.25, stroke_width=4)
        box_b = SurroundingRectangle(target_b, color=B_COLOR, buff=0.25, stroke_width=4)
        self.play(
            FadeOut(cm_label), FadeOut(cm_expr),
            Transform(eq_a, target_a), Transform(eq_b, target_b),
            Create(box_a), Create(box_b),
            run_time=1.5,
        )
        self.wait(1)

        # [Show:] a x b centered below the boxed equations
        # NARRATION: "Remember that a times b automatically checks these boxes for us."
        a_letter = MathTex(tc(A_COLOR, "a")).scale(1.8)
        ab_times = MathTex(TIMES).scale(1.8)
        b_letter = MathTex(tc(B_COLOR, "b")).scale(1.8)
        # a, x and b share a baseline-ish line (aligned on the bottom of a and b),
        # and sit a bit low so the arrows rise toward the boxes.
        ab_pair = VGroup(a_letter, ab_times, b_letter).arrange(RIGHT, buff=0.32)
        b_letter.align_to(a_letter, DOWN)
        ab_times.match_y(a_letter)
        ab_pair.move_to(DOWN * 0.4)
        self.play(Write(a_letter), Write(ab_times), Write(b_letter), run_time=1)

        # [Show:] arrows from ab to the boxes, with checkmarks next to the boxes
        # Both arrows start at the same height just above the letters and end at
        # the inner half of each box's bottom edge (so they angle up symmetrically).
        arrow_start_y = ab_pair.get_top()[1] + 0.15
        arrow_to_a = self.make_arrow([a_letter.get_center()[0], arrow_start_y, 0],
                                     box_a.get_bottom() + RIGHT * 0.8 + DOWN * 0.08)
        arrow_to_b = self.make_arrow([b_letter.get_center()[0], arrow_start_y, 0],
                                     box_b.get_bottom() + LEFT * 0.8 + DOWN * 0.08)
        check_a = self.make_check().move_to(box_a.get_left() + LEFT * 0.5)
        check_b = self.make_check().move_to(box_b.get_right() + RIGHT * 0.5)
        self.play(GrowArrow(arrow_to_a), GrowArrow(arrow_to_b), run_time=1)
        self.play(Create(check_a), Create(check_b), run_time=0.8)
        self.wait(2.5)

        # =============================================================
        # SECTION 4: Common factors come in (the algebra proof)
        # =============================================================
        # NARRATION: "This is where common factors come in. Let's say f is a common
        #             factor of a and b."
        # The arrows and checks go away; a x b is pulled apart into a (left) and b (right).
        self.play(
            FadeOut(arrow_to_a), FadeOut(arrow_to_b), FadeOut(check_a), FadeOut(check_b),
            FadeOut(ab_times),
            run_time=0.8,
        )
        # Target spots: a and b end up on the same baseline (b is a taller letter,
        # so we align the bottoms rather than the centers).
        a_target = a_letter.copy().move_to(SIDE_A_POS)
        b_target = b_letter.copy().move_to(SIDE_B_POS).align_to(a_target, DOWN)
        self.play(
            a_letter.animate.move_to(a_target.get_center()),
            b_letter.animate.move_to(b_target.get_center()),
            run_time=1.2,
        )

        # f appears centered below, with arrows to both letters and the words
        # "Common Factor" centered BELOW f (both yellow). The arrows leave a little
        # room at both ends; their slopes follow from the end points.
        f_letter = MathTex(tc(F_COLOR, "f")).scale(1.6).move_to(F_POS)
        common_factor_text = Tex("Common Factor", color=F_COLOR).scale(0.9)
        common_factor_text.next_to(f_letter, DOWN, buff=0.25)
        f_arrow_a = self.make_arrow(f_letter.get_top() + UP * F_ARROW_GAP,
                                    a_target.get_bottom() + DOWN * F_ARROW_GAP, F_COLOR)
        f_arrow_b = self.make_arrow(f_letter.get_top() + UP * F_ARROW_GAP,
                                    b_target.get_bottom() + DOWN * F_ARROW_GAP, F_COLOR)
        self.play(Write(f_letter), run_time=0.8)
        self.play(
            GrowArrow(f_arrow_a), GrowArrow(f_arrow_b), Write(common_factor_text),
            run_time=1.2,
        )
        self.wait(3)

        # The arrows disappear first (to make room for the fractions).
        self.play(FadeOut(f_arrow_a), FadeOut(f_arrow_b), run_time=1)
        self.wait(1)

        # [Show:] a / f = L     (the letter a turns into this equation)
        # f and "Common Factor" disappear WHILE a turns into a / f = L.
        # NARRATION: "This means that a divided by f is a whole number, let's call
        #             that number L."
        a_over_f = MathTex(
            rf"{dfrac(tc(A_COLOR, 'a'), tc(F_COLOR, 'f'))} = {tc(M_COLOR, 'L')}"
        ).scale(1.2).move_to(SIDE_A_POS)
        self.play(
            ReplacementTransform(a_letter, a_over_f),
            FadeOut(f_letter), FadeOut(common_factor_text),
            run_time=1.5,
        )
        self.wait(1.5)

        # [Show:] L = the LENGTH of our vertically smushed rectangles
        l_text = Tex("$L$", " = the ", "LENGTH", " of our ", "vertically", " smushed", " rectangles")
        w_text = Tex("$W$", " = the ", "WIDTH", " of our ", "horizontally", " smushed", " rectangles")
        for line, way_color in ((l_text, A_COLOR), (w_text, B_COLOR)):
            for i in (0, 2, 6):                     # L / W, LENGTH / WIDTH, rectangles: purple
                line[i].set_color(M_COLOR)
            line[4].set_color(way_color)            # vertically: blue, horizontally: green
            line[5].set_color(F_COLOR)              # smushed: yellow
            if line.width > 12.8:
                line.scale(12.8 / line.width)
            line.move_to([0, LW_TEXT_Y, 0])
        self.play(Write(l_text), run_time=1.8)
        self.wait(1)

        # [Show:] the 8x12 rectangle (centered, 2x2 tiles) smushes VERTICALLY;
        # its left label becomes L = 4.
        demos = []
        for (rows, cols, f, tile_color), x in zip(DEMO_RECTS, (0,)):
            rect = Rectangle(width=cols * DEMO_UNIT, height=rows * DEMO_UNIT,
                             stroke_color=WHITE, stroke_width=3,
                             fill_color=RECT_FILL, fill_opacity=0.35).move_to([x, DEMO_Y, 0])
            grid = self.unit_grid(rect, rows, cols, DEMO_UNIT, WHITE, 0.45)
            tiles = self.mini_tiles(rect, rows, cols, f, DEMO_UNIT, tile_color)
            left = MathTex(str(rows), color=A_COLOR).scale(0.9).next_to(rect, LEFT, buff=0.2)
            bottom = MathTex(str(cols), color=B_COLOR).scale(0.9).next_to(rect, DOWN, buff=0.2)
            demos.append(dict(rows=rows, cols=cols, f=f, color=tile_color, rect=rect, grid=grid,
                              tiles=tiles, left=left, bottom=bottom))
        self.play(*[FadeIn(VGroup(d["rect"], d["grid"], d["tiles"], d["left"], d["bottom"])) for d in demos],
                  run_time=1.2)
        self.wait(1)
        anims = []
        for d in demos:
            anims += self.mini_squish(d["tiles"], d["rect"], d["f"], DEMO_UNIT, vertical=True,
                                      color=gcf_or_general(d["rows"], d["cols"], d["f"]))
            new_left = MathTex("L", "=", str(d["rows"] // d["f"]), color=M_COLOR).scale(0.9)
            new_left.next_to(d["rect"], LEFT, buff=0.2)
            new_left.set_y(d["rect"].get_bottom()[1] + d["rows"] // d["f"] * DEMO_UNIT / 2)
            anims.append(ReplacementTransform(d["left"], new_left))
            d["left"] = new_left
        self.play(*anims, run_time=2.5)
        self.wait(3)

        # [Show:] b / f = W     (the letter b turns into this equation)
        # NARRATION: "It also means that b divided by f is a whole number, let's call
        #             that number W."
        b_over_f = MathTex(
            rf"{dfrac(tc(B_COLOR, 'b'), tc(F_COLOR, 'f'))} = {tc(M_COLOR, 'W')}"
        ).scale(1.2).move_to(SIDE_B_POS)
        # The L line is replaced by the W line; the tiles return to full size.
        anims = [ReplacementTransform(b_letter, b_over_f), ReplacementTransform(l_text, w_text)]
        for d in demos:
            anims += self.mini_restore(d["tiles"], d["f"], DEMO_UNIT, d["color"])
            new_left = MathTex(str(d["rows"]), color=A_COLOR).scale(0.9).next_to(d["rect"], LEFT, buff=0.2)
            anims.append(ReplacementTransform(d["left"], new_left))
            d["left"] = new_left
        self.play(*anims, run_time=1.5)
        self.wait(1.5)

        # [Show:] the same two rectangles smush HORIZONTALLY; their bottom labels
        # become W = 3 and W = 6.
        anims = []
        for d in demos:
            anims += self.mini_squish(d["tiles"], d["rect"], d["f"], DEMO_UNIT, vertical=False,
                                      color=gcf_or_general(d["rows"], d["cols"], d["f"]))
            new_bottom = MathTex("W", "=", str(d["cols"] // d["f"]), color=M_COLOR).scale(0.9)
            new_bottom.next_to(d["rect"], DOWN, buff=0.2)
            new_bottom.set_x(d["rect"].get_left()[0] + d["cols"] // d["f"] * DEMO_UNIT / 2)
            anims.append(ReplacementTransform(d["bottom"], new_bottom))
            d["bottom"] = new_bottom
        self.play(*anims, run_time=2.5)
        self.wait(3)

        # The finished row "a x W = (a x b)/f = b x L" is built once so every piece
        # has its final position; the pieces are revealed one at a time below.
        frac_ab_f = dfrac(rf"{tc(A_COLOR, 'a')} {TIMES} {tc(B_COLOR, 'b')}", tc(F_COLOR, "f"))
        aq_str = rf"{tc(A_COLOR, 'a')} {TIMES} {tc(M_COLOR, 'W')}"     # a times W
        bp_str = rf"{tc(B_COLOR, 'b')} {TIMES} {tc(M_COLOR, 'L')}"     # b times L
        row = MathTex(aq_str, "=", frac_ab_f, "=", bp_str).scale(1.3).move_to([0, ROW_Y, 0])

        # [Show:] (a x b) / f      (the W line and the two rectangles clear to make room)
        # NARRATION: "Now let's look at a times b divided by f."
        ab_f = MathTex(frac_ab_f).scale(1.3).move_to(row[2])
        demo_mobs = [m for d in demos for m in (d["rect"], d["grid"], d["tiles"], d["left"], d["bottom"])]
        self.play(Write(ab_f), FadeOut(w_text), *[FadeOut(m) for m in demo_mobs], run_time=1.2)
        self.wait(2.4)

        # [Show:] a x (b/f)  ->  a x W
        # NARRATION: "We can write this as a times (b over f), which we can rewrite
        #             as a times W."
        a_times_bf = MathTex(
            rf"{tc(A_COLOR, 'a')} {TIMES} {dfrac(tc(B_COLOR, 'b'), tc(F_COLOR, 'f'))}"
        ).scale(1.3).move_to(row[0])
        aq = MathTex(aq_str).scale(1.3).move_to(row[0])
        self.play(TransformFromCopy(ab_f, a_times_bf), run_time=1.2)
        self.wait(1)
        self.flash_enlarge([b_over_f], hold=1)      # briefly enlarge  b / f = W
        self.play(ReplacementTransform(a_times_bf, aq), run_time=1.2)
        self.wait(2)

        # [Show:] b x (a/f)  ->  b x L
        # NARRATION: "We can also write this as b times (a over f), which we can
        #             rewrite as b times L."
        b_times_af = MathTex(
            rf"{tc(B_COLOR, 'b')} {TIMES} {dfrac(tc(A_COLOR, 'a'), tc(F_COLOR, 'f'))}"
        ).scale(1.3).move_to(row[4])
        bp = MathTex(bp_str).scale(1.3).move_to(row[4])
        self.play(TransformFromCopy(ab_f, b_times_af), run_time=1.2)
        self.wait(1)
        self.flash_enlarge([a_over_f], hold=1)      # briefly enlarge  a / f = L
        self.play(ReplacementTransform(b_times_af, bp), run_time=1.2)
        self.wait(2.3)

        # [Show:] a x W = (a x b)/f = b x L
        # NARRATION: "So that means a times b over f equals both a multiple of a
        #             and a multiple of b"
        self.play(FadeIn(row[1]), FadeIn(row[3]), run_time=1.5)
        self.wait(5.5)

        # [Show:] arrows from the a and the b in (a x b)/f up to their boxes, with checkmarks
        # NARRATION: "So this checks both of our boxes!"
        numerator = [g for g in ab_f[0] if g.get_center()[1] > ab_f.get_center()[1] + 0.05]
        a_glyph = min(numerator, key=lambda g: g.get_center()[0])
        b_glyph = max(numerator, key=lambda g: g.get_center()[0])
        row_arrow_a = self.make_arrow(a_glyph.get_top() + UP * 0.12,
                                      box_a.get_bottom() + RIGHT * 0.8 + DOWN * 0.08)
        row_arrow_b = self.make_arrow(b_glyph.get_top() + UP * 0.12,
                                      box_b.get_bottom() + LEFT * 0.8 + DOWN * 0.08)
        self.play(GrowArrow(row_arrow_a), GrowArrow(row_arrow_b), run_time=1)
        self.play(Create(check_a), Create(check_b), run_time=0.8)
        self.wait(2)

        # [Show:] the middle fraction becomes a purple M (a common multiple); the two
        # sides slide in so the equal signs stay close to the M.
        # NARRATION: "Which means that a times b over f is a common multiple!"
        m_row = MathTex(aq_str, "=", tc(M_COLOR, "M"), "=", bp_str).scale(1.3).move_to([0, ROW_Y, 0])
        self.play(FadeOut(row_arrow_a), FadeOut(row_arrow_b), run_time=0.6)
        self.play(
            ReplacementTransform(ab_f, m_row[2]),
            aq.animate.move_to(m_row[0]),
            row[1].animate.move_to(m_row[1]),
            row[3].animate.move_to(m_row[3]),
            bp.animate.move_to(m_row[4]),
            run_time=1.5,
        )
        self.wait(3)
        # =============================================================
        # SECTION 7: Return to the formula
        # =============================================================
        # NARRATION: "This tells us that we can find common multiples of two numbers
        #             using their product and their common factors. With that in mind,
        #             let's return to our formula!"
        self.wait(2)     # "This tells us that we can find common multiples..."
        self.clear_stage(keep)

        # [Show:] Dividing products by common factors / gives us common multiples!
        # (left-aligned lines; the block is centered under the title)
        div_1 = Tex("Dividing ", "products", " by ", "common factors")
        div_2 = Tex("gives us ", "common multiples", "!")
        div_1[1].set_color(TIMES_COLOR)          # products: blue-green
        div_1[3].set_color(F_COLOR)              # common factors: yellow
        div_2[1].set_color(M_COLOR)              # common multiples: pink
        div_text = VGroup(div_1, div_2).arrange(DOWN, buff=0.25, aligned_edge=LEFT).scale(1.3)
        if div_text.width > 12.8:
            div_text.scale(12.8 / div_text.width)
        div_text.move_to([0, DIV_TEXT_Y, 0])
        self.play(Write(div_text), run_time=2.2)
        self.wait(2.5)

        # [Show:] [box: M = (a x b)/f]  --?-->  [box: LCM(a,b) = (a x b)/GCF(a,b)]
        # The two boxes are the same size and sit the same distance from the
        # center arrow, so their outer edges are the same distance from the
        # sides of the screen; together they are about as wide as the text above.
        compare_w = div_text.width
        m_eq, m_box, q_arrow, q_mark, formula, parts, lcm_box, cmp_scale = self.build_compare(compare_w)
        # NARRATION: "We found that M = a times b over f is a common multiple..."
        self.play(Write(m_eq), Create(m_box), run_time=1.2)
        self.wait(1.5)
        # NARRATION: "...so how does that connect to our formula?"
        self.play(GrowArrow(q_arrow), FadeIn(q_mark), run_time=0.8)
        self.play(Write(formula), Create(lcm_box), run_time=1.5)
        self.wait(3)

        # The LCM formula moves to the center; everything else clears.
        # NARRATION: "With that in mind, let's return to our formula!"
        self.play(
            FadeOut(div_text), FadeOut(m_eq), FadeOut(m_box), FadeOut(q_arrow),
            FadeOut(q_mark), FadeOut(lcm_box),
            formula.animate.scale(1.5 / cmp_scale).move_to(ORIGIN),
            run_time=1.5,
        )
        self.wait(1)

        # "Remember... bigger denominators make smaller numbers"
        # NARRATION: "To make sense of this formula, all we need is to realize that
        #             bigger denominators make smaller numbers."
        remember_1 = Tex("To understand our formula, just remember:")
        remember_2 = Tex("bigger denominators", " make ", "smaller numbers", ".")
        remember_2[0].set_color(GCF_COLOR)       # "bigger denominators": reddish-orange
        remember_2[2].set_color(LCM_COLOR)       # "smaller numbers": purple
        remember_text = VGroup(remember_1, remember_2).arrange(DOWN, buff=0.3).scale(1.1)
        if remember_text.width > 12.8:           # safety: always fits on screen
            remember_text.scale(12.8 / remember_text.width)
        remember_text.move_to(UP * 1.9)
        self.play(Write(remember_text), run_time=1.5)
        self.wait(2)
        # The formula moves down, shrinks a little and fades partway, so the
        # fractions get the attention without the formula disappearing.
        self.play(
            FadeOut(remember_text),
            formula.animate.scale(DEMO_FORMULA_SHRINK).move_to(DOWN * DEMO_FORMULA_Y).set_opacity(0.3),
            run_time=1,
        )

        # ---- Example: 1/2 versus 1/100, drawn as squares (no color coding) ----
        # Left: a square with half shaded. Right: a 10 x 10 square with 1 cell shaded.
        sq = 1.8
        sq_y = 1.7
        shade = GREY_B                           # plain gray shading
        left_sq = Square(side_length=sq, stroke_color=WHITE, stroke_width=4).move_to([-3.2, sq_y, 0])
        half_fill = Rectangle(
            width=sq / 2, height=sq, fill_color=shade, fill_opacity=0.9, stroke_width=0
        ).move_to(left_sq.get_left() + RIGHT * sq / 4)
        half_line = Line(left_sq.get_top(), left_sq.get_bottom(), stroke_width=2, color=WHITE)
        half_square = VGroup(half_fill, left_sq, half_line)

        right_sq = Square(side_length=sq, stroke_color=WHITE, stroke_width=4).move_to([3.2, sq_y, 0])
        hundredth_fill = Square(
            side_length=sq / 10, fill_color=shade, fill_opacity=1, stroke_width=0
        ).move_to(right_sq.get_corner(UL) + RIGHT * sq / 20 + DOWN * sq / 20)
        cell_lines = VGroup()
        for k in range(1, 10):
            x = right_sq.get_left()[0] + k * sq / 10
            y = right_sq.get_bottom()[1] + k * sq / 10
            cell_lines.add(Line([x, right_sq.get_bottom()[1], 0], [x, right_sq.get_top()[1], 0]))
            cell_lines.add(Line([right_sq.get_left()[0], y, 0], [right_sq.get_right()[0], y, 0]))
        cell_lines.set_stroke(WHITE, width=1, opacity=0.5)
        hundredth_square = VGroup(hundredth_fill, right_sq, cell_lines)

        # The fractions sit a bit farther below their squares, in plain white.
        frac_y = -0.1
        frac_half = MathTex(dfrac("1", "2")).scale(1.1).move_to([-3.2, frac_y, 0])
        frac_hundredth = MathTex(dfrac("1", "100")).scale(1.1).move_to([3.2, frac_y, 0])

        self.play(Write(frac_half), Write(frac_hundredth), run_time=1.2)
        self.wait(1.5)
        self.play(FadeIn(half_square), FadeIn(hundredth_square), run_time=1.2)
        self.wait(1.5)

        # 1/2 > 1/100: the two fractions slide toward the center and ">" appears.
        greater = MathTex(">").scale(1.4).move_to([0, frac_y, 0])
        gap = greater.width / 2 + 0.3            # the same space on both sides of ">"
        self.play(
            frac_half.animate.shift(RIGHT * (-gap - frac_half.get_right()[0])),
            frac_hundredth.animate.shift(RIGHT * (gap - frac_hundredth.get_left()[0])),
            FadeIn(greater),
            run_time=1.5,
        )
        self.wait(2.5)

        # The example is removed; the formula comes back to full size and strength.
        self.play(
            FadeOut(half_square), FadeOut(hundredth_square),
            FadeOut(frac_half), FadeOut(frac_hundredth), FadeOut(greater),
            formula.animate.scale(1 / DEMO_FORMULA_SHRINK).move_to(UP * 0.3).set_opacity(1),
            run_time=1.2,
        )
        self.wait(1)

        # NARRATION: "So it should make sense that the biggest, or GREATEST common
        #             factor in this denominator would give us the smallest or LEAST
        #             common multiple on the Left-Hand-Side..."
        self.wait(3)
        # "GREATEST" -> enlarge the GCF
        self.play(parts["den"].animate.scale(1.3), run_time=1)
        self.wait(3.5)
        # "LEAST" -> shrink the LCM
        self.play(parts["lcm"].animate.scale(0.75), run_time=1)
        self.wait(3)

        # =============================================================
        # SECTION 8: From any common factor f to the GREATEST one
        # =============================================================
        # The formula goes back into its box (GCF and LCM back to normal size) and
        # the [M box] --?--> [LCM box] layout returns.
        m_eq, m_box, q_arrow, q_mark, formula_box_t, _, lcm_box, cmp_scale = self.build_compare(compare_w)
        self.play(
            Transform(formula, formula_box_t),
            FadeIn(m_eq), Create(m_box), GrowArrow(q_arrow), FadeIn(q_mark), Create(lcm_box),
            run_time=1.5,
        )
        self.wait(1.5)

        # [Show:] the "?" lifts up and becomes a boxed  f --> GCF(a,b)
        # (the arrow fades from yellow to reddish-orange); bigger than the "?".
        # NARRATION: "What happens when our common factor f is the GREATEST common factor?"
        self.play(q_mark.animate.move_to([0, FG_Y, 0]), run_time=0.8)
        fg, fg_box = self.fg_label("f", F_COLOR, self.fn_tex("GCF", "a", "b"), GCF_COLOR)
        self.play(ReplacementTransform(q_mark, fg), Create(fg_box), run_time=1.5)
        self.wait(2.5)

        # [Show:] the boxed LCM equation goes away; the M equation leaves its box and
        # moves to the center.
        self.play(FadeOut(formula), FadeOut(lcm_box), run_time=0.8)
        self.play(FadeOut(m_box), FadeOut(q_arrow), m_eq.animate.move_to([0, M_CENTER_Y, 0]), run_time=1.2)
        self.wait(0.5)

        # [Show:] the 8x12 a/b/f box (f = 2) on the right, as M = (a x b)/f becomes
        # 48 = (8 x 12)/2
        set_sides(8, 12)
        abf = VGroup(
            Rectangle(width=GEOM_BOX_W, height=2.6, stroke_color=WHITE, stroke_width=4).move_to(GEOM_BOX_CENTER),
            self.box_val("a", 8, A_COLOR, 0), self.box_val("b", 12, B_COLOR, 1),
            self.box_f(2, TILE_COLORS[2]),
        )
        self.place_abf(abf)
        top_eq = MathTex(tc(M_COLOR, "48"), "=", frac_expr(8, 12, 2, F_COLOR)).move_to([0, M_CENTER_Y, 0])
        self.play(FadeIn(abf), ReplacementTransform(m_eq, top_eq), run_time=1.5)
        self.wait(2)

        # [Show:] (below + left) 48 = 8 x (12/2), then 48 = 8 x 6, then the 8 x 12
        # rectangle with its left half smushed into a purple 8 x 6 (8 on the left,
        # W = 6 under the purple part; the right half stays empty).
        # In each column the two "=" signs line up.
        def col_line(product, first, second, d=None, dcolor=F_COLOR, x=0.0, y=0.0, eq_x=None, pcolor=None):
            """'product = first x (second / d)' or, without d, 'product = first x second'
            (second is then a purple quotient). With eq_x, the "=" sits at that x."""
            right = (rf"{side_num(first)} {TIMES} {dfrac(side_num(second), den_num(d, dcolor))}"
                     if d else result_expr(first, second, pcolor))
            line = MathTex(tc(pcolor or M_COLOR, str(product)), "=", right).move_to([x, y, 0])
            if eq_x is not None:
                line.shift(RIGHT * (eq_x - line[1].get_center()[0]))
            return line

        left_1 = col_line(48, 8, 12, 2, x=-COL_X, y=COL_LINE_YS[0])
        right_1 = col_line(48, 12, 8, 2, x=COL_X, y=COL_LINE_YS[0])
        left_eq_x, right_eq_x = left_1[1].get_center()[0], right_1[1].get_center()[0]
        left_2 = col_line(48, 8, 6, y=COL_LINE_YS[1], eq_x=left_eq_x)
        right_2 = col_line(48, 12, 4, y=COL_LINE_YS[1], eq_x=right_eq_x)

        def empty_8x12(x):
            """The full 8 x 12 outline with faint gridlines (the part that isn't purple
            shows as empty)."""
            rect = Rectangle(width=12 * COL_UNIT, height=8 * COL_UNIT, stroke_color=WHITE,
                             stroke_width=3).move_to([x, COL_RECT_Y, 0])
            return VGroup(self.unit_grid(rect, 8, 12, COL_UNIT, WHITE, 0.3), rect)

        left_box = empty_8x12(-COL_X)
        right_box = empty_8x12(COL_X)
        left_rect = self.purple_rect(8, 6, COL_UNIT, anchor=left_box[1].get_corner(DL))
        left_side = MathTex("8", color=A_COLOR).scale(0.9).next_to(left_box, LEFT, buff=0.15)
        left_bottom = MathTex("W", "=", "6", color=M_COLOR).scale(0.9).next_to(left_box, DOWN, buff=0.15)
        left_bottom.set_x(left_rect.get_center()[0])
        right_rect = self.purple_rect(4, 12, COL_UNIT, anchor=right_box[1].get_corner(DL))
        right_bottom = MathTex("12", color=B_COLOR).scale(0.9).next_to(right_box, DOWN, buff=0.15)
        right_side = MathTex("L", "=", "4", color=M_COLOR).scale(0.9).next_to(right_box, RIGHT, buff=0.15)
        right_side.set_y(right_rect.get_center()[1])

        self.play(Write(left_1), run_time=1.2)
        self.wait(1.5)
        self.play(Write(left_2), run_time=1)
        self.wait(1)
        self.play(FadeIn(left_box), FadeIn(left_rect), Write(left_side), Write(left_bottom), run_time=1.2)
        self.wait(2)

        # [Show:] (below + right) 48 = 12 x (8/2), then 48 = 12 x 4, then the 8 x 12
        # rectangle with its bottom half smushed into a purple 4 x 12 (12 on the bottom,
        # L = 4 beside the purple part; the top half stays empty).
        self.play(Write(right_1), run_time=1.2)
        self.wait(1.5)
        self.play(Write(right_2), run_time=1)
        self.wait(1)
        self.play(FadeIn(right_box), FadeIn(right_rect), Write(right_bottom), Write(right_side), run_time=1.2)
        self.wait(2.5)

        # [Show:] f --> GCF(a,b)  becomes  2 --> GCF(8,12)
        fg2, fg_box2 = self.fg_label("2", F_COLOR, self.fn_tex("GCF", 8, 12), GCF_COLOR)
        self.play(ReplacementTransform(fg, fg2), Transform(fg_box, fg_box2), run_time=1.2)
        self.wait(2)

        # [Show:] 2 --> GCF(8,12)  becomes  2 --> 4. At the same time every 2 in a
        # denominator becomes a 4, the 48s become 24s, the left purple part shrinks
        # horizontally (W = 6 -> w = 3; three quarters now empty), the right one shrinks
        # vertically (L = 4 -> l = 2), and the box's f becomes 4.
        fg3, fg_box3 = self.fg_label("2", F_COLOR, "4", GCF_COLOR)
        # (now divided by the GCF: the 24s, the smushed areas, w and l are violet)
        top_eq24 = MathTex(tc(LCM_COLOR, "24"), "=", frac_expr(8, 12, 4, GCF_COLOR)).move_to([0, M_CENTER_Y, 0])
        left_1b = col_line(24, 8, 12, 4, GCF_COLOR, y=COL_LINE_YS[0], eq_x=left_eq_x, pcolor=LCM_COLOR)
        left_2b = col_line(24, 8, 3, y=COL_LINE_YS[1], eq_x=left_eq_x, pcolor=LCM_COLOR)
        right_1b = col_line(24, 12, 8, 4, GCF_COLOR, y=COL_LINE_YS[0], eq_x=right_eq_x, pcolor=LCM_COLOR)
        right_2b = col_line(24, 12, 2, y=COL_LINE_YS[1], eq_x=right_eq_x, pcolor=LCM_COLOR)
        left_rect_b = self.purple_rect(8, 3, COL_UNIT, anchor=left_box[1].get_corner(DL), fill=LCM_COLOR)
        left_bottom_b = MathTex("w", "=", "3", color=LCM_COLOR).scale(0.9).move_to(left_bottom)
        left_bottom_b.set_x(left_rect_b.get_center()[0])
        right_rect_b = self.purple_rect(2, 12, COL_UNIT, anchor=right_box[1].get_corner(DL), fill=LCM_COLOR)
        right_side_b = MathTex("l", "=", "2", color=LCM_COLOR).scale(0.9).move_to(right_side)
        right_side_b.align_to(right_side, LEFT).set_y(right_rect_b.get_center()[1])
        f_four = self.box_f(4, GCF_COLOR)
        self.place_abf(f_four)
        self.play(
            ReplacementTransform(fg2, fg3), Transform(fg_box, fg_box3),
            ReplacementTransform(top_eq, top_eq24),
            ReplacementTransform(left_1, left_1b), ReplacementTransform(left_2, left_2b),
            ReplacementTransform(right_1, right_1b), ReplacementTransform(right_2, right_2b),
            ReplacementTransform(left_rect, left_rect_b), ReplacementTransform(left_bottom, left_bottom_b),
            ReplacementTransform(right_rect, right_rect_b), ReplacementTransform(right_side, right_side_b),
            ReplacementTransform(abf[3], f_four),
            run_time=2,
        )
        self.wait(3)

        # [Show:] everything fades except the top 24, the 8 x 3 and the 12 x 2, which
        # come together as  8 x 3 = 24 = 12 x 2  (centered)
        keep_24, keep_83, keep_122 = top_eq24[0], left_2b[2], right_2b[2]
        fade = [fg3, fg_box, top_eq24[1], top_eq24[2], left_1b, left_2b[0], left_2b[1],
                right_1b, right_2b[0], right_2b[1], left_box, left_rect_b, left_side, left_bottom_b,
                right_box, right_rect_b, right_bottom, right_side_b, abf[0], abf[1], abf[2], f_four]
        self.play(*[FadeOut(m) for m in fade], run_time=1)
        tri_24 = MathTex(result_expr(8, 3, LCM_COLOR), "=", tc(LCM_COLOR, "24"), "=", result_expr(12, 2, LCM_COLOR)
                         ).scale(1.2).move_to([0, 0.2, 0])
        self.play(
            keep_83.animate.scale(1.2).move_to(tri_24[0]),
            keep_24.animate.scale(1.2).move_to(tri_24[2]),
            keep_122.animate.scale(1.2).move_to(tri_24[4]),
            FadeIn(tri_24[1]), FadeIn(tri_24[3]),
            run_time=1.5,
        )
        self.wait(1.5)

        # [Show:] it moves down to make room for  8 x 6 = 48 = 12 x 4  above it
        # (the "=" signs of the two rows line up)
        row_48 = MathTex(result_expr(8, 6), "=", tc(M_COLOR, "48"), "=", result_expr(12, 4)
                         ).scale(1.2).move_to([0, PAIR_ROW_YS[0], 0])
        row_24 = VGroup(keep_83, tri_24[1], keep_24, tri_24[3], keep_122)
        self.play(row_24.animate.move_to([0, PAIR_ROW_YS[1], 0]), run_time=1)
        row_48.shift(RIGHT * (row_24[1].get_center()[0] - row_48[1].get_center()[0]))
        self.play(Write(row_48), run_time=1.2)
        self.wait(2.5)

        # ---- The inequalities. Every line has its relation sign at x = 0, so the
        # signs line up and both sides sit the same distance from them.
        def rel_line(parts, rel_i, y, scale=INEQ_SCALE):
            line = MathTex(*parts).scale(scale)
            rel = line[rel_i]
            line.shift([-rel.get_center()[0], y - rel.get_center()[1], 0])
            return line

        a_t, b_t = tc(A_COLOR, "a"), tc(B_COLOR, "b")
        f_t = tc(F_COLOR, "f")
        gcf_t = tc(GCF_COLOR, self.fn_tex("GCF", "a", "b"))
        lcm_t = tc(LCM_COLOR, self.fn_tex("LCM", "a", "b"))
        ab_t = rf"{a_t} {TIMES} {b_t}"
        pm = lambda letter: tc(M_COLOR, letter)          # pink letter (W, L, M)
        lm = lambda letter: tc(LCM_COLOR, letter)        # violet letter (w, l)

        # [Show:] the pieces move into three inequalities:
        #   12 x 2 < 12 x 4  (top),   8 x 3 < 8 x 6,   24 < 48
        n1 = rel_line([result_expr(8, 3, LCM_COLOR), "<", result_expr(8, 6)], 1, INEQ_YS[1])
        n2 = rel_line([result_expr(12, 2, LCM_COLOR), "<", result_expr(12, 4)], 1, INEQ_YS[0])
        n3 = rel_line([tc(LCM_COLOR, "24"), "<", tc(M_COLOR, "48")], 1, INEQ_YS[2])
        s = INEQ_SCALE / 1.2
        self.play(
            row_24[0].animate.scale(s).move_to(n1[0]), row_48[0].animate.scale(s).move_to(n1[2]),
            row_24[4].animate.scale(s).move_to(n2[0]), row_48[4].animate.scale(s).move_to(n2[2]),
            row_24[2].animate.scale(s).move_to(n3[0]), row_48[2].animate.scale(s).move_to(n3[2]),
            FadeOut(row_24[1]), FadeOut(row_24[3]), FadeOut(row_48[1]), FadeOut(row_48[3]),
            run_time=1.8,
        )
        self.play(FadeIn(n1[1]), FadeIn(n2[1]), FadeIn(n3[1]), run_time=0.8)
        self.wait(2.5)

        # [Show:] they become  a x w <= a x W,  b x l <= b x L,  LCM(a,b) <= M
        L1 = rel_line([a_t, TIMES, lm("w"), r"\le", a_t, TIMES, pm("W")], 3, INEQ_YS[1])
        L2 = rel_line([b_t, TIMES, lm("l"), r"\le", b_t, TIMES, pm("L")], 3, INEQ_YS[0])
        L3 = rel_line([lcm_t, r"\le", pm("M")], 1, INEQ_YS[2])
        self.play(
            ReplacementTransform(row_24[0], VGroup(*L1[0:3])), ReplacementTransform(n1[1], L1[3]),
            ReplacementTransform(row_48[0], VGroup(*L1[4:7])),
            ReplacementTransform(row_24[4], VGroup(*L2[0:3])), ReplacementTransform(n2[1], L2[3]),
            ReplacementTransform(row_48[4], VGroup(*L2[4:7])),
            ReplacementTransform(row_24[2], L3[0]), ReplacementTransform(n3[1], L3[1]),
            ReplacementTransform(row_48[2], L3[2]),
            run_time=1.8,
        )
        self.wait(3)

        # [Show:] the a's and b's in the top two lines get bigger, then go away
        # (with their times signs), leaving  w <= W  and  l <= L.
        self.play(*[m.animate.scale(1.5) for m in (L1[0], L1[4], L2[0], L2[4])], run_time=0.8)
        self.wait(1.5)
        W1 = rel_line([lm("w"), r"\le", pm("W")], 1, INEQ_YS[1])
        W2 = rel_line([lm("l"), r"\le", pm("L")], 1, INEQ_YS[0])
        self.play(
            *[FadeOut(L[i]) for L in (L1, L2) for i in (0, 1, 4, 5)],
            ReplacementTransform(L1[2], W1[0]), ReplacementTransform(L1[3], W1[1]),
            ReplacementTransform(L1[6], W1[2]),
            ReplacementTransform(L2[2], W2[0]), ReplacementTransform(L2[3], W2[1]),
            ReplacementTransform(L2[6], W2[2]),
            run_time=1.5,
        )
        self.wait(2.5)

        # [Show:] substitute:  w <= W  ->  b/GCF(a,b) <= b/f,
        #                      l <= L  ->  a/GCF(a,b) <= a/f,
        #                      LCM(a,b) <= M  ->  (a x b)/GCF(a,b) <= (a x b)/f
        S1 = rel_line([dfrac(b_t, gcf_t), r"\le", dfrac(b_t, f_t)], 1, INEQ_YS[1])
        S2 = rel_line([dfrac(a_t, gcf_t), r"\le", dfrac(a_t, f_t)], 1, INEQ_YS[0])
        S3 = rel_line([dfrac(ab_t, gcf_t), r"\le", dfrac(ab_t, f_t)], 1, INEQ_YS[2])
        for old, new in ((W2, S2), (W1, S1), (L3, S3)):         # top to bottom
            self.play(*[ReplacementTransform(old[i], new[i]) for i in range(3)], run_time=1.5)
            self.wait(2)
        self.wait(1)

        # [Show:] the inequalities become equations:
        #   b/GCF(a,b) = w,   a/GCF(a,b) = l,   (a x b)/GCF(a,b) = LCM(a,b)
        E1 = rel_line([dfrac(b_t, gcf_t), "=", lm("w")], 1, INEQ_YS[1])
        E2 = rel_line([dfrac(a_t, gcf_t), "=", lm("l")], 1, INEQ_YS[0])
        E3 = rel_line([dfrac(ab_t, gcf_t), "=", lcm_t], 1, INEQ_YS[2])
        anims = []
        for old, new in ((S1, E1), (S2, E2), (S3, E3)):
            anims += [old[0].animate.move_to(new[0]), ReplacementTransform(old[1], new[1]),
                      ReplacementTransform(old[2], new[2])]
        self.play(*anims, run_time=1.8)
        eqs = [VGroup(S1[0], E1[1], E1[2]), VGroup(S2[0], E2[1], E2[2]), VGroup(S3[0], E3[1], E3[2])]
        self.wait(4)

        def den_of(frac_mob):
            """The glyphs below the fraction bar of a one-fraction MathTex piece."""
            bar = max(frac_mob, key=lambda g: g.width / (g.height + 1e-3))
            return VGroup(*[g for g in frac_mob if g.get_center()[1] < bar.get_center()[1] - 0.02])

        # [Show:] the GCFs (bottom of the left sides) get bigger, then the right sides
        # get smaller -- bigger denominators make smaller numbers; then back to normal.
        dens = [den_of(e[0]) for e in eqs]
        self.play(*[d.animate.scale(1.4, about_edge=UP) for d in dens], run_time=1)
        self.wait(1.5)
        self.play(*[e[2].animate.scale(0.65, about_edge=LEFT) for e in eqs], run_time=1)
        self.wait(2.5)
        self.play(*[d.animate.scale(1 / 1.4, about_edge=UP) for d in dens],
                  *[e[2].animate.scale(1 / 0.65, about_edge=LEFT) for e in eqs], run_time=1)
        self.wait(1)

        # ---- One equation at a time, with the examples smushing below it.
        def example_rects(unit, center_y, labels=True):
            """Unsmushed 6x8, 6x9 and 8x12 rectangles (bottom edges lined up) with an
            outline and faint grid that stay put while their fill smushes."""
            tallest = max(a for a, _, _ in EXAMPLES) * unit
            base_y = center_y - tallest / 2
            items = []
            for (a, b, g), x in zip(EXAMPLES, EX_XS):
                outline = Rectangle(width=b * unit, height=a * unit, stroke_color=WHITE, stroke_width=3)
                outline.move_to([x, base_y + a * unit / 2, 0])
                grid = self.unit_grid(outline, a, b, unit, WHITE, 0.3)
                fill = Rectangle(width=b * unit, height=a * unit, stroke_width=0,
                                 fill_color=RECT_FILL, fill_opacity=0.35).move_to(outline)
                item = dict(a=a, b=b, g=g, unit=unit, outline=outline, grid=grid, fill=fill)
                if labels:
                    item["side"] = MathTex(str(a), color=A_COLOR).scale(0.8).next_to(outline, LEFT, buff=0.15)
                    item["bottom"] = MathTex(str(b), color=B_COLOR).scale(0.8).next_to(outline, DOWN, buff=0.12)
                items.append(item)
            return items

        def ex_group(item):
            return VGroup(*[item[k] for k in ("fill", "grid", "outline", "side", "bottom") if k in item])

        def smush(item, vertical):
            """The fill shrinks by the GCF (packed down, or packed left) and turns violet."""
            u, fill, outline = item["unit"], item["fill"], item["outline"]
            if vertical:
                return fill.animate.stretch_to_fit_height(item["a"] // item["g"] * u).align_to(
                    outline, DOWN).set_fill(LCM_COLOR, opacity=LCM_FILL_OPACITY)
            return fill.animate.stretch_to_fit_width(item["b"] // item["g"] * u).align_to(
                outline, LEFT).set_fill(LCM_COLOR, opacity=LCM_FILL_OPACITY)

        def unsmush(item):
            return item["fill"].animate.stretch_to_fit_height(item["outline"].height).stretch_to_fit_width(
                item["outline"].width).move_to(item["outline"]).set_fill(RECT_FILL, opacity=0.35)

        # [Show:] everything but  a/GCF(a,b) = l  goes; it gets bigger and moves up
        # (its "=" stays at x = 0).
        focus = eqs[1]
        self.play(*[FadeOut(m) for m in (eqs[0], eqs[2])], run_time=0.8)
        focus.generate_target()
        focus.target.scale(FOCUS_SCALE / INEQ_SCALE)
        focus.target.shift([-focus.target[1].get_center()[0], FOCUS_Y - focus.target[1].get_center()[1], 0])
        self.play(MoveToTarget(focus), run_time=1.2)
        self.wait(1)

        # [Show:] the 6x8, 6x9 and 8x12 rectangles; the GCF on the bottom grows as the
        # rectangles smush vertically (the empty part stays outlined); a -> l = a/GCF.
        items = example_rects(EX_UNIT, EX_ROW_Y)
        self.play(LaggedStart(*[FadeIn(ex_group(it)) for it in items], lag_ratio=0.25), run_time=1.5)
        self.wait(1)
        focus_den = den_of(focus[0])
        anims = [focus_den.animate.scale(FOCUS_GCF_GROW, about_edge=UP)]
        for it in items:
            anims.append(smush(it, vertical=True))
            new_side = MathTex("l", "=", str(it["a"] // it["g"]), color=LCM_COLOR).scale(0.8)
            new_side.next_to(it["outline"], LEFT, buff=0.15)
            new_side.set_y(it["outline"].get_bottom()[1] + it["a"] // it["g"] * EX_UNIT / 2)
            anims.append(ReplacementTransform(it["side"], new_side))
            it["side"] = new_side
        self.play(*anims, run_time=2.5)
        self.wait(1)

        # [Show:] (bottom) Our BIGGEST factor tiles gave our rectangles the GREATEST
        #                  vertical smush to give us l: the smallest length...
        text_l = self.left_block([
            [("Our ", None), ("BIGGEST factor tiles", GCF_COLOR), (" gave our rectangles the ", None),
             ("GREATEST", GCF_COLOR)],
            [("vertical", A_COLOR), (" smush", F_COLOR), (" to give us ", None), ("$l$", LCM_COLOR),
             (": ", None), ("the smallest length", LCM_COLOR), (r"\dots", None)],
        ], TEXT_BIG_Y)
        self.play(Write(text_l), run_time=2.5)
        self.wait(8)          # time to read / narrate the text under the rectangles

        # [Show:] the rectangles un-smush, the text goes, and the GCF shrinks back;
        # then  a/GCF(a,b) = l  becomes  b/GCF(a,b) = w
        anims = [FadeOut(text_l), focus_den.animate.scale(1 / FOCUS_GCF_GROW, about_edge=UP)]
        for it in items:
            anims.append(unsmush(it))
            new_side = MathTex(str(it["a"]), color=A_COLOR).scale(0.8).next_to(it["outline"], LEFT, buff=0.15)
            anims.append(ReplacementTransform(it["side"], new_side))
            it["side"] = new_side
        self.play(*anims, run_time=1.5)
        focus_w = rel_line([dfrac(b_t, gcf_t), "=", lm("w")], 1, FOCUS_Y, scale=FOCUS_SCALE)
        self.play(*[ReplacementTransform(focus[i], focus_w[i]) for i in range(3)], run_time=1.2)
        self.wait(1)

        # [Show:] the GCF grows as the rectangles smush horizontally; b -> w = b/GCF
        focus_den = den_of(focus_w[0])
        anims = [focus_den.animate.scale(FOCUS_GCF_GROW, about_edge=UP)]
        for it in items:
            anims.append(smush(it, vertical=False))
            new_bottom = MathTex("w", "=", str(it["b"] // it["g"]), color=LCM_COLOR).scale(0.8)
            new_bottom.next_to(it["outline"], DOWN, buff=0.12)
            new_bottom.set_x(it["outline"].get_left()[0] + it["b"] // it["g"] * EX_UNIT / 2)
            anims.append(ReplacementTransform(it["bottom"], new_bottom))
            it["bottom"] = new_bottom
        self.play(*anims, run_time=2.5)
        self.wait(1)

        # [Show:] (bottom) Our BIGGEST factor tiles gave our rectangles the GREATEST
        #                  horizontal smush to give us w: the smallest width...
        text_w = self.left_block([
            [("Our ", None), ("BIGGEST factor tiles", GCF_COLOR), (" gave our rectangles the ", None),
             ("GREATEST", GCF_COLOR)],
            [("horizontal", B_COLOR), (" smush", F_COLOR), (" to give us ", None), ("$w$", LCM_COLOR),
             (": ", None), ("the smallest width", LCM_COLOR), (r"\dots", None)],
        ], TEXT_BIG_Y)
        self.play(Write(text_w), run_time=2.5)
        self.wait(8)          # time to read / narrate the text under the rectangles

        # ---- Horizontal smush --> a x w  /  Vertical smush --> b x l
        self.clear_stage(keep)
        a_x_w = rf"{a_t} {TIMES} {lm('w')}"
        b_x_l = rf"{b_t} {TIMES} {lm('l')}"

        def smush_heading(way, way_color, product, y):
            words = Tex(way, " smush")
            words[0].set_color(way_color)
            words[1].set_color(F_COLOR)
            arrow = Arrow(LEFT * 0.6, RIGHT * 0.6, buff=0, stroke_width=5, color=WHITE,
                          max_tip_length_to_length_ratio=0.25)
            prod = MathTex(product).scale(1.2)
            heading = VGroup(words, arrow, prod).arrange(RIGHT, buff=0.3)
            words.match_y(arrow)
            prod.match_y(arrow)
            return heading.move_to([0, y, 0])

        h_head = smush_heading("Horizontal", B_COLOR, a_x_w, SMUSH_H_Y)
        h_items = example_rects(SMUSH_UNIT, SMUSH_H_ROW_Y, labels=False)
        self.play(Write(h_head), run_time=1.2)
        self.play(*[FadeIn(ex_group(it)) for it in h_items], run_time=0.8)
        self.play(*[smush(it, vertical=False) for it in h_items], run_time=1.5)
        self.wait(1)

        v_head = smush_heading("Vertical", A_COLOR, b_x_l, SMUSH_V_Y)
        v_items = example_rects(SMUSH_UNIT, SMUSH_V_ROW_Y, labels=False)
        self.play(Write(v_head), run_time=1.2)
        self.play(*[FadeIn(ex_group(it)) for it in v_items], run_time=0.8)
        self.play(*[smush(it, vertical=True) for it in v_items], run_time=1.5)
        self.wait(2)

        # [Show:] everything else goes; a x w and b x l come together as
        #         a x w = LCM(a,b) = b x l
        tri_lcm = MathTex(a_x_w, "=", lcm_t, "=", b_x_l).scale(1.3).move_to(ORIGIN)
        self.play(
            *[FadeOut(m) for m in (h_head[0], h_head[1], v_head[0], v_head[1])],
            *[FadeOut(ex_group(it)) for it in h_items + v_items],
            h_head[2].animate.scale(1.3 / 1.2).move_to(tri_lcm[0]),
            v_head[2].animate.scale(1.3 / 1.2).move_to(tri_lcm[4]),
            run_time=1.5,
        )
        self.play(FadeIn(tri_lcm[1]), FadeIn(tri_lcm[2]), FadeIn(tri_lcm[3]), run_time=1)
        self.wait(3.5)

        # =============================================================
        # SECTION 9: Back to the 5 x 7 rectangle
        # =============================================================
        self.clear_stage(keep)
        back = Tex(r"Let's go back to the $5 \times 7$ rectangle\dots").scale(1.2)
        self.play(Write(back), run_time=1.5)
        self.wait(2)
        self.play(FadeOut(back), run_time=0.8)

        set_sides(5, 7)
        top57 = self.grid_rect(5, 7, BACK_UNIT, fill=RECT_FILL, fill_opacity=0.35,
                               grid_color=WHITE, grid_opacity=0.45).move_to([0, BACK_TOP_Y, 0])
        top_left = MathTex("5", color=A_COLOR).next_to(top57, LEFT, buff=0.2)
        top_bottom = MathTex("7", color=B_COLOR).next_to(top57, DOWN, buff=0.2)
        self.play(Create(top57[0]), FadeIn(top57[1]), Write(top_left), Write(top_bottom), run_time=1.5)
        self.wait(1)

        # [Show:] (below the rectangle, left-aligned)
        #   When the biggest tile available is 1, we can't smush our area to a
        #   smaller common multiple, because (division sign) 1 gives us the same
        #   lengths and widths.
        div_one = rf"$\div\,{tc(GCF_COLOR, '1')}$"
        when = self.left_block([
            [("When the ", None), ("biggest tile", GCF_COLOR), (" available is ", None), (r"$1 \times 1$", GCF_COLOR),
             (", we can't ", None), ("smush", F_COLOR), (" our area", None)],
            [("to a ", None), ("smaller common multiple", LCM_COLOR), (", because ", None), (div_one, None),
             (" gives us", None)],
            [("the same ", None), ("lengths", LCM_COLOR), (" and ", None), ("widths", LCM_COLOR), (".", None)],
        ], BACK_TEXT_Y)
        self.play(Write(when), run_time=3.5)
        self.wait(4)
        self.play(FadeOut(when), run_time=0.8)

        # [Show:] (below + left) 5 x 7/1: the 7/1 becomes a purple 7 and the rectangle
        # turns purple -- the same size as before.
        low_left = self.grid_rect(5, 7, BACK_UNIT, fill=RECT_FILL, fill_opacity=0.35,
                                  grid_color=WHITE, grid_opacity=0.45).move_to([-BACK_LOW_X, BACK_LOW_Y, 0])
        ll_side = MathTex("5", color=A_COLOR).next_to(low_left, LEFT, buff=0.2)
        ll_bottom = MathTex(dfrac(tc(B_COLOR, "7"), tc(GCF_COLOR, "1"))).next_to(low_left, DOWN, buff=0.2)
        self.play(FadeIn(low_left), Write(ll_side), Write(ll_bottom), run_time=1.2)
        self.wait(1.5)
        ll_bottom_b = MathTex("7", color=LCM_COLOR).next_to(low_left, DOWN, buff=0.2)
        low_left_p = self.grid_rect(5, 7, BACK_UNIT, fill=LCM_COLOR).move_to(low_left)
        self.play(ReplacementTransform(ll_bottom, ll_bottom_b), run_time=1)
        self.play(ReplacementTransform(low_left, low_left_p), run_time=1)
        self.wait(1.5)

        # [Show:] (below + right) 5/1 x 7: the 5/1 becomes a purple 5 and the rectangle
        # turns purple.
        low_right = self.grid_rect(5, 7, BACK_UNIT, fill=RECT_FILL, fill_opacity=0.35,
                                   grid_color=WHITE, grid_opacity=0.45).move_to([BACK_LOW_X, BACK_LOW_Y, 0])
        lr_side = MathTex(dfrac(tc(A_COLOR, "5"), tc(GCF_COLOR, "1"))).next_to(low_right, LEFT, buff=0.2)
        lr_bottom = MathTex("7", color=B_COLOR).next_to(low_right, DOWN, buff=0.2)
        self.play(FadeIn(low_right), Write(lr_side), Write(lr_bottom), run_time=1.2)
        self.wait(1.5)
        lr_side_b = MathTex("5", color=LCM_COLOR).next_to(low_right, LEFT, buff=0.2)
        low_right_p = self.grid_rect(5, 7, BACK_UNIT, fill=LCM_COLOR).move_to(low_right)
        self.play(ReplacementTransform(lr_side, lr_side_b), run_time=1)
        self.play(ReplacementTransform(low_right, low_right_p), run_time=1)
        self.wait(3)

        # [Show:] the rectangles become  a x b  (top),  a x w  (bottom left) and
        # b x l  (bottom right), which meet in the middle as  a x w = a x b = b x l
        a_t, b_t = tc(A_COLOR, "a"), tc(B_COLOR, "b")
        ab_s = rf"{a_t} {TIMES} {b_t}"
        aw_s = rf"{a_t} {TIMES} {tc(LCM_COLOR, 'w')}"
        bl_s = rf"{b_t} {TIMES} {tc(LCM_COLOR, 'l')}"
        lcm_s = tc(LCM_COLOR, self.fn_tex("LCM", "a", "b"))
        gcf_s = tc(GCF_COLOR, self.fn_tex("GCF", "a", "b"))
        ab_m = MathTex(ab_s).scale(1.3).move_to(top57)
        aw_m = MathTex(aw_s).scale(1.3).move_to(low_left_p)
        bl_m = MathTex(bl_s).scale(1.3).move_to(low_right_p)
        self.play(
            ReplacementTransform(VGroup(top57, top_left, top_bottom), ab_m),
            ReplacementTransform(VGroup(low_left_p, ll_side, ll_bottom_b), aw_m),
            ReplacementTransform(VGroup(low_right_p, lr_side_b, lr_bottom), bl_m),
            run_time=1.5,
        )
        self.wait(1.5)
        meet = MathTex(aw_s, "=", ab_s, "=", bl_s).scale(1.3).move_to([0, BACK_EQ_Y, 0])
        self.play(
            aw_m.animate.move_to(meet[0]), ab_m.animate.move_to(meet[2]), bl_m.animate.move_to(meet[4]),
            FadeIn(meet[1]), FadeIn(meet[3]),
            run_time=1.5,
        )
        self.wait(2.5)

        # [Show:] -> a x b = LCM(a,b)  ("=" at x = 0), with
        #         "Always true IF GCF(a,b) = 1..." above it
        def eq_line(lhs, rhs):
            line = MathTex(lhs, "=", rhs).scale(1.3)
            return line.shift([-line[1].get_center()[0], BACK_EQ_Y - line[1].get_center()[1], 0])

        ab_lcm = eq_line(ab_s, lcm_s)
        self.play(
            FadeOut(aw_m), FadeOut(meet[1]),
            ab_m.animate.move_to(ab_lcm[0]),
            ReplacementTransform(meet[3], ab_lcm[1]),
            ReplacementTransform(bl_m, ab_lcm[2]),
            run_time=1.5,
        )
        always = Tex("Always true ", "IF ", r"$\text{GCF}(a,b)$", " $=$ ", "$1$", r"\dots").scale(1.1)
        always[2].set_color(GCF_COLOR)
        always[4].set_color(GCF_COLOR)
        always.move_to([0, BACK_IF_Y, 0])
        self.play(Write(always), run_time=1.8)
        self.wait(2.5)

        # [Show:] LCM(a,b) -> (a x b)/GCF(a,b) -> (a x b)/1
        ab_frac = eq_line(ab_s, dfrac(ab_s, gcf_s))
        self.play(ab_m.animate.move_to(ab_frac[0]), ReplacementTransform(ab_lcm[1], ab_frac[1]),
                  ReplacementTransform(ab_lcm[2], ab_frac[2]), run_time=1.5)
        self.wait(2)
        ab_one = eq_line(ab_s, dfrac(ab_s, tc(GCF_COLOR, "1")))
        self.play(ab_m.animate.move_to(ab_one[0]), ReplacementTransform(ab_frac[1], ab_one[1]),
                  ReplacementTransform(ab_frac[2], ab_one[2]), run_time=1.5)
        self.wait(3)

        # =============================================================
        # SECTION 10: Wrap-up -- three formulas in one
        # =============================================================
        # [Show:] LCM(a,b) = a x b / GCF(a,b)
        # NARRATION: "So there you have it! Our formula works!"
        self.clear_stage(keep)
        formula, parts = self.build_formula(scale=1.5)
        formula.move_to(UP * 0.5)
        self.play(Write(formula), run_time=1.5)
        self.wait(1)

        # [Show:] It works!  ->  Better yet...  ->  It's basically three formulas in one!
        works = Tex("It works!").scale(1.8).move_to(DOWN * 1.8)
        self.play(Write(works), run_time=1)
        self.play(Indicate(works, color=WHITE, scale_factor=1.2))
        self.wait(1.5)
        better = Tex(r"Better yet\dots").scale(1.8).move_to(DOWN * 1.8)
        self.play(ReplacementTransform(works, better), run_time=1)
        self.wait(1.5)
        three = Tex("It's basically three formulas in one!").scale(1.4).move_to(DOWN * 1.8)
        self.play(ReplacementTransform(better, three), run_time=1.2)
        self.wait(2.5)

        # The text clears and the formula moves up (a little smaller) to make room.
        formula.generate_target()
        formula.target.scale(WRAP_SCALE / 1.5).move_to([0, WRAP_YS[0], 0])
        formula.target.shift(LEFT * formula.target[1].get_center()[0])     # its "=" at x = 0
        self.play(FadeOut(three), MoveToTarget(formula), run_time=1.2)

        # [Show:] a copy of the formula in the middle, which becomes
        #         LCM(a,b) x GCF(a,b) = a x b   (the GCF moves to the left side; white x)
        mid = formula.copy().move_to([0, WRAP_YS[1], 0])
        self.play(TransformFromCopy(formula, mid), run_time=1.2)
        self.wait(0.5)
        m_lcm, m_eq, m_num, m_bar, m_den = mid[0], mid[1], mid[2][0], mid[2][1], mid[2][2]
        m_times = MathTex(r"\times").scale(WRAP_SCALE)          # white times sign
        target = VGroup(m_lcm.copy(), m_times.copy(), m_den.copy(), m_eq.copy(), m_num.copy())
        target.arrange(RIGHT, buff=0.25).move_to([0, WRAP_YS[1], 0])
        target.shift(LEFT * target[3].get_center()[0])                      # "=" at x = 0
        m_times.move_to(target[1])
        self.play(
            m_lcm.animate.move_to(target[0]),
            m_den.animate.move_to(target[2]),
            m_eq.animate.move_to(target[3]),
            m_num.animate.move_to(target[4]),
            FadeOut(m_bar), FadeIn(m_times),
            run_time=1.8,
        )
        middle = VGroup(m_lcm, m_times, m_den, m_eq, m_num)
        self.wait(2)

        # [Show:] a copy of the middle formula at the bottom, which becomes
        #         GCF(a,b) = a x b / LCM(a,b)   (the LCM moves under the a x b; the x goes)
        low = middle.copy().move_to([0, WRAP_YS[2], 0])
        self.play(TransformFromCopy(middle, low), run_time=1.2)
        self.wait(0.5)
        b_lcm, b_times, b_den, b_eq, b_num = low
        b_bar = Line(LEFT, RIGHT, color=WHITE, stroke_width=4)
        b_bar.set_width(max(b_num.width, b_lcm.width) + 0.3)
        frac = VGroup(b_num.copy(), b_bar, b_lcm.copy()).arrange(DOWN, buff=0.18)
        target = VGroup(b_den.copy(), b_eq.copy(), frac).arrange(RIGHT, buff=0.35)
        target[1].match_y(frac[1])
        target[0].match_y(frac[1])
        target.move_to([0, WRAP_YS[2], 0])
        target.shift(LEFT * target[1].get_center()[0])                      # "=" at x = 0
        self.play(
            b_den.animate.move_to(target[0]),
            b_eq.animate.move_to(target[1]),
            b_num.animate.move_to(frac[0]),
            b_lcm.animate.move_to(frac[2]),
            Create(b_bar), FadeOut(b_times),
            run_time=1.8,
        )
        bottom = VGroup(b_den, b_eq, b_num, b_bar, b_lcm)
        self.wait(2)

        # [Show:] the three formulas move closer together, making room at the top for
        #         Go ahead and apply this formula to some examples!
        self.play(
            formula.animate.set_y(WRAP_TIGHT_YS[0]),
            middle.animate.set_y(WRAP_TIGHT_YS[1]),
            bottom.animate.set_y(WRAP_TIGHT_YS[2]),
            run_time=1.2,
        )
        go = Tex("Go ahead and apply this formula to some examples!").scale(1.1)
        if go.width > 12.8:
            go.scale(12.8 / go.width)
        go.move_to([0, GO_TEXT_Y, 0])
        self.play(Write(go), run_time=2)
        # NARRATION: "Now let's go through some examples to see it in action!"
        self.wait(5)


# =====================================================================
# Run directly:  python module2_part3_magic_formula_CD15.py
# =====================================================================
# Needed when `python -m manim` can't start (see the no-Pango note at the top).
# It does the same thing as:  manim -pqh module2_part3_magic_formula_CD15.py Module2Part3MagicFormula
if __name__ == "__main__":
    config.quality = "high_quality"     # 1080p60; use "low_quality" for quick previews
    config.preview = True               # open the video when it finishes
    Module2Part3MagicFormula().render()
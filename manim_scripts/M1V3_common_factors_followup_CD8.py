"""
Common Factors: Hopping Game follow-up, Venn diagram version.
Manim Community Edition script.

Render with:
    python -m manim -pql common_factors_followup_CD8.py CommonFactorsVenn      (quick preview)
    python -m manim -pqh common_factors_followup_CD8.py CommonFactorsVenn      (high quality)

Notes
-----
* Only the text shown in the lesson description appears on screen.
  Everything else is narrated, so each section ends with a `self.wait(...)`
  to leave room for the voice-over. Adjust the WAIT_* constants below to
  match the pace of your narration.
* Tex()/MathTex() are used for ALL text (LaTeX's Computer Modern font), to
  match the other videos. This requires a working LaTeX install.
* The "Common Factors" title stays on screen the whole time; clear_screen()
  removes everything except the title.

Structure
---------
  0. "Common Factors" title (persistent)
  1. "Factors of 6: 1, 2, 3, 6" at the top, then "Factors of 8: 1, 2, 4, 8"
     below it (left edges lined up). A pause for narration.
  2. A blue circle (6, left) and a green circle (8, right) are drawn below.
     "Factors of 6" / "Factors of 8" (colons dropped) move to the top of
     their circles, then the numbers move onto their circles, evenly spaced.
     (Plain moves, not transforms: each piece of text travels as itself.)
  3. 1 and 2 turn bold + yellow inside each circle.
  4. The circles slide together into a Venn diagram with 1 and 2 shared.
  5. The shared 2 turns reddish-orange: the Greatest Common Factor.
  6. Everything clears (the title stays). "This means the Greatest Common
     Factor of 6 and 8 is 2" is written as one line, left to right
     (everything from "Greatest" on in reddish-orange). "This means the"
     fades away and the rest becomes "GCF(6,8) = 2", all reddish-orange.

Colors
------
6 = blue, 8 = bluish green (as in Common Multiples), common factors = yellow,
GCF = orange (as in Module 2).

Geometry (why numbers never touch a circle edge)
------------------------------------------------
Every number is placed at a point whose whole bounding box sits well inside
the circle(s) it belongs to, and well outside any circle it does not belong
to. While the circles slide together, each number moves in a straight line
that stays inside its own circle (both the start and end points are inside
it, and the circle itself moves in a straight line too), so numbers never
cross their own circle's boundary mid-animation either.
"""

import numpy as np
from manim import *

# --------------------------------------------------------------------------
# COLOR-BLIND FRIENDLY PALETTE (shared by every video and the website)
#   a #6FA8FF blue | b #009E73 bluish green | times / "groups of" #29EAFF cyan
#   factors #F2E15C yellow | GCF and tiles #FF7F0E orange
#   multiples #FFAABB pink | LCM #9D4EDD violet | red X #E6194B | check #66FFB2
# --------------------------------------------------------------------------
# --------------------------------------------------------------------------
# Timing constants (seconds): tweak these to fit your narration
# --------------------------------------------------------------------------
WAIT_AFTER_TITLE = 1.0        # brief beat after the title appears
WAIT_AFTER_LIST_6 = 2.5       # "Once again, the factors of 6: 1, 2, 3, 6..."
WAIT_AFTER_LISTS = 4.5        # "...and the factors of 8: 1, 2, 4, 8 tell us
                              #  which hops will work."
WAIT_AFTER_CIRCLES = 1.0      # beat once both circles are drawn
WAIT_AFTER_LABELS = 0.5       # labels on top of the circles, before the numbers
WAIT_AFTER_NUMBERS = 3.0      # "Let's compare these lists. You might notice
                              #  that there's some overlap"
WAIT_AFTER_HIGHLIGHT = 5.0    # "1 and 2 are factors of 6, and they are also
                              #  factors of 8."
WAIT_AFTER_VENN = 7.0         # "This makes 1 and 2 COMMON FACTORS of 6 and 8.
                              #  This brings us to what a Greatest Common
                              #  Factor is. There are only 2 factors in our
                              #  overlap."
WAIT_BEFORE_EMPHASIS = 6.0    # "The Greatest Common Factor is simply the
                              #  largest number in our list of common
                              #  factors. In this case, our GCF is 2:"
WAIT_AFTER_EMPHASIS = 3.0     # a beat on the highlighted 2
WAIT_BEFORE_GCF = 7.0         # "We've been dealing with a lot of lists so
                              #  far... mathematicians usually abbreviate
                              #  it by writing"
WAIT_AFTER_SENTENCE = 4.0     # "This means the Greatest Common Factor of 6
                              #  and 8 is 2"
WAIT_AT_END = 5.0             # hold the final frame

# --------------------------------------------------------------------------
# Style constants. LaTeX text comes out smaller than the old Text() at the
# same font_size, so these are about 1.45x the old sizes (the same size on
# screen as before).
# --------------------------------------------------------------------------
TITLE_FONT_SIZE = 90          # same as the Factors and Common Multiples titles
LIST_FONT_SIZE = 52           # "Factors of 6: 1, 2, 3, 6" (and the labels
                              # above the circles, which are the same text)
NUMBER_FONT_SIZE = 64         # numbers inside the circles
GCF_FONT_SIZE = 134           # the final "GCF(6,8) = 2"
SENTENCE_FONT_SIZE = 67       # "This means the Greatest Common Factor of ..."
MAX_TEXT_WIDTH = 12.5         # keep text inside the 14.2-unit-wide frame
MAX_LABEL_WIDTH = 3.6         # keep circle labels from colliding in the Venn

CIRCLE_6_COLOR = "#6FA8FF"  # 6 is blue and 8 bluish green, as in Common Multiples
CIRCLE_8_COLOR = "#009E73"
CIRCLE_FILL_OPACITY = 0.12    # light tint, so the overlap reads as a darker lens
COMMON_COLOR = "#F2E15C"        # bold color of the shared factors 1 and 2
GCF_COLOR = "#FF7F0E"         # orange, the GCF color used in Module 2

# --------------------------------------------------------------------------
# Layout constants. The title occupies roughly y = 2.6 to 3.5 (the frame
# spans x = -7.1 to 7.1 and y = -4 to 4), so everything sits below it.
# --------------------------------------------------------------------------
LIST_6_Y = 2.05               # "Factors of 6: ..." (top line)
LIST_8_Y = 1.35               # "Factors of 8: ..." (just below it)
LIST_LEFT_X = -4.4            # both lists start here, so their numbers sit
                              # between the two circles and have a clear path
                              # down into them
LABEL_Y = 0.8                 # "Factors of N" labels on top of the circles
CIRCLE_CENTER_Y = -1.55       # circles span y = -3.4 to 0.3
CIRCLE_RADIUS = 1.85
RING_RADIUS = 1.2            # numbers sit on this inner ring: far enough in
                              # that their boxes clear the circle's edge
GCF_Y = -0.6                  # height of the final "GCF(6,8) = 2"
SIDE_X = 3.6                  # circles sit at x = -3.6 (6) / +3.6 (8)

# Venn diagram: centers are +/- VENN_SEPARATION / 2 from the middle.
# Overlap (lens) is 2 * CIRCLE_RADIUS - VENN_SEPARATION = 1.4 units wide.
VENN_SEPARATION = 2.3
LENS_Y_OFFSET = 0.45          # shared 1 sits this far above the center line,
                              # shared 2 this far below
EXCLUSIVE_X_OFFSET = 0.7      # how far toward the outside edge the non-shared
EXCLUSIVE_Y_OFFSET = 0.55     # numbers (3, 6 / 4, 8) sit from their center
LABEL_8_PATH_ARC = 0.8        # how far the 8 label dips below its own numbers
NUMBERS_PATH_ARC = 1.1        # how much the numbers curve away from the labels
VENN_LABEL_X = 2.1            # labels sit above the non-overlapping parts

# Angles (degrees) of each number around its circle: four numbers, 90 apart.
# The two circles are mirror images, with 1 and 2 on the sides that will face
# each other, so the move into the Venn diagram is short and tidy.
RING_ANGLES_6 = {1: 45, 2: -45, 3: -135, 6: 135}      # left circle
RING_ANGLES_8 = {1: 135, 2: -135, 4: -45, 8: 45}      # right circle


def fit_width(mobject, max_width=MAX_TEXT_WIDTH):
    """Shrink a mobject (only if needed) so it never runs off screen."""
    if mobject.width > max_width:
        mobject.scale_to_fit_width(max_width)
    return mobject


def make_factor_list(n, numbers, number_color):
    """
    "Factors of 6: 1, 2, 3, 6" typeset as ONE line (so everything shares a
    baseline), with each number its own piece so it can fly to its circle.

    Returns (line, label, colon, digits, commas):
        line   -> the whole line
        label  -> "Factors of 6" without its colon (the 6 in its circle's color)
        colon  -> the colon after it (fades out)
        digits -> {1: digits of 1, 2: digits of 2, ...} (no commas)
        commas -> the commas (fade out)
    """
    pieces = [f"Factors of {n}:"] + [
        f"{d}," if i < len(numbers) - 1 else f"{d}" for i, d in enumerate(numbers)
    ]
    line = Tex(*pieces, font_size=LIST_FONT_SIZE, arg_separator=r"\ ")
    label = VGroup(*line[0][:-1])                      # "Factors of 6"
    colon = line[0][-1]
    label[len("Factorsof")].set_color(number_color)   # the 6 / 8 in the label
    digits = {}
    commas = VGroup()
    for k, d in enumerate(numbers):
        item = line[k + 1]
        digits[d] = VGroup(*item[:len(str(d))])
        commas.add(*item[len(str(d)):])
    return line, label, colon, digits, commas


class FactorCircle:
    """
    One circle of factors: the circle, its "Factors of N" label (no colon),
    and one MathTex object per factor, evenly spaced around an inner ring.
    """

    def __init__(self, n, numbers, ring_angles, color, center_x):
        self.n = n
        self.numbers = list(numbers)
        center = np.array([center_x, CIRCLE_CENTER_Y, 0.0])

        # The tinted circle sits behind everything else (z_index 0)
        self.circle = Circle(
            radius=CIRCLE_RADIUS, color=color, stroke_width=5,
            fill_color=color, fill_opacity=CIRCLE_FILL_OPACITY,
        ).move_to(center)
        self.circle.set_z_index(0)

        # Label centered above the circle, without a colon
        self.label = Tex(f"Factors of {n}", font_size=LIST_FONT_SIZE)
        self.label[0][len("Factorsof")].set_color(color)
        fit_width(self.label, MAX_LABEL_WIDTH)
        self.label.move_to([center_x, LABEL_Y, 0])
        self.label.set_z_index(2)

        # Numbers evenly spaced around the inner ring
        self.nums = {}
        for num in self.numbers:
            angle = np.deg2rad(ring_angles[num])
            offset = RING_RADIUS * np.array([np.cos(angle), np.sin(angle), 0.0])
            text = MathTex(str(num), font_size=NUMBER_FONT_SIZE)
            text.move_to(center + offset)
            text.set_z_index(2)
            self.nums[num] = text

    def parts(self):
        """
        All the pieces of this circle as a plain list.

        Deliberately a list, not a VGroup: animating a temporary VGroup makes
        Manim add that group to the scene, which would bury every number
        inside one object that clear_screen() then fades out as a whole.
        """
        return [self.circle, self.label, *self.nums.values()]


class CommonFactorsVenn(Scene):
    def construct(self):
        # ------------------------------------------------------------------
        # [ShowTitle:] [Common Factors]  (stays on screen the whole video)
        # ------------------------------------------------------------------
        self.title = Tex(r"\textbf{Common Factors}", font_size=TITLE_FONT_SIZE)
        self.title.to_edge(UP, buff=0.5)  # keeps it horizontally centered

        self.play(Write(self.title))
        self.wait(WAIT_AFTER_TITLE)

        self.show_lists()
        self.build_circles()
        self.highlight_common_factors()
        self.merge_into_venn()
        self.emphasize_gcf()

        # Narration: "We've been dealing with a lot of lists so far, but to
        # summarize the result, mathematicians usually abbreviate it by writing"
        # (the diagram stays visible while this is said, then everything clears)
        self.wait(WAIT_BEFORE_GCF)
        self.clear_screen()
        self.show_gcf_notation()

    # ----------------------------------------------------------------------
    # Part 1: "Factors of 6: 1, 2, 3, 6" then "Factors of 8: 1, 2, 4, 8"
    # ----------------------------------------------------------------------
    def show_lists(self):
        (self.list_6, self.label_6, self.colon_6, self.digits_6,
         commas_6) = make_factor_list(6, [1, 2, 3, 6], CIRCLE_6_COLOR)
        (self.list_8, self.label_8, self.colon_8, self.digits_8,
         commas_8) = make_factor_list(8, [1, 2, 4, 8], CIRCLE_8_COLOR)
        self.commas = VGroup(commas_6, commas_8)

        # Both lines start at the same x (their left edges line up)
        self.list_6.move_to([0, LIST_6_Y, 0])
        self.list_8.move_to([0, LIST_8_Y, 0])
        for line in (self.list_6, self.list_8):
            line.shift(RIGHT * (LIST_LEFT_X - line.get_left()[0]))

        # [Show:] [Factors of 6: 1, 2, 3, 6]
        self.play(Write(self.list_6), run_time=1.5)
        # Narration: "Once again, the factors of 6: 1, 2, 3, 6..."
        self.wait(WAIT_AFTER_LIST_6)

        # [Show:] [Factors of 8: 1, 2, 4, 8]
        self.play(Write(self.list_8), run_time=1.5)
        # Narration: "...and the factors of 8: 1, 2, 4, 8 tell us which hops
        # will work."
        self.wait(WAIT_AFTER_LISTS)

    # ----------------------------------------------------------------------
    # Part 2: Circles below; labels move to their tops; numbers move in
    # ----------------------------------------------------------------------
    def build_circles(self):
        self.c6 = FactorCircle(6, [1, 2, 3, 6], RING_ANGLES_6, CIRCLE_6_COLOR, -SIDE_X)
        self.c8 = FactorCircle(8, [1, 2, 4, 8], RING_ANGLES_8, CIRCLE_8_COLOR, SIDE_X)

        # [Show:] a blue circle (6) and a green circle (8) below the lists
        self.play(Create(self.c6.circle), Create(self.c8.circle), run_time=1.5)
        self.wait(WAIT_AFTER_CIRCLES)

        # "Factors of 6:" / "Factors of 8:" move to the tops of their circles.
        # These are plain moves (no transforms): the colon fades and the rest
        # of the label travels as it is. The 8 label goes first, dipping under
        # its own numbers on the way to the right circle; then the 6 label
        # drops down to the left circle through the space the 8 label left.
        self.play(FadeOut(self.commas), FadeOut(self.colon_8),
                  FadeOut(self.colon_6), run_time=0.5)
        self.move_into_place(self.label_8, self.c8.label, LABEL_8_PATH_ARC, 1.5)
        self.move_into_place(self.label_6, self.c6.label, 0, 1.0)
        self.wait(WAIT_AFTER_LABELS)

        # Then the numbers move onto their circles (growing to the circle
        # size on the way): the 8s first (down and to the right), then the
        # 6s one after another, the one with the farthest to go first
        # (6, 3, 2, 1), so their paths never cross. Each group curves away
        # from its circle's label: under it, not through it.
        self.play(*[
            self.moving(self.digits_8[n], self.c8.nums[n], NUMBERS_PATH_ARC)
            for n in self.c8.numbers
        ], run_time=1.5)
        self.play(LaggedStart(*[
            self.moving(self.digits_6[n], self.c6.nums[n], -NUMBERS_PATH_ARC)
            for n in (6, 3, 2, 1)
        ], lag_ratio=0.35), run_time=2.2)
        # Swap each moved piece for the identical circle copy used from now on
        for digits, circle in ((self.digits_8, self.c8), (self.digits_6, self.c6)):
            for n in circle.numbers:
                self.remove(digits[n])
                self.add(circle.nums[n])
        # Narration: "Let's compare these lists. You might notice that
        # there's some overlap"
        self.wait(WAIT_AFTER_NUMBERS)

    def moving(self, piece, target, path_arc):
        """A plain move (no transform): `piece` travels along an arc to where
        `target` is and grows/shrinks to its size."""
        return (piece.animate(path_arc=path_arc)
                .scale(target.height / piece.height)
                .move_to(target))

    def move_into_place(self, piece, target, path_arc, run_time):
        """Move `piece` onto `target` (which looks identical), then swap the
        two so the rest of the video uses `target`."""
        self.play(self.moving(piece, target, path_arc), run_time=run_time)
        self.remove(piece)
        self.add(target)

    # ----------------------------------------------------------------------
    # Part 3: Bold + recolor 1 and 2 inside each circle
    # ----------------------------------------------------------------------
    def highlight_common_factors(self):
        animations = []
        for circle in (self.c6, self.c8):
            for n in (1, 2):
                old = circle.nums[n]
                # Bold can't be switched on in place, so morph the number into
                # a bold, colored copy of itself.
                bold = MathTex(rf"\mathbf{{{n}}}", font_size=NUMBER_FONT_SIZE,
                               color=COMMON_COLOR)
                bold.move_to(old)
                bold.set_z_index(2)
                animations.append(Transform(old, bold))
        self.play(*animations, run_time=1.0)

        # Narration: "1 and 2 are factors of 6, and they are also factors of 8."
        self.wait(WAIT_AFTER_HIGHLIGHT)

    # ----------------------------------------------------------------------
    # Part 4: Slide the circles together into a Venn diagram
    # ----------------------------------------------------------------------
    def merge_into_venn(self):
        half = VENN_SEPARATION / 2
        cy = CIRCLE_CENTER_Y

        c6_center = np.array([-half, cy, 0.0])
        c8_center = np.array([+half, cy, 0.0])

        # Where every number lands. The shared 1 and 2 sit in the middle of
        # the overlap (x = 0); the others sit in the middle of their circle's
        # non-overlapping part, stacked one above the other like the shared ones.
        lens = {
            1: np.array([0.0, cy + LENS_Y_OFFSET, 0.0]),
            2: np.array([0.0, cy - LENS_Y_OFFSET, 0.0]),
        }
        targets_6 = {
            **lens,
            6: c6_center + np.array([-EXCLUSIVE_X_OFFSET, +EXCLUSIVE_Y_OFFSET, 0.0]),
            3: c6_center + np.array([-EXCLUSIVE_X_OFFSET, -EXCLUSIVE_Y_OFFSET, 0.0]),
        }
        targets_8 = {
            **lens,
            8: c8_center + np.array([+EXCLUSIVE_X_OFFSET, +EXCLUSIVE_Y_OFFSET, 0.0]),
            4: c8_center + np.array([+EXCLUSIVE_X_OFFSET, -EXCLUSIVE_Y_OFFSET, 0.0]),
        }

        animations = [
            self.c6.circle.animate.move_to(c6_center),
            self.c8.circle.animate.move_to(c8_center),
            # Labels slide outward so they don't run into each other
            self.c6.label.animate.move_to([-VENN_LABEL_X, LABEL_Y, 0]),
            self.c8.label.animate.move_to([+VENN_LABEL_X, LABEL_Y, 0]),
        ]
        for n, target in targets_6.items():
            animations.append(self.c6.nums[n].animate.move_to(target))
        for n, target in targets_8.items():
            if n in (1, 2):
                # The 8-circle's 1 and 2 merge into the 6-circle's copies:
                # they glide to the same spot while fading out, so only one
                # 1 and one 2 remain in the overlap.
                animations.append(
                    self.c8.nums[n].animate.move_to(target).set_opacity(0)
                )
            else:
                animations.append(self.c8.nums[n].animate.move_to(target))

        self.play(*animations, run_time=3.0)

        # The faded duplicates are invisible now; remove them for good
        self.remove(self.c8.nums[1], self.c8.nums[2])

        # Narration: "This makes 1 and 2 COMMON FACTORS of 6 and 8. This brings
        # us to what a Greatest Common Factor is. There are only 2 factors in
        # our overlap."
        self.wait(WAIT_AFTER_VENN)

    # ----------------------------------------------------------------------
    # Part 5: The 2 in the overlap is the Greatest Common Factor
    # ----------------------------------------------------------------------
    def emphasize_gcf(self):
        # Narration: "The Greatest Common Factor is simply the largest number
        # in our list of common factors. In this case, our GCF is 2:"
        self.wait(WAIT_BEFORE_EMPHASIS)

        two = self.c6.nums[2]  # the shared 2 now sitting in the overlap
        self.play(two.animate.set_color(GCF_COLOR), run_time=0.6)
        self.play(Indicate(two, color=GCF_COLOR, scale_factor=1.5))
        self.wait(WAIT_AFTER_EMPHASIS)

    # ----------------------------------------------------------------------
    # Part 6: "This means the Greatest Common Factor of 6 and 8 is 2"
    #         -> GCF(6,8) = 2
    # ----------------------------------------------------------------------
    def show_gcf_notation(self):
        # [Text:] "This means the Greatest Common Factor of 6 and 8 is 2"
        # Everything from "Greatest" on is reddish-orange. The sentence is
        # ONE line of LaTeX with two pieces (so both share a baseline):
        #   sentence[0] -> "This means the"
        #   sentence[1] -> "Greatest Common Factor of 6 and 8 is 2"
        sentence = Tex("This means the", "Greatest Common Factor of 6 and 8 is 2",
                       font_size=SENTENCE_FONT_SIZE, arg_separator=r"\ ")
        sentence[1].set_color(GCF_COLOR)
        fit_width(sentence)
        sentence.move_to([0, GCF_Y, 0])

        # ONE Write for the whole sentence, so it is written left to right
        # from start to finish (the white words first, then the colored
        # ones), never both parts at once.
        self.play(Write(sentence), run_time=3.5)
        # Swap the sentence for its two pieces (nothing visible changes) so
        # each piece can be animated on its own below.
        prefix, rest = sentence[0], sentence[1]
        self.remove(sentence)
        self.add(prefix, rest)
        self.wait(WAIT_AFTER_SENTENCE)

        # [Show:] [GCF(6,8) = 2]  (entirely reddish-orange)
        # "This means the" fades away; the colored rest becomes the equation.
        gcf = MathTex(r"\mathrm{GCF}(6,8) = 2", font_size=GCF_FONT_SIZE,
                      color=GCF_COLOR)
        fit_width(gcf)
        gcf.move_to([0, GCF_Y, 0])
        self.play(FadeOut(prefix), ReplacementTransform(rest, gcf), run_time=2.5)
        self.wait(WAIT_AT_END)

    # ----------------------------------------------------------------------
    # Helper: fade out everything on screen EXCEPT the title (and anything
    # listed in `keep`)
    # ----------------------------------------------------------------------
    def clear_screen(self, keep=()):
        to_clear = [
            mob for mob in self.mobjects
            if mob is not self.title and not any(mob is k for k in keep)
        ]
        if to_clear:
            self.play(*[FadeOut(mob) for mob in to_clear])
        self.wait(0.5)

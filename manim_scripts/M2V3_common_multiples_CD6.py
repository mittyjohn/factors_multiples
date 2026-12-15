"""
Module 2: Making Connections
Part 2: Visualizing Common Multiples
=====================================================================

Render (Manim Community Edition):
    manim -pql module2_part2_common_multiples_CD6.py Module2Part2CommonMultiples   (quick preview)
    manim -pqh module2_part2_common_multiples_CD6.py Module2Part2CommonMultiples   (final quality)

Storyboard (in order):
    1. GCF recap ........ 6-by-4 rectangle, 2x2 tile in the corner, GCF(4,6) -> 2
    2. Question ......... "These rectangles help us see common factors..." /
                          "... what about common multiples?"
    3. Common multiples . "... a x b ...", with the 6-by-4 rectangle shown again:
                          "4 groups of 6" (green strips, one per row), then
                          "6 groups of 4" (blue strips, one per column); each
                          "groups of" turns into a times sign (4 x 6, 6 x 4).
                          Then "LCM(a,b), ... a x b ..." (caption: they don't
                          help with LCM)
    4. "Or do they?" ..... -> "Sometimes LCM(a,b) = ab"
    5. a = 5, b = 7 ..... lists of multiples, first overlap at 35
    6. LCM(5,7) = 35 = 5x7  ->  LCM(5,7) = 5x7
    7. 5-by-7 rectangle . "This only works because LCM(5,7) = 5x7"
    8. Not always true .. "LCM(5,7) = 5x7" moves into place and its numbers
                          turn into letters: LCM(a,b) != axb,
                          "This isn't always true..."
    9. Closing question . "When does LCM(a,b) = a x b?", which becomes
                          "LCM(a,b) <-?-> a x b" (a "?" over a double arrow),
                          then "See if you can find a pattern!"

Timing:
    Every narration line is marked with "# NARRATION:" and is followed by
    self.wait(...) placeholders sized at roughly 2.5 words per second.
    Once the audio is recorded, adjust the wait() values (or run_time values)
    so each visual lines up with its narration.

Color conventions (shared across Module 2):
    a (height) = blue, b (base) = bluish green, times signs (and "groups of") =
    cyan, "multiples" / "Common Multiples" = pink, LCM = violet,
    GCF and the 2x2 tile = orange.
"""

from manim import *

# --------------------------------------------------------------------------
# COLOR-BLIND FRIENDLY PALETTE (shared by every video and the website)
#   a #6FA8FF blue | b #009E73 bluish green | times / "groups of" #29EAFF cyan
#   factors #F2E15C yellow | GCF and tiles #FF7F0E orange
#   multiples #FFAABB pink | LCM #9D4EDD violet | red X #E6194B | check #66FFB2
# --------------------------------------------------------------------------
# =====================================================================
# Colors
# =====================================================================
A_COLOR = "#6FA8FF"       # the number a (rectangle height)
B_COLOR = "#009E73"      # the number b (rectangle base)
TIMES_COLOR = "#29EAFF"  # cyan: every times sign and "groups of"
LCM_COLOR = "#9D4EDD"   # least common multiple: violet
MULTIPLES_COLOR = "#FFAABB"  # the words "multiples" / "Common Multiples": pink
GCF_COLOR = "#FF7F0E"   # orange: greatest common factor
RECT_FILL = BLUE_E      # soft fill for rectangles
TILE_2 = GCF_COLOR      # the 2x2 tile matches GCF (it was yellow in Part 1:
                        # update Part 1 too if the tiles should match there)

# =====================================================================
# Layout constants
# =====================================================================
# GCF recap rectangle (6-by-4): one grid cell is GCF_UNIT screen units wide.
GCF_UNIT = 0.6
GCF_ROWS, GCF_COLS = 4, 6       # a = 4 (height), b = 6 (base)

# Final 5-by-7 rectangle that visualizes LCM(5,7) = 5x7.
LCM_UNIT = 0.5
LCM_ROWS, LCM_COLS = 5, 7       # a = 5 (height), b = 7 (base)

# The two lists of multiples are placed by VALUE along a shared horizontal
# scale (like a number line). That way, any value that appears in both lists
# (here, 35) lands at the exact same x position and lines up vertically.
X0 = -2.6               # screen x position of the value 0
K = 0.22                # screen units per 1 unit of value (35 -> x = 5.1)
LABEL_RIGHT = -2.2      # right edge of the "Multiples of n:" labels

TWO_BUFF = 0.25         # gap between the corner tile and each "2" label
MAX_LINE_WIDTH = 13.0   # keep lines inside the 14.2-unit-wide frame

# The 6-by-4 rectangle shown again under "Common Multiples of a and b: ..."
ROWS_COLS_UNIT = 0.55
ROWS_COLS_CENTER = LEFT * 2.2 + DOWN * 1.1
STRIP_INSET = 0.07      # row/column strips sit this far inside each grid line
ROWS_COLS_TEXT_X = 0.8  # left edge of "4 groups of 6" / "6 groups of 4"
GROUPS_TO_TIMES_DELAY = 1.0  # pause before "groups of" becomes a times sign
ROWS_TEXT_Y = -0.65
COLS_TEXT_Y = -1.55

NOT_EQUAL_Y = 0.4       # where LCM(a,b) != a x b sits
FINAL_Q_Y = 0.5         # "When does LCM(a,b) = a x b?"
PATTERN_BUFF = 0.7      # gap between that question and "See if you can..."
FACTORS_LINE_Y = 0.6    # "These rectangles help us see common factors..."
QUESTION_Y = -0.5       # "... what about common multiples?"
QUESTION_ARROW_LENGTH = 1.8  # the double arrow in "LCM(a,b) <-?-> a x b"


class Module2Part2CommonMultiples(Scene):
    # =================================================================
    # Helper methods
    # =================================================================
    def fn_tex(self, name, a, b):
        """LaTeX string for a two-argument function, e.g. fn_tex("LCM", 5, 7)
        gives the string \\text{LCM}(5,7)."""
        return rf"\text{{{name}}}({a},{b})"

    def make_gridlines(self, rect, rows, cols, unit):
        """Thin white gridlines inside `rect`, one line per grid unit."""
        left, right = rect.get_left()[0], rect.get_right()[0]
        bottom, top = rect.get_bottom()[1], rect.get_top()[1]
        lines = VGroup()
        for i in range(1, cols):                      # vertical lines
            x = left + i * unit
            lines.add(Line([x, bottom, 0], [x, top, 0]))
        for j in range(1, rows):                      # horizontal lines
            y = bottom + j * unit
            lines.add(Line([left, y, 0], [right, y, 0]))
        lines.set_stroke(WHITE, width=1, opacity=0.45)
        return lines

    def make_rect(self, rows, cols, unit, center):
        """A filled rectangle `cols` x `rows` grid units in size."""
        return Rectangle(
            width=cols * unit, height=rows * unit,
            stroke_color=WHITE, stroke_width=4,
            fill_color=RECT_FILL, fill_opacity=0.35,
        ).move_to(center)

    def color_a_times_b(self, a_part, times_part, b_part):
        """a (or its number) blue, the times sign blue-green, b green."""
        a_part.set_color(A_COLOR)
        times_part.set_color(TIMES_COLOR)
        b_part.set_color(B_COLOR)

    def make_strips(self, rect, rows, cols, unit, along_rows, color):
        """
        One strip per row (along_rows=True) or per column, each covering its
        row/column of `rect` and inset a little so neighbours stay apart.
        """
        strips = VGroup()
        left, top = rect.get_left()[0], rect.get_top()[1]
        count = rows if along_rows else cols
        for i in range(count):
            if along_rows:
                width, height = cols * unit, unit
                center = [left + width / 2, top - (i + 0.5) * unit, 0]
            else:
                width, height = unit, rows * unit
                center = [left + (i + 0.5) * unit, top - height / 2, 0]
            strips.add(RoundedRectangle(
                width=width - 2 * STRIP_INSET, height=height - 2 * STRIP_INSET,
                corner_radius=0.06, stroke_color=color, stroke_width=3,
                fill_color=color, fill_opacity=0.4,
            ).move_to(center))
        return strips

    def groups_text(self, count, size, count_color, size_color, y):
        """ "4 groups of 6": the numbers in their colors, the words blue-green,
        left edge at ROWS_COLS_TEXT_X."""
        text = Tex(f"${count}$", "groups of", f"${size}$", arg_separator=r"\ ").scale(1.1)
        text[0].set_color(count_color)
        text[1].set_color(TIMES_COLOR)
        text[2].set_color(size_color)
        text.move_to([0, y, 0])
        text.shift(RIGHT * (ROWS_COLS_TEXT_X - text.get_left()[0]))
        return text

    def groups_to_times(self, text, count_color, size_color):
        """
        "4 groups of 6" -> "4 x 6": "groups of" becomes a blue-green times
        sign and the numbers slide in next to it (same left edge, same line).
        Returns what is on screen afterwards.
        """
        count, size = text[0], text[2]
        target = MathTex(r"\times").scale(1.1).set_color(TIMES_COLOR)
        gap = 0.18
        # Lay out "count x size" from the left edge, on the numbers' line
        count_target = count.copy()
        target.next_to(count_target, RIGHT, buff=gap)
        target.match_y(count_target)
        size_target = size.copy().next_to(target, RIGHT, buff=gap).match_y(count_target)
        self.play(ReplacementTransform(text[1], target),
                  size.animate.move_to(size_target), run_time=0.8)
        return VGroup(count, target, size)

    def multiples_row(self, n, upto, y, color):
        """Build one row: a "Multiples of n:" label plus n, 2n, 3n, ... up to `upto`.

        Each number is positioned by its VALUE (x = X0 + value * K), so numbers
        shared between rows line up vertically.
        Returns (label, numbers) where `numbers` is a VGroup in increasing order.
        """
        label = Tex("Multiples", " of ", f"${n}$", ":").scale(0.9)
        label[0].set_color(MULTIPLES_COLOR)
        label[2].set_color(color)
        label.move_to([LABEL_RIGHT - label.width / 2, y, 0])  # right-align the label

        numbers = VGroup()
        for v in range(n, upto + 1, n):
            num = MathTex(str(v)).scale(0.95)
            num.move_to([X0 + v * K, y, 0])
            numbers.add(num)
        return label, numbers

    # =================================================================
    # The video
    # =================================================================
    def construct(self):
        self.camera.background_color = BLACK   # 3b1b-style black background

        # -------------------------------------------------------------
        # [ShowTitle:] Visualizing Common Multiples
        # The title stays on screen for the whole video.
        # -------------------------------------------------------------
        title = Text("Visualizing Common Multiples", weight=BOLD).scale(0.9)
        title.to_edge(UP, buff=0.4)
        underline = Line(LEFT, RIGHT).set_width(title.width + 0.6)
        underline.next_to(title, DOWN, buff=0.15).set_stroke(GREY_B, 2)

        self.play(Write(title), Create(underline))
        self.wait(1)

        # =============================================================
        # SECTION 1: GCF recap (6-by-4 rectangle with a 2x2 tile)
        # =============================================================
        # NARRATION: "So far, we've been talking about how common factors can be
        #             visualized on an a-by-b rectangle."
        # The rectangle is nudged right to leave room for the left-hand GCF label.
        rect = self.make_rect(GCF_ROWS, GCF_COLS, GCF_UNIT, RIGHT * 0.6 + DOWN * 0.1)
        gridlines = self.make_gridlines(rect, GCF_ROWS, GCF_COLS, GCF_UNIT)
        six_label = MathTex("6", color=B_COLOR).scale(1.1).next_to(rect, DOWN, buff=0.25)
        four_label = MathTex("4", color=A_COLOR).scale(1.1).next_to(rect, RIGHT, buff=0.25)

        self.play(Create(rect), run_time=1)
        self.play(Create(gridlines, lag_ratio=0.05), Write(six_label), Write(four_label), run_time=1.5)
        self.wait(3.5)

        # NARRATION: "We found out that the Greatest Common Factor of two numbers
        #             can be understood as the largest square tile that can fully
        #             and evenly cover this rectangle."
        self.wait(2)

        # The 2x2 tile sits in the top-left corner (no internal gridlines).
        tile = Square(
            side_length=2 * GCF_UNIT,
            fill_color=TILE_2, fill_opacity=1,
            stroke_color=BLACK, stroke_width=1.5,
        )
        tile.move_to(rect.get_corner(UL) + RIGHT * GCF_UNIT + DOWN * GCF_UNIT)

        # GCF(4,6) labels sit beside the tile's two exterior-facing sides
        # (top side and left side, since the tile is in the top-left corner).
        gcf_top = MathTex(self.fn_tex("GCF", 4, 6), color=GCF_COLOR).scale(0.7)
        gcf_top.next_to(tile, UP, buff=0.3)
        gcf_left = MathTex(self.fn_tex("GCF", 4, 6), color=GCF_COLOR).scale(0.7)
        gcf_left.next_to(tile, LEFT, buff=0.3)

        self.play(FadeIn(tile), run_time=1)
        self.play(Write(gcf_top), Write(gcf_left), run_time=1.5)
        self.wait(2.5)    # "a brief moment" before the labels become the answer

        # Both GCF(4,6) labels transform into 2, the side length of the tile.
        # Each 2 sits the same distance (TWO_BUFF) from the tile.
        two_top = MathTex("2", color=GCF_COLOR).scale(0.9).next_to(tile, UP, buff=TWO_BUFF)
        two_left = MathTex("2", color=GCF_COLOR).scale(0.9).next_to(tile, LEFT, buff=TWO_BUFF)
        self.play(
            ReplacementTransform(gcf_top, two_top),
            ReplacementTransform(gcf_left, two_left),
            run_time=1,
        )
        self.wait(2.5)

        # =============================================================
        # SECTION 2: "What about common multiples?"
        # =============================================================
        # NARRATION: "Now you might be thinking: what about common multiples?"
        # [Show:] These rectangles help us see common factors...
        #         ... what about common multiples?
        # ("common factors" in the GCF color, "common multiples" in purple)
        recap = VGroup(rect, gridlines, tile, six_label, four_label, two_top, two_left)
        factors_line = Tex("These rectangles help us see ", "common factors", "...").scale(1.1)
        factors_line[1].set_color(GCF_COLOR)
        factors_line.move_to(UP * FACTORS_LINE_Y)
        question = Tex("... what about ", "common multiples", "?").scale(1.1)
        question[1].set_color(MULTIPLES_COLOR)
        question.move_to(UP * QUESTION_Y)
        for line in (factors_line, question):
            if line.width > MAX_LINE_WIDTH:
                line.scale_to_fit_width(MAX_LINE_WIDTH)

        self.play(FadeOut(recap), run_time=1)       # clear the rectangle recap
        self.play(Write(factors_line), run_time=1.5)
        self.wait(2)
        self.play(Write(question), run_time=1.2)
        self.wait(2.5)

        # =============================================================
        # SECTION 3: Common Multiples of a and b: ... ab ...
        # =============================================================
        # NARRATION: "Remember that these rectangles DO represent common multiples...
        #             but just the really obvious one, a times b..."
        cm_label = Tex("Common Multiples", " of ", "$a$", " and ", "$b$", ":").scale(1.0)
        cm_label[0].set_color(MULTIPLES_COLOR)
        cm_label[2].set_color(A_COLOR)
        cm_label[4].set_color(B_COLOR)

        # We build the WIDER version (with LCM) first only to find where the whole
        # line should sit; the label then stays put while the expression grows.
        # Pieces: [0] LCM(a,b) [1] , ..., [2] a [3] x [4] b [5] , ...
        expr_lcm = MathTex(
            self.fn_tex("LCM", "a", "b"), r",\ \dots,\ ", "a", r"\times", "b", r",\ \dots"
        ).scale(1.1)
        expr_lcm[0].set_color(LCM_COLOR)
        self.color_a_times_b(expr_lcm[2], expr_lcm[3], expr_lcm[4])
        line = VGroup(cm_label, expr_lcm).arrange(RIGHT, buff=0.35)
        # With "a x b" the line is a little wider than before: shrink it (and
        # the shorter version below, by the same amount) only if it won't fit.
        line_scale = min(1.0, MAX_LINE_WIDTH / line.width)
        line.scale(line_scale).move_to(UP * 1.8)

        # Shorter version: "..., a x b, ..." placed right after the label.
        # Pieces: [0] ..., [1] a [2] x [3] b [4] , ...
        expr_ab = MathTex(r"\dots,\ ", "a", r"\times", "b", r",\ \dots").scale(1.1 * line_scale)
        self.color_a_times_b(expr_ab[1], expr_ab[2], expr_ab[3])
        expr_ab.next_to(cm_label, RIGHT, buff=0.35 * line_scale)

        self.play(FadeOut(factors_line), FadeOut(question), run_time=0.8)
        self.play(Write(cm_label), run_time=1.2)
        self.wait(2.5)                                           # "Remember that these rectangles DO represent common multiples..."
        self.play(FadeIn(expr_ab, shift=LEFT * 0.2), run_time=1)
        self.play(Indicate(VGroup(expr_ab[1], expr_ab[2], expr_ab[3]),
                           color=TIMES_COLOR, scale_factor=1.4))   # "...a times b"
        self.wait(1.5)

        # [Show:] the 6-by-4 rectangle again (instead of "Our rectangles..."),
        # then its 4 rows and its 6 columns
        rc_rect = self.make_rect(GCF_ROWS, GCF_COLS, ROWS_COLS_UNIT, ROWS_COLS_CENTER)
        rc_grid = self.make_gridlines(rc_rect, GCF_ROWS, GCF_COLS, ROWS_COLS_UNIT)
        rc_six = MathTex("6", color=B_COLOR).scale(1.1).next_to(rc_rect, DOWN, buff=0.25)
        rc_four = MathTex("4", color=A_COLOR).scale(1.1).next_to(rc_rect, RIGHT, buff=0.25)
        self.play(Create(rc_rect), run_time=1)
        self.play(Create(rc_grid, lag_ratio=0.05), Write(rc_six), Write(rc_four),
                  run_time=1.2)
        self.wait(1)

        # 4 green strips, one per row (each row is 6 long), with "4 groups of 6",
        # which becomes "4 x 6" a moment later
        rows = self.make_strips(rc_rect, GCF_ROWS, GCF_COLS, ROWS_COLS_UNIT,
                                along_rows=True, color=B_COLOR)
        rows_text = self.groups_text("4", "6", A_COLOR, B_COLOR, ROWS_TEXT_Y)
        self.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.3),
                  Write(rows_text), run_time=1.8)
        self.wait(GROUPS_TO_TIMES_DELAY)
        rows_text = self.groups_to_times(rows_text, A_COLOR, B_COLOR)
        self.wait(1.5)

        # ...then 6 blue strips, one per column (each column is 4 tall), with
        # "6 groups of 4" below, which becomes "6 x 4"
        cols = self.make_strips(rc_rect, GCF_ROWS, GCF_COLS, ROWS_COLS_UNIT,
                                along_rows=False, color=A_COLOR)
        cols_text = self.groups_text("6", "4", B_COLOR, A_COLOR, COLS_TEXT_Y)
        self.play(FadeOut(rows),
                  LaggedStart(*[FadeIn(c) for c in cols], lag_ratio=0.2),
                  Write(cols_text), run_time=1.8)
        self.wait(GROUPS_TO_TIMES_DELAY)
        cols_text = self.groups_to_times(cols_text, B_COLOR, A_COLOR)
        self.wait(1.5)
        rows_cols = VGroup(rc_rect, rc_grid, rc_six, rc_four, cols, rows_text, cols_text)

        # =============================================================
        # SECTION 4: Common Multiples of a and b: LCM(a,b), ... a x b ...
        # =============================================================
        # NARRATION: "These rectangles don't seem to tell us anything about the
        #             LEAST common multiple..."
        # [Show:] (below the list) But they don't help us with LCM(a,b)...
        caption_pos = DOWN * 0.3
        caption_lcm = MathTex(
            r"\text{But they don't help us with }", self.fn_tex("LCM", "a", "b"), r"\dots"
        ).scale(1.1)
        caption_lcm[1].set_color(LCM_COLOR)
        caption_lcm.move_to(caption_pos)

        # The rectangle goes, then the list grows to include LCM(a,b) as the
        # caption appears below it.
        self.play(FadeOut(rows_cols), run_time=0.8)
        self.play(
            FadeTransform(expr_ab, expr_lcm),
            FadeIn(caption_lcm, shift=UP * 0.2),
            run_time=1.2,
        )
        self.play(Indicate(expr_lcm[0], color=LCM_COLOR, scale_factor=1.2))
        self.wait(3)

        # NARRATION: "... Or do they?"
        # The "But they don't help us..." caption turns into "Or do they?"
        or_do_they = Tex("Or do they?").scale(1.4)
        or_do_they.move_to(caption_pos)
        self.play(FadeTransform(caption_lcm, or_do_they), run_time=1)
        self.wait(2.5)

        # =============================================================
        # SECTION 5: Sometimes LCM(a,b) = ab
        # =============================================================
        # NARRATION: "Well, they definitely do sometimes! Why? Because sometimes
        #             a times b IS the Least Common Multiple of a and b!"
        sometimes = MathTex(
            r"\text{Sometimes }", self.fn_tex("LCM", "a", "b"), "=", "a", r"\times", "b"
        ).scale(1.3)
        sometimes[1].set_color(LCM_COLOR)
        self.color_a_times_b(sometimes[3], sometimes[4], sometimes[5])
        sometimes.move_to(DOWN * 0.3)

        self.wait(3)    # "Well, they definitely do sometimes! Why?"
        self.play(FadeTransform(or_do_they, sometimes), run_time=1.2)
        self.wait(3)

        # =============================================================
        # SECTION 6: Suppose a = 5 and b = 7
        # =============================================================
        # NARRATION: "Suppose a was 5 and b was 7"
        self.play(FadeOut(VGroup(cm_label, expr_lcm, sometimes)), run_time=1)

        ab_vals = MathTex("a", "=", "5", r",\quad ", "b", "=", "7").scale(1.4)
        ab_vals[0].set_color(A_COLOR)
        ab_vals[2].set_color(A_COLOR)
        ab_vals[4].set_color(B_COLOR)
        ab_vals[6].set_color(B_COLOR)
        ab_vals.move_to(ORIGIN)
        self.play(Write(ab_vals), run_time=1.2)
        self.wait(1.5)

        # -------------------------------------------------------------
        # Lists of multiples of 5 and of 7
        # -------------------------------------------------------------
        # NARRATION: "What would their Least Common Multiple be? Let's take a look"
        self.wait(1)
        # Shrink "a = 5, b = 7" and tuck it near the top to make room for the lists.
        self.play(ab_vals.animate.scale(0.7).move_to(UP * 2.2), run_time=1)

        label5, nums5 = self.multiples_row(5, 35, 0.9, A_COLOR)    # 5, 10, ..., 35
        label7, nums7 = self.multiples_row(7, 35, -0.1, B_COLOR)   # 7, 14, ..., 35

        # Numbers appear one at a time so the viewer can "count along".
        self.play(Write(label5), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(n, shift=DOWN * 0.15) for n in nums5], lag_ratio=0.3), run_time=2.5)
        self.play(Write(label7), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(n, shift=DOWN * 0.15) for n in nums7], lag_ratio=0.3), run_time=2.2)
        self.wait(1)

        # -------------------------------------------------------------
        # The first overlap is 35
        # -------------------------------------------------------------
        # NARRATION: "The first overlap in the lists happen at 35, so that's the
        #             least common multiple"
        self.wait(1)
        n5_35, n7_35 = nums5[-1], nums7[-1]     # the two 35s (last number in each row)
        overlap_box = SurroundingRectangle(
            VGroup(n5_35, n7_35), color=LCM_COLOR, buff=0.18, corner_radius=0.1
        )
        self.play(
            Create(overlap_box),
            n5_35.animate.set_color(LCM_COLOR),
            n7_35.animate.set_color(LCM_COLOR),
            run_time=1,
        )
        self.wait(1.5)

        # [Show:] LCM(5,7) = 35
        # eq is built all at once so every piece already has its final position.
        # Pieces: [0] LCM(5,7)   [1] =   [2] 35   [3] =   [4] 5x7
        eq = MathTex(self.fn_tex("LCM", 5, 7), "=", "35", "=", r"5 \times 7").scale(1.3)
        eq[0].set_color(LCM_COLOR)
        eq[2].set_color(LCM_COLOR)
        eq[4][0].set_color(A_COLOR)     # the 5  (a)
        eq[4][1].set_color(TIMES_COLOR) # the times sign
        eq[4][2].set_color(B_COLOR)     # the 7  (b)
        eq.move_to(DOWN * 1.7)
        first_part = VGroup(eq[0], eq[1], eq[2])    # LCM(5,7) = 35
        second_part = VGroup(eq[3], eq[4])          # = 5x7

        self.play(Write(first_part), run_time=1.2)
        self.wait(1.5)

        # [Show:] LCM(5,7) = 35 = 5x7
        # NARRATION: "But 35 is ALSO 7 times 5!"
        # (Heads up: the equation now reads 5x7, so the narration may want to say
        #  "5 times 7" to match.)
        self.play(Write(second_part), run_time=1.2)
        self.play(Indicate(eq[4], color=TIMES_COLOR))
        self.wait(1)

        # [Show:] LCM(5,7) = 5x7
        # Drop the "= 35" in the middle. The remaining pieces glide together into
        # the shorter equation; target positions come from a throwaway copy.
        eq_short = MathTex(self.fn_tex("LCM", 5, 7), "=", r"5 \times 7").scale(1.3)
        eq_short.move_to(DOWN * 1.7)
        eq_final = VGroup(eq[0], eq[1], eq[4])      # the pieces that survive
        self.play(
            FadeOut(eq[2]),
            FadeOut(eq[3]),
            eq[0].animate.move_to(eq_short[0]),
            eq[1].animate.move_to(eq_short[1]),
            eq[4].animate.move_to(eq_short[2]),
            run_time=1.2,
        )
        self.wait(1)

        # =============================================================
        # SECTION 7: The 5-by-7 rectangle
        # =============================================================
        # NARRATION: "So for 7 and 5, our rectangle works! It really does visualize
        #             the Least Common Multiple for us!"
        # Clear the lists; slide the equation to the top; bring in the rectangle.
        self.play(
            FadeOut(VGroup(ab_vals, label5, nums5, label7, nums7, overlap_box)),
            eq_final.animate.move_to(UP * 1.9),
            run_time=1.2,
        )

        rect57 = self.make_rect(LCM_ROWS, LCM_COLS, LCM_UNIT, DOWN * 0.5)
        grid57 = self.make_gridlines(rect57, LCM_ROWS, LCM_COLS, LCM_UNIT)
        five_label = MathTex("5", color=A_COLOR).scale(1.1).next_to(rect57, LEFT, buff=0.25)
        seven_label = MathTex("7", color=B_COLOR).scale(1.1).next_to(rect57, DOWN, buff=0.25)

        self.play(Create(rect57), run_time=1.2)
        self.play(
            Create(grid57, lag_ratio=0.05),
            Write(five_label), Write(seven_label),
            run_time=1.5,
        )
        self.wait(3)

        # =============================================================
        # SECTION 8: "This only works because LCM(5,7) = 5x7"
        # =============================================================
        # NARRATION: "But this only worked because our Least Common Multiple was
        #             the same as our product"
        # Pieces: [0] "This only works because"  [1] LCM(  [2] 5  [3] ,  [4] 7
        #         [5] )  [6] =  [7] 5  [8] x  [9] 7
        only_works = MathTex(
            r"\text{This only works because }", r"\text{LCM}(", "5", ",", "7", ")",
            "=", "5", r"\times", "7"
        ).scale(1.1)
        for k in range(1, 6):
            only_works[k].set_color(LCM_COLOR)
        self.color_a_times_b(only_works[7], only_works[8], only_works[9])
        only_works.move_to(UP * 1.9)

        self.play(FadeTransform(eq_final, only_works), run_time=1.2)
        self.wait(4)

        # =============================================================
        # SECTION 9: "And that doesn't always happen."
        # =============================================================
        # NARRATION: "And that doesn't always happen."
        # The rectangle and "This only works because" go, and "LCM(5,7) = 5x7"
        # moves to where the next statement will sit. Then, piece by piece,
        # 5 -> a, 7 -> b and = -> !=, giving LCM(a,b) != a x b.
        # Pieces of both: [0] LCM( [1] 5/a [2] , [3] 7/b [4] ) [5] =/!=
        #                 [6] 5/a [7] x [8] 7/b
        def lcm_statement(first, second, relation):
            statement = MathTex(r"\text{LCM}(", first, ",", second, ")", relation,
                                first, r"\times", second).scale(1.6)
            for k in range(5):
                statement[k].set_color(LCM_COLOR)
            self.color_a_times_b(statement[6], statement[7], statement[8])
            return statement

        numbers_eq = lcm_statement("5", "7", "=").move_to(UP * NOT_EQUAL_Y)
        not_equal = lcm_statement("a", "b", r"\neq").move_to(UP * NOT_EQUAL_Y)

        self.play(
            FadeOut(VGroup(rect57, grid57, five_label, seven_label, only_works[0])),
            *[ReplacementTransform(only_works[k + 1], numbers_eq[k]) for k in range(9)],
            run_time=1.5,
        )
        self.wait(0.5)
        self.play(
            *[ReplacementTransform(numbers_eq[k], not_equal[k]) for k in range(9)],
            run_time=1.5,
        )
        self.wait(1)

        # NARRATION: (continues) "...doesn't always happen."
        # [Show:] This isn't always true...
        not_always = Tex("This isn't always true...").scale(1.1)
        not_always.next_to(not_equal, DOWN, buff=0.8)
        self.play(FadeIn(not_always, shift=UP * 0.2), run_time=1)
        self.wait(2)

        # =============================================================
        # SECTION 10: "When does LCM(a,b) = a x b?"
        # =============================================================
        # NARRATION: "You might be wondering... when is it true?"
        final_q = MathTex(
            r"\text{When does }", self.fn_tex("LCM", "a", "b"), "=", "a", r"\times", "b", "?"
        ).scale(1.4)
        final_q[1].set_color(LCM_COLOR)
        self.color_a_times_b(final_q[3], final_q[4], final_q[5])
        final_q.move_to(UP * FINAL_Q_Y)

        # [Show:] See if you can find a pattern!  (centered under the question,
        # a little smaller so the question stays the main line)
        pattern = Tex("See if you can find a pattern!").scale(1.1)
        pattern.next_to(final_q, DOWN, buff=PATTERN_BUFF)

        self.play(FadeOut(VGroup(not_equal, not_always)), run_time=0.8)
        self.play(Write(final_q), run_time=1.5)
        self.wait(2)

        # [Show:] LCM(a,b) <-?-> a x b
        # No transform: "When does", "=" and "?" fade away while LCM(a,b) and
        # a x b slide apart; then a double arrow grows between them with a
        # question mark above it.
        lcm_part = final_q[1]
        axb_part = VGroup(final_q[3], final_q[4], final_q[5])
        lcm_spot = lcm_part.copy()
        axb_spot = axb_part.copy()
        double_arrow = DoubleArrow(LEFT * QUESTION_ARROW_LENGTH / 2,
                                   RIGHT * QUESTION_ARROW_LENGTH / 2, buff=0,
                                   color=WHITE, stroke_width=5, tip_length=0.25)
        compare = VGroup(lcm_spot, double_arrow, axb_spot).arrange(RIGHT, buff=0.35)
        compare.move_to(UP * FINAL_Q_Y)
        question_mark = MathTex("?").scale(1.4).next_to(double_arrow, UP, buff=0.15)

        self.play(
            FadeOut(final_q[0]), FadeOut(final_q[2]), FadeOut(final_q[6]),
            lcm_part.animate.move_to(lcm_spot),
            axb_part.animate.move_to(axb_spot),
            run_time=1.2,
        )
        self.play(GrowFromCenter(double_arrow), run_time=0.8)
        self.play(FadeIn(question_mark, shift=DOWN * 0.15), run_time=0.6)
        self.wait(1.5)

        pattern.next_to(VGroup(compare, question_mark), DOWN, buff=PATTERN_BUFF)
        self.play(FadeIn(pattern, shift=UP * 0.2), run_time=1)
        self.wait(3)    # hold on the question as the video ends

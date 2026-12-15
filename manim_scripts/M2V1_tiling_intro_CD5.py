"""
Module 2: Making Connections
Part 1: Tiles and Rectangles
Intro video (everything BEFORE the Square Tile Game page)

Render (Manim Community Edition):
    manim -pql module2_part1_intro_CD5.py Module2Part1Intro   (quick preview)
    manim -pqh module2_part1_intro_CD5.py Module2Part1Intro   (final quality)

Sequence:
    1. "Recap of Module 1:" / "f is a factor of M" <-> "M is a multiple of f"
       (left-aligned, on one line), which becomes
       "Common Factors <-?-> Common Multiples"
    2. "Common Multiples of a and b: ..., ?, ..." -> "..., a x b, ..."
    3. "a x b" over "a multiplied by b"; the a and b trade places in both,
       giving "b x a" / "b multiplied by a"
    4. The 8-by-12 rectangle: 8 green rows with "8 x 12" (bottom left), then
       12 blue columns with "12 x 8" (bottom right). They move inward to
       form "8 x 12 = Area = 12 x 8"; Area becomes 96; the line is crossed
       out with a red X, becomes "Instead of thinking about the area...",
       then "Try to find the BIGGEST square tile that can cover this
       rectangle" (BIGGEST square tile in reddish-orange).

Colors (shared across Module 2): factors yellow, multiples pink,
a blue, b bluish green, times signs and "multiplied by" cyan.

Timing: each narration line is marked with a "# NARRATION:" comment and
followed by a self.wait(...) placeholder. Adjust the wait() values (or the
run_time of the animations) once the script audio is recorded.
"""

from manim import *

# --------------------------------------------------------------------------
# COLOR-BLIND FRIENDLY PALETTE (shared by every video and the website)
#   a #6FA8FF blue | b #009E73 bluish green | times / "groups of" #29EAFF cyan
#   factors #F2E15C yellow | GCF and tiles #FF7F0E orange
#   multiples #FFAABB pink | LCM #9D4EDD violet | red X #E6194B | check #66FFB2
# --------------------------------------------------------------------------
# ---- Palette (3b1b-style: black background, bright accents) ---------------
A_COLOR = "#6FA8FF"       # side "a" / height
B_COLOR = "#009E73"      # side "b" / base
TIMES_COLOR = "#29EAFF"  # cyan: times signs and "multiplied by"
FACTOR_COLOR = "#F2E15C"  # f, "factor", "Common Factors"
MULTIPLE_COLOR = "#FFAABB"  # M, "multiple", "Common Multiples": pink
RECT_FILL = BLUE_E
AREA_COLOR = MULTIPLE_COLOR  # "Area" and 96 (the product) are purple
TILE_COLOR = "#FF7F0E"  # orange: the square tile / GCF (as in Part 2)
CROSS_COLOR = "#E6194B"  # the X (crimson, clearly redder than the orange tile)
CROSS_EXTRA_HEIGHT = 0.7  # how much taller than the crossed-out line the X is

# ---- Rectangle geometry ---------------------------------------------------
UNIT = 0.4              # screen length of one grid unit
ROWS, COLS = 8, 12      # a = 8 (height), b = 12 (base)

# ---- Layout ---------------------------------------------------------------
MAX_LINE_WIDTH = 12.8   # keep lines inside the 14.2-unit-wide frame
STATEMENT_Y = 0.2       # "f is a factor of M" <-> ... / Common Factors <-?-> ...
RECAP_BUFF = 0.5        # gap between "Recap of Module 1:" and that line
PRODUCT_Y = -0.3        # "a x b"
WORDS_Y = -1.5          # "a multiplied by b"

# ---- The a/b swap ---------------------------------------------------------
# Each letter rises (or dips) to its own lane while it crosses: in the
# equation both lanes are ABOVE it, in the sentence both are BELOW it.
# (left letter's lane, right letter's lane), as heights from the line.
EQUATION_LANES = (1.25, 0.62)
WORDS_LANES = (-1.4, -0.8)
SWAP_TIME = 1.6

# ---- The 8-by-12 rectangle section ----------------------------------------
STRIP_INSET = 0.05      # row/column strips sit this far inside the grid lines
BOTTOM_TEXT_Y = -3.2    # the expressions, equation and question at the bottom
EXPR_X = 3.6            # "8 x 12" starts this far left, "12 x 8" this far right
EXPR_SCALE = 1.2
QUESTION_SCALE = 0.95


class Module2Part1Intro(Scene):
    def construct(self):
        self.camera.background_color = BLACK

        # ------------------------------------------------------------------
        # [ShowTitle:] Tiling Rectangles
        # ------------------------------------------------------------------
        title = Text("Tiling Rectangles", weight=BOLD).scale(0.9)
        title.to_edge(UP, buff=0.4)
        underline = Line(LEFT, RIGHT).set_width(title.width + 0.6)
        underline.next_to(title, DOWN, buff=0.15).set_stroke(GREY_B, 2)

        # NARRATION: "In Module 1, we learned about factors and multiples..."
        self.play(Write(title), Create(underline))
        self.wait(3)   # rest of "In Module 1, we learned about factors and multiples."

        # ------------------------------------------------------------------
        # [Show:] Recap of Module 1:
        #         "f is a factor of M" <-> "M is a multiple of f"   (one line)
        # Both lines are left-aligned. Factor-related pieces are yellow,
        # multiple-related ones purple.
        # ------------------------------------------------------------------
        recap = Tex("Recap of Module 1:").scale(1.0)

        factor_stmt = MathTex(
            r"\text{``}", "f", r"\text{ is a }", r"\text{factor}", r"\text{ of }",
            "M", r"\text{''}"
        )
        multiple_stmt = MathTex(
            r"\text{``}", "M", r"\text{ is a }", r"\text{multiple}", r"\text{ of }",
            "f", r"\text{''}"
        )
        for stmt, first, word, last in ((factor_stmt, FACTOR_COLOR, FACTOR_COLOR, MULTIPLE_COLOR),
                                        (multiple_stmt, MULTIPLE_COLOR, MULTIPLE_COLOR, FACTOR_COLOR)):
            stmt[1].set_color(first)
            stmt[3].set_color(word)
            stmt[5].set_color(last)
        arrow = DoubleArrow(LEFT * 0.55, RIGHT * 0.55, buff=0, color=WHITE,
                            stroke_width=5, max_tip_length_to_length_ratio=0.3)
        connection = VGroup(factor_stmt, arrow, multiple_stmt).arrange(RIGHT, buff=0.35)
        if connection.width > MAX_LINE_WIDTH:
            connection.scale_to_fit_width(MAX_LINE_WIDTH)
        connection.move_to(UP * STATEMENT_Y)
        recap.next_to(connection, UP, buff=RECAP_BUFF, aligned_edge=LEFT)

        # NARRATION: "In Module 1, we learned about factors and multiples..."
        self.play(Write(recap), run_time=1.2)
        self.wait(1)

        # NARRATION: "We also learned that factors and multiples are connected."
        self.play(FadeIn(factor_stmt, shift=UP * 0.2))
        self.play(GrowFromCenter(arrow))
        self.play(FadeIn(multiple_stmt, shift=UP * 0.2))
        self.wait(2.5)   # finish "...factors and multiples are connected."

        # ------------------------------------------------------------------
        # [Show:] Common Factors <-?-> Common Multiples
        # Each statement transforms into its phrase, the arrow stretches, and
        # a question mark appears above it. The recap heading goes.
        # ------------------------------------------------------------------
        common_factors = Tex("Common Factors", color=FACTOR_COLOR).scale(1.2)
        common_multiples = Tex("Common Multiples", color=MULTIPLE_COLOR).scale(1.2)
        long_arrow = DoubleArrow(LEFT * 1.0, RIGHT * 1.0, buff=0, color=WHITE,
                                 stroke_width=5, max_tip_length_to_length_ratio=0.2)
        commons = VGroup(common_factors, long_arrow, common_multiples).arrange(RIGHT, buff=0.4)
        commons.move_to(UP * STATEMENT_Y)
        question_mark = MathTex("?").scale(1.2).next_to(long_arrow, UP, buff=0.15)

        # NARRATION: "In Module 2, we are going to learn about the connections
        #             between common factors and common multiples."
        self.play(
            FadeOut(recap),
            ReplacementTransform(factor_stmt, common_factors),
            ReplacementTransform(arrow, long_arrow),
            ReplacementTransform(multiple_stmt, common_multiples),
            run_time=1.5,
        )
        self.play(FadeIn(question_mark, shift=DOWN * 0.15), run_time=0.6)
        self.wait(6)     # ~22-word sentence about Module 2

        self.play(FadeOut(VGroup(commons, question_mark), shift=DOWN * 0.3))
        self.wait(1)

        # ------------------------------------------------------------------
        # [Show:] Common Multiples of a and b: ...?
        # ------------------------------------------------------------------
        cm_label = Tex("Common Multiples", " of ", "$a$", " and ", "$b$", ":")
        cm_label.scale(1.0)
        cm_label[0].set_color(MULTIPLE_COLOR)
        cm_label[2].set_color(A_COLOR)
        cm_label[4].set_color(B_COLOR)

        cm_unknown = MathTex(r"\dots,\ ?\ ,\dots").scale(1.1)
        cm_line = VGroup(cm_label, cm_unknown).arrange(RIGHT, buff=0.35)
        cm_line.move_to(UP * 1.8)

        # NARRATION: "Let's start with an observation about common multiples.
        #             If we have 2 numbers a and b. Without knowing a and b,
        #             we can't really tell what all of their common multiples will be."
        self.play(Write(cm_label))
        self.wait(3)     # "Let's start with an observation... If we have 2 numbers a and b."
        self.play(FadeIn(cm_unknown, shift=LEFT * 0.2))
        self.wait(6)     # "Without knowing a and b, we can't really tell..."

        # [Show:] Common Multiples of a and b: ..., a x b, ...
        cm_known = MathTex(r"\dots,\ ", "a", r"\times", "b", r",\ \dots").scale(1.1)
        self.color_a_times_b(cm_known[1], cm_known[2], cm_known[3])
        cm_known.move_to(cm_unknown, aligned_edge=LEFT)

        # NARRATION: "That said, we DO know that a times b MUST be one of them."
        self.play(FadeTransform(cm_unknown, cm_known))
        self.play(Indicate(VGroup(cm_known[1], cm_known[2], cm_known[3]),
                           color=TIMES_COLOR, scale_factor=1.4))
        self.wait(3.5)   # finish "...a times b MUST be one of them."

        # ------------------------------------------------------------------
        # "a x b" / "a multiplied by b"  ->  "b x a" / "b multiplied by a"
        # Instead of two equations, the a and the b trade places. In the
        # equation they travel OVER it, and in the sentence UNDER it, each
        # letter in its own lane, so nothing ever overlaps.
        # ------------------------------------------------------------------
        product = MathTex("a", r"\times", "b").scale(1.4)
        self.color_a_times_b(product[0], product[1], product[2])
        product.move_to(UP * PRODUCT_Y)

        words = Tex("$a$", "multiplied by", "$b$", arg_separator=r"\ ").scale(1.1)
        self.color_a_times_b(words[0], words[1], words[2])
        words.move_to(UP * WORDS_Y)

        # NARRATION: "This is because we can think of ab as a being multiplied by b,"
        self.play(
            TransformFromCopy(VGroup(cm_known[1], cm_known[2], cm_known[3]), product),
            run_time=1.2,
        )
        self.play(Write(words), run_time=1.2)
        self.wait(3)     # finish "...a being multiplied by b,"

        # NARRATION: "but we can also think of it as b being multiplied by a."
        self.play(
            *self.swap_letters(product[0], product[1], product[2],
                               lane_left=EQUATION_LANES[0], lane_right=EQUATION_LANES[1]),
            *self.swap_letters(words[0], words[1], words[2],
                               lane_left=WORDS_LANES[0], lane_right=WORDS_LANES[1]),
            run_time=SWAP_TIME,
        )
        self.wait(3)     # finish "...b being multiplied by a."

        # Clear everything except the title
        self.play(
            FadeOut(VGroup(cm_label, cm_known, product, words), shift=DOWN * 0.3)
        )
        self.wait(1)

        # ------------------------------------------------------------------
        # [Show:] Rectangle with height a and base b (8:12 ratio)
        # ------------------------------------------------------------------
        rect = Rectangle(
            width=COLS * UNIT, height=ROWS * UNIT,
            stroke_color=WHITE, stroke_width=4,
            fill_color=RECT_FILL, fill_opacity=0.35,
        )
        rect.move_to(UP * 0.25)

        a_label = MathTex("a", color=A_COLOR).scale(1.2).next_to(rect, LEFT, buff=0.3)
        b_label = MathTex("b", color=B_COLOR).scale(1.2).next_to(rect, DOWN, buff=0.3)

        # NARRATION: "A great way to think about multiplication is by looking at rectangles."
        self.play(Create(rect))
        self.play(Write(a_label), Write(b_label))
        self.wait(2.5)   # finish "...by looking at rectangles."

        # ------------------------------------------------------------------
        # [Show:] Same rectangle, labels replaced with 8 and 12, gridlines added
        # ------------------------------------------------------------------
        eight_label = MathTex("8", color=A_COLOR).scale(1.2).next_to(rect, LEFT, buff=0.3)
        twelve_label = MathTex("12", color=B_COLOR).scale(1.2).next_to(rect, DOWN, buff=0.3)

        gridlines = self.make_gridlines(rect)

        # NARRATION: "Let's say a = 8 and b = 12"
        self.play(
            ReplacementTransform(a_label, eight_label),
            ReplacementTransform(b_label, twelve_label),
        )
        self.play(Create(gridlines, lag_ratio=0.05, run_time=2))
        self.wait(2)

        # ------------------------------------------------------------------
        # [Show:] 8 green rows (each 12 long) with "8 x 12" at the bottom left,
        #         then 12 blue columns (each 8 tall) with "12 x 8" at the
        #         bottom right
        # ------------------------------------------------------------------
        rows = self.make_strips(rect, along_rows=True, color=B_COLOR)
        rows_expr = self.times_expr("8", "12", A_COLOR, B_COLOR)
        rows_expr.move_to([-EXPR_X, BOTTOM_TEXT_Y, 0])
        self.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.15),
                  Write(rows_expr), run_time=2)
        self.wait(2.5)

        cols = self.make_strips(rect, along_rows=False, color=A_COLOR)
        cols_expr = self.times_expr("12", "8", B_COLOR, A_COLOR)
        cols_expr.move_to([EXPR_X, BOTTOM_TEXT_Y, 0])
        self.play(FadeOut(rows),
                  LaggedStart(*[FadeIn(c) for c in cols], lag_ratio=0.1),
                  Write(cols_expr), run_time=2)
        self.wait(2.5)
        self.play(FadeOut(cols), run_time=0.8)

        # ------------------------------------------------------------------
        # [Show:] 8 x 12 = Area = 12 x 8   (the two expressions move inward;
        #         "Area" is purple), then Area -> 96
        # Pieces: [0] 8 [1] x [2] 12 [3] = [4] Area [5] = [6] 12 [7] x [8] 8
        # ------------------------------------------------------------------
        def triple(middle):
            eq = MathTex("8", r"\times", "12", "=", middle, "=", "12", r"\times", "8")
            eq.scale(EXPR_SCALE)
            self.color_a_times_b(eq[0], eq[1], eq[2])
            self.color_a_times_b(eq[8], eq[7], eq[6])
            eq[4].set_color(AREA_COLOR)
            return eq.move_to([0, BOTTOM_TEXT_Y, 0])

        area_eq = triple(r"\text{Area}")
        self.play(
            *[ReplacementTransform(rows_expr[k], area_eq[k]) for k in range(3)],
            *[ReplacementTransform(cols_expr[k], area_eq[6 + k]) for k in range(3)],
            run_time=1.2,
        )
        self.play(Write(VGroup(area_eq[3], area_eq[4], area_eq[5])), run_time=1)
        self.wait(2)

        # Area -> 96 (the rest of the line closes up around it)
        number_eq = triple("96")
        self.play(*[ReplacementTransform(area_eq[k], number_eq[k]) for k in range(9)],
                  run_time=1.2)
        self.wait(1.5)

        # ------------------------------------------------------------------
        # The whole line is crossed out with a red X
        # ------------------------------------------------------------------
        # (The X spans a box a bit taller than the line, so it reads as an X
        # rather than two nearly flat strokes.)
        cross_box = Rectangle(width=number_eq.width + 0.4,
                              height=number_eq.height + CROSS_EXTRA_HEIGHT)
        cross_box.move_to(number_eq)
        cross = Cross(cross_box, stroke_color=CROSS_COLOR, stroke_width=8)
        self.play(Create(cross), run_time=0.8)
        self.wait(1.5)

        # ------------------------------------------------------------------
        # -> "Instead of thinking about the area..."
        # -> "Try to find the BIGGEST square tile that can cover this rectangle"
        # ------------------------------------------------------------------
        instead = Tex("Instead of thinking about the ", "area", "...").scale(QUESTION_SCALE)
        instead[1].set_color(AREA_COLOR)
        instead.move_to([0, BOTTOM_TEXT_Y, 0])

        question = Tex(
            "Try to find the ", "BIGGEST square tile",
            " that can cover this rectangle"
        ).scale(QUESTION_SCALE)
        question[1].set_color(TILE_COLOR)
        if question.width > MAX_LINE_WIDTH:
            question.scale_to_fit_width(MAX_LINE_WIDTH)
        question.move_to([0, BOTTOM_TEXT_Y, 0])

        # NARRATION: "Instead of thinking about the area..."
        self.play(ReplacementTransform(VGroup(number_eq, cross), instead), run_time=1.2)
        self.wait(2.5)

        # NARRATION: "...try to imagine covering it FULLY and EVENLY with square
        #             tiles. What's the biggest square tile we can cover it with?"
        self.play(ReplacementTransform(instead, question), run_time=1.2)
        self.play(Indicate(question[1], color=TILE_COLOR, scale_factor=1.1))
        self.wait(4)

    # ----------------------------------------------------------------------
    def color_a_times_b(self, a_part, middle, b_part):
        """a blue, the times sign (or "multiplied by") blue-green, b green."""
        a_part.set_color(A_COLOR)
        middle.set_color(TIMES_COLOR)
        b_part.set_color(B_COLOR)

    def swap_letters(self, left, middle, right, lane_left, lane_right):
        """
        Animations that make `left` and `right` trade places around `middle`
        (which stays put). Each letter keeps its gap to `middle` and sits on
        the same baseline as before. While crossing, a letter follows a
        smooth hump to its lane (a height above or below the line), so the
        two letters pass each other at different heights.
        """
        gap_left = middle.get_left()[0] - left.get_right()[0]
        gap_right = right.get_left()[0] - middle.get_right()[0]
        baseline = min(left.get_bottom()[1], right.get_bottom()[1])

        # right letter -> left side, left letter -> right side
        right_end = np.array([
            middle.get_left()[0] - gap_left - right.width / 2,
            baseline + right.height / 2, 0])
        left_end = np.array([
            middle.get_right()[0] + gap_right + left.width / 2,
            baseline + left.height / 2, 0])

        def hump(mob, end, lane):
            start = mob.get_center().copy()

            def update(m, alpha):
                t = smooth(alpha)
                m.move_to(start + (end - start) * t
                          + UP * lane * np.sin(PI * alpha))
            return UpdateFromAlphaFunc(mob, update)

        return [hump(left, left_end, lane_left), hump(right, right_end, lane_right)]

    def make_strips(self, rect, along_rows, color):
        """
        One strip per row (along_rows=True) or per column of the 8-by-12
        rectangle, inset a little so neighbouring strips stay apart.
        """
        strips = VGroup()
        left, top = rect.get_left()[0], rect.get_top()[1]
        for i in range(ROWS if along_rows else COLS):
            if along_rows:
                width, height = COLS * UNIT, UNIT
                center = [left + width / 2, top - (i + 0.5) * UNIT, 0]
            else:
                width, height = UNIT, ROWS * UNIT
                center = [left + (i + 0.5) * UNIT, top - height / 2, 0]
            strips.add(RoundedRectangle(
                width=width - 2 * STRIP_INSET, height=height - 2 * STRIP_INSET,
                corner_radius=0.05, stroke_color=color, stroke_width=2.5,
                fill_color=color, fill_opacity=0.4,
            ).move_to(center))
        return strips

    def times_expr(self, first, second, first_color, second_color):
        """ "8 x 12" with the numbers in their colors and a blue-green x."""
        expr = MathTex(first, r"\times", second).scale(EXPR_SCALE)
        expr[0].set_color(first_color)
        expr[1].set_color(TIMES_COLOR)
        expr[2].set_color(second_color)
        return expr

    def make_gridlines(self, rect):
        """Thin gridlines every 1 unit inside the rectangle (8 x 12)."""
        left, right = rect.get_left()[0], rect.get_right()[0]
        bottom, top = rect.get_bottom()[1], rect.get_top()[1]

        lines = VGroup()
        for i in range(1, COLS):
            x = left + i * UNIT
            lines.add(Line([x, bottom, 0], [x, top, 0]))
        for j in range(1, ROWS):
            y = bottom + j * UNIT
            lines.add(Line([left, y, 0], [right, y, 0]))
        lines.set_stroke(WHITE, width=1, opacity=0.45)
        return lines

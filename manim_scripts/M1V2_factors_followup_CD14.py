"""
Hopping Game follow-up: Manim Community Edition script.

Render with:
    python -m manim -pql factors_followup_CD14.py FactorsFollowUp      (quick preview)
    python -m manim -pqh factors_followup_CD14.py FactorsFollowUp      (high quality)

Notes
-----
* Only the text shown in the lesson description appears on screen.
  Everything else is narrated, so each section ends with a `self.wait(...)`
  to leave room for the voice-over. Adjust the WAIT_* constants below to
  match the pace of your narration.
* Tex()/MathTex() are used for ALL text so the font matches the later
  videos. This requires a working LaTeX install.

Structure
---------
  0. A "Factors" title stays at the top of the screen for the whole video
  1. "1, 2, 3, 6"  ->  "Factors of 6: 1, 2, 3, 6". Above it (same size, two
     left-aligned lines), "These are all of the numbers that can multiply to
     6..." turns into "...that go evenly into 6..."; both clear together
     before the number line.
  2. One number line (0 to 6). "Skip-counting -> x /" is shown, then erased.
     Four hop demos follow (1, 2, 3, 6). Each one:
       a. "Skips of h" appears and fades out during the first hop. After each
          hop, "k skips of h gives us k*h" and "k x h = k*h" are shown, and the
          number line label the dot landed on turns purple (it turns white
          again when the next hop starts)
       b. each piece of the number line takes the color of its hop, the
          arcs disappear, and the pieces jump apart one after the other
          (each hop count travels with its piece)
       c. the division equation is written; its middle number (the number
          of hops) has the color of the last hop count below the line
       d. the pieces jump back together and the demo is cleared
  3. Screen clears, then two pairs of related division facts
     (6 / 1 = 6 with 6 / 6 = 1, and 6 / 2 = 3 with 6 / 3 = 2). Each pair is
     rewritten as one multiplication statement, and a remark says that most
     factors come in pairs.
  4. The division facts are erased and "Factors of 6: 1, 2, 3, 6" appears
     at the top. Each multiplication statement in turn is enlarged and
     centered while an arrowed arc links its two factors in the list
     (1 <-> 6, then 2 <-> 3); then it returns to normal size and the arc
     is erased.
  5. Everything but the remark is erased; "Most factors come in pairs!"
     moves to the top, "Most" is underlined, and the remark becomes
     "Except when the number is a square!"
  6. Square numbers 4, 9, 16: "Factors of n: ..." on the left. Working
     inward from the first and last factors, each pair (a, b) is shown as
     a purple rectangle of a rows and b columns that quickly turns into one
     of b rows and a columns, with "a x b = n" and "b x a = n" below the
     list and arrows from their factors up to the list. The last pair is the square root with
     itself: the rectangle becomes a square, the root is highlighted
     orange in the list, and both copies of it in "r x r = n" point to it.
  7. "See if you can find some more factors!" appears at the bottom.

Color coding
------------
* Product (the number being made or divided up): pink (so are the
  rectangles in Part 6). On the number line it is also drawn larger.
* Factor / hop length: yellow (orange for a square root, in Part 6)
* Number of hops: the color of that hop on the number line (blue / cyan)

Every division is written as   6 / h  =  quotient  =  6 over h
with the quotient in the middle. The 6s are pink; the divisor h and the
denominator h are yellow. In the hop demos the quotient takes the color of
the last hop count; elsewhere it is white.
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
WAIT_AFTER_TITLE = 1.0         # brief pause after the title appears
WAIT_AFTER_NUMBERS = 4.0       # "You should have found four numbers that
                               #  worked: 1, 2, 3, and 6. These are called
                               #  the FACTORS of 6!"
WAIT_AFTER_FACTORS_OF_6 = 1.5  # "Factors of 6: ..." shown, before the line below
WAIT_AFTER_MULTIPLY_TEXT = 3.5 # "These are all of the numbers that can
                               #  multiply to 6..."
WAIT_AFTER_EVENLY_TEXT = 4.0   # "...that go evenly into 6..." (these three
                               #  waits replace the old single 9-second wait)
WAIT_AFTER_NUMBER_LINE = 1.0   # beat after the number line is drawn
WAIT_AFTER_SKIP_TEXT = 5.0     # "Skip-counting -> x /" (same total time on
                               #  screen as the old, longer sentence)
WAIT_AFTER_HOPS_LABEL = 1.5    # after "Skips of h" appears, before hopping
WAIT_BEFORE_HOPS = 2.5         # "A length of 2 divided it into 3 equal hops,"
WAIT_BETWEEN_HOPS = 0.2        # small beat between consecutive hops
WAIT_ON_HOP_STATEMENT = 1.0    # after each hop's "k skips of h gives us ..."
WAIT_AFTER_HOPS = 0.6          # after the last hop, before the line is colored
WAIT_AFTER_SEGMENT_COLOR = 1.0 # after the number line pieces are colored
WAIT_AFTER_BREAK = 0.8         # line broken, before the equation appears
WAIT_AFTER_EQUATION = 2.5      # let the equation sink in (line still broken)
WAIT_BETWEEN_FACTS = 1.5       # between the two division facts of a pair
WAIT_AFTER_FACTS = 3.0         # after both facts of a pair are on screen
WAIT_AFTER_MULTIPLICATION = 3.0  # after a pair is rewritten as multiplication
WAIT_AFTER_REMARK = 5.0        # "Most factors come in pairs!"
WAIT_AFTER_FACTOR_LIST = 2.0   # beat once "Factors of 6: ..." is shown
WAIT_ON_PAIR_ARC = 3.0         # while the arc links a pair of factors
WAIT_BETWEEN_PAIRS = 1.0       # beat between the 1x6 and 2x3 emphasis
WAIT_BEFORE_UNDERLINE = 1.0    # remark at the top, before "Most" is underlined
WAIT_AFTER_UNDERLINE = 3.0     # "Most" underlined
WAIT_AFTER_SQUARE_REMARK = 3.0 # "Except when the number is a square!"
WAIT_AFTER_LIST = 1.0          # "Factors of n: ..." shown
WAIT_ON_RECT = 2.0             # "a x b = n" with its arrows
WAIT_AFTER_SWITCH = 2.0        # "b x a = n" with its arrows
WAIT_ON_SQUARE = 3.0           # "r x r = n", both arrows on the square root
WAIT_AT_END = 4.0              # hold the final frame ("See if you can find
                               #  some more factors!")

# --------------------------------------------------------------------------
# Style constants
# --------------------------------------------------------------------------
TITLE_FONT_SIZE = 64           # same size/weight as the first video's title
NUMBERS_FONT_SIZE = 72         # big "1, 2, 3, 6"
BODY_FONT_SIZE = 36            # base size for the closing remarks
MEANING_TEXT_FONT_SIZE = NUMBERS_FONT_SIZE  # same size as "Factors of 6: ..."
MEANING_TEXT_TOP_Y = 2.15      # top of the text, just under the title
MEANING_LINE_BUFF = 0.35       # gap between its two lines
EQUATION_FONT_SIZE = 60        # "6 / 2 = 3"
MAX_TEXT_WIDTH = 12.5          # keep text inside the 14.2-unit-wide frame

# The title occupies roughly y = 2.6 to 3.5, so all content below is placed
# lower in the frame (frame spans y = -4 to 4) to keep clear of it.
NUMBER_LINE_Y = -1.3           # vertical position of the number line
EQUATION_Y = 1.5               # vertical position of the equation
CONTENT_CENTER_Y = -0.4        # vertical center for the text-only scenes
ARC_HEIGHT = 1.0               # how tall each hop arc is
COUNT_FONT_SIZE = 44           # size of the hop-count numbers (1, 2, 3, ...)
COUNT_LABEL_BUFF = 0.9         # gap between the number line and the hop counts;
                               # large enough to sit below the 0-6 tick labels
HOP_COLORS = ["#6FA8FF", "#29EAFF"]  # hops alternate blue / cyan so each one is distinct
HOPPER_COLOR = "#F2E15C"         # the little dot that does the hopping
FACTOR_COLOR = "#F2E15C"         # highlight color for the factors
PRODUCT_COLOR = "#FFAABB"      # the product (a multiple), wherever it appears: pink
PRODUCT_SCALE = 1.0            # size of purple numbers in statements (1 = normal)
TICK_PRODUCT_SCALE = 1.5       # a number line label grows this much while purple
HIGHLIGHT_LISTED_FACTORS = True  # True: the numbers in "Factors of n: ..."
                               # and the factors in "1 x 6 = 6" / "2 x 3 = 6"
                               # are yellow. False: they are white, so yellow
                               # only appears on divisors / denominators
                               # (and the "1" in "Skips of 1").
SKIP_TEXT_FONT_SIZE = 56       # "Skip-counting -> x /"
HOPS_LABEL_FONT_SIZE = 56      # "Skips of 1"

# During the hops (Part 2)
HOP_SENTENCE_FONT_SIZE = 48    # "2 skips of 2 gives us 4"
HOP_SENTENCE_Y = 1.6
HOP_MULT_FONT_SIZE = 56        # "2 x 2 = 4"
HOP_MULT_Y = 0.6               # stays clear of the tops of the hop arcs

# Breaking the number line into pieces (Part 2)
SEGMENT_STROKE_WIDTH = 6       # thickness of the colored number line pieces
BREAK_GAP = 0.35               # gap opened between neighbouring pieces
JUMP_HEIGHT = 0.6              # how high each piece jumps
JUMP_TIME = 0.6                # duration of one piece's jump
JUMP_LAG = 0.5                 # 0 = all jump together, 1 = strictly one by one

# Factor-pairs scene (Part 3): two columns, one pair of facts per column
PAIR_FONT_SIZE = 40            # the division facts and multiplication
PAIR_XS = [-3.5, 3.5]          # x-position of the left and right columns
PAIR_TOP_Y = 1.1               # first division fact of each pair
PAIR_BOTTOM_Y = -0.25          # second division fact of each pair
MULT_Y = -2.0                  # the multiplication statement
REMARK_Y = -3.2                # "Most factors come in pairs!"

# After the division facts are erased, things move to these spots:
FACTOR_LIST_FONT_SIZE = 56     # "Factors of 6: 1, 2, 3, 6"
FACTOR_LIST_Y = 1.4            # the list sits at the top
MULT_FINAL_Y = -1.2            # the multiplication statements move up here
REMARK_FINAL_Y = -2.4          # "Most factors come in pairs!" moves up here
CHALLENGE_Y = -3.4             # "See if you can find some more factors!"

# Emphasis on each multiplication statement
EMPHASIS_SCALE = 1.6           # how much the statement is enlarged (it also
                               # moves to the center of the screen)
PAIR_ARC_COLOR = FACTOR_COLOR  # the arrowed arc linking a pair in the list
PAIR_ARC_HEIGHT = 0.55         # how high the arc rises above the numbers
PAIR_ARC_GAP = 0.12            # gap between the arc's ends and the digits

# Square numbers (Parts 5 and 6)
REMARK_TOP_Y = 1.9             # the remark moves up here, under the title
SQUARE_NUMBERS = [4, 9, 16]
SQUARE_LIST_FONT_SIZE = 48     # "Factors of 16:" / "1, 2, 4, 8, 16"
SQUARE_LIST_LINE_BUFF = 0.35   # gap between the two lines of the list
SQUARE_LIST_X = -3.4           # center of the left half
SQUARE_LIST_Y = 0.6            # vertical center of the two-line list
SQUARE_LIST_MAX_WIDTH = 6.0    # the list never crosses into the right half
STATEMENT_FONT_SIZE = 44       # "1 x 16 = 16" under the list
STATEMENT_Y = -2.0
STATEMENT_SLOT_DX = 1.5        # "a x b" sits left of center, "b x a" right
LIST_ARROWS_STRAIGHT = True    # False: rounded arrows instead
LIST_ARROW_BEND = 0.6          # curvature (radians) if the arrows are rounded
LIST_ARROW_GAP = 0.12          # gap between an arrow's ends and the digits
SQUARE_X = 3.4                 # center of the rectangles (right half)
SQUARE_CENTER_Y = -0.6
RECT_MAX_SIDE = 3.2            # long side of every rectangle
RECT_SWITCH_TIME = 0.6         # the a-by-b -> b-by-a turn
SQUARE_SIZE = 2.8              # drawn size of every square
SQUARE_FILL_COLOR = PRODUCT_COLOR  # rectangles are purple, like the products
SQUARE_FILL_OPACITY = 0.45
CELL_STROKE_WIDTH = 2          # grid lines inside rectangles and squares
SIDE_LABEL_FONT_SIZE = 44      # the side-length numbers
SIDE_LABEL_BUFF = 0.25         # gap between a side and its label
SIDE_COLOR = "#FF7F0E"           # the square root (on the square and in the list)
BOX_BUFF = 0.1                 # padding of the box around it in the list
BOX_ROOM = 0.12                # the rest of the list slides this far aside
                               # when the box appears, so it clears the commas


def fit_width(mobject, max_width=MAX_TEXT_WIDTH):
    """Shrink a mobject (only if needed) so it never runs off screen."""
    if mobject.width > max_width:
        mobject.scale_to_fit_width(max_width)
    return mobject


def listed_color():
    """Color for factors in lists / multiplication statements."""
    return FACTOR_COLOR if HIGHLIGHT_LISTED_FACTORS else WHITE


def division_statement(divisor, font_size, total=6, quotient_color=WHITE):
    """
    Build   total / divisor  =  quotient  =  total over divisor
    Pieces: [0] total, [1] division sign, [2] divisor, [3] "=",
            [4] quotient, [5] "=", [6] the fraction.
    The total and the numerator are purple (the product), the divisor and
    the denominator are yellow, and the quotient has `quotient_color`.
    """
    quotient = total // divisor
    statement = MathTex(
        str(total), r"\div", str(divisor), "=", str(quotient), "=",
        rf"\dfrac{{{total}}}{{{divisor}}}",
        font_size=font_size,
    )
    enlarge_product(statement[0], about_edge=DR)
    statement[2].set_color(FACTOR_COLOR)
    statement[4].set_color(quotient_color)
    # The fraction is numerator, bar and denominator: the denominator is
    # whichever piece sits lowest, the numerator whichever sits highest.
    glyphs_by_height = sorted(statement[6], key=lambda glyph: glyph.get_center()[1])
    glyphs_by_height[0].set_color(FACTOR_COLOR)
    enlarge_product(glyphs_by_height[-1], about_edge=DOWN)  # grows upward
    return statement


def enlarge_product(piece, about_edge=DL):
    """
    Color a number purple and draw it PRODUCT_SCALE times larger (1 keeps
    it at normal size). Scaling about a bottom corner keeps it on the
    baseline: use DL for a number at the end of a line (it grows rightward),
    DR for one at the start.
    """
    piece.set_color(PRODUCT_COLOR)
    if PRODUCT_SCALE != 1:
        piece.scale(PRODUCT_SCALE, about_edge=about_edge)
    return piece


def place_by_quotient(statement, x, y):
    """Position a division statement so its QUOTIENT is centered at x."""
    statement.move_to([x, y, 0])
    statement.shift(RIGHT * (x - statement[4].get_center()[0]))
    return statement


def jump(mobject, shift):
    """
    Animation: the mobject hops along a little parabola and lands `shift`
    away from where it started.
    """
    start = mobject.get_center().copy()
    shift = np.array(shift, dtype=float)

    def update(mob, alpha):
        rise = UP * JUMP_HEIGHT * 4 * alpha * (1 - alpha)
        mob.move_to(start + shift * smooth(alpha) + rise)

    return UpdateFromAlphaFunc(mobject, update, run_time=JUMP_TIME,
                               rate_func=linear)


class FactorsFollowUp(Scene):
    def construct(self):
        # Persistent title: added once, and never removed by clear_screen()
        self.title = Tex(r"\textbf{Factors}", font_size=TITLE_FONT_SIZE)
        self.title.to_edge(UP, buff=0.5)  # keeps it horizontally centered
        self.play(Write(self.title))
        self.wait(WAIT_AFTER_TITLE)

        self.show_factors_of_6()
        self.clear_screen()
        self.show_hop_demos()
        self.clear_screen()
        self.show_factor_pairs()

    # ----------------------------------------------------------------------
    # Part 1: "1, 2, 3, 6" then "Factors of 6: 1, 2, 3, 6"
    # ----------------------------------------------------------------------
    def show_factors_of_6(self):
        # Build the final layout first ("Factors of 6:" followed by the
        # numbers) so we know exactly where the numbers must end up.
        prefix = Tex("Factors of 6:", font_size=NUMBERS_FONT_SIZE)
        numbers = MathTex("1, 2, 3, 6", font_size=NUMBERS_FONT_SIZE,
                          color=listed_color())
        final_layout = VGroup(prefix, numbers).arrange(RIGHT, buff=0.4)
        final_layout.move_to([0, CONTENT_CENTER_Y, 0])
        fit_width(final_layout)
        final_numbers_position = numbers.get_center()

        # [Show:] [1, 2, 3, 6]  (centered on its own)
        numbers.move_to([0, CONTENT_CENTER_Y, 0])
        self.play(Write(numbers))
        self.wait(WAIT_AFTER_NUMBERS)

        # [Show:] [Factors of 6: 1, 2, 3, 6]
        # The numbers slide right while the "Factors of 6:" label fades in.
        self.play(
            numbers.animate.move_to(final_numbers_position),
            FadeIn(prefix, shift=RIGHT * 0.4),
            run_time=1.5,
        )
        self.wait(WAIT_AFTER_FACTORS_OF_6)

        # [Show:] [These are all of the numbers that can multiply to 6...]
        # -> [These are all of the numbers that go evenly into 6...]
        # At the top, the same size as "Factors of 6: ...", on two
        # left-aligned lines:
        #     These are all of the numbers
        #     that can multiply to 6...
        # Only the colored phrase changes; everything else stays put.
        # (Cleared together with "Factors of 6: ..." by clear_screen.)
        def second_line(phrase, color):
            line = Tex("that", phrase, "6...", font_size=MEANING_TEXT_FONT_SIZE,
                       arg_separator=r"\ ")
            line[1].set_color(color)
            return line

        first_line = Tex("These are all of the numbers",
                         font_size=MEANING_TEXT_FONT_SIZE)
        multiply_line = second_line("can multiply to", PRODUCT_COLOR)
        evenly_line = second_line("go evenly into", FACTOR_COLOR)
        # The block is centered on its widest version, then every line
        # starts at the same left edge.
        block_width = max(first_line.width, multiply_line.width,
                          evenly_line.width)
        left_x = -block_width / 2
        first_line.next_to([left_x, MEANING_TEXT_TOP_Y, 0], DOWN, buff=0,
                           aligned_edge=LEFT)
        for line in (multiply_line, evenly_line):
            line.next_to(first_line, DOWN, buff=MEANING_LINE_BUFF,
                         aligned_edge=LEFT)
        multiply_text = VGroup(first_line, multiply_line)

        self.play(Write(multiply_text), run_time=2.0)
        self.wait(WAIT_AFTER_MULTIPLY_TEXT)
        self.play(TransformMatchingTex(multiply_line, evenly_line), run_time=1.5)
        self.wait(WAIT_AFTER_EVENLY_TEXT)

    # ----------------------------------------------------------------------
    # Part 2: Number line with 6 hops of 1, 3 hops of 2, 2 hops of 3, 1 of 6
    # ----------------------------------------------------------------------
    def show_hop_demos(self):
        # One number line is created once and reused for all four demos.
        # Built without include_numbers; the labels are added manually
        # with MathTex().
        number_line = NumberLine(
            x_range=[0, 6, 1],
            length=10,
            include_tip=False,
            include_numbers=False,
        )
        number_line.move_to([0, NUMBER_LINE_Y, 0])

        labels = VGroup(*[
            MathTex(str(n), font_size=30).next_to(number_line.n2p(n), DOWN, buff=0.3)
            for n in range(0, 7)
        ])

        self.play(Create(number_line), run_time=2)
        self.play(LaggedStart(*[FadeIn(lbl, shift=UP * 0.15) for lbl in labels],
                              lag_ratio=0.15))
        self.wait(WAIT_AFTER_NUMBER_LINE)

        # [Show:] [Skip-counting -> x /]  Erased before anything else appears.
        # Same Write time and wait as the old sentence, so it stays on
        # screen just as long.
        skip_text = Tex(r"Skip-counting $\rightarrow$ $\times$ \ $\div$",
                        font_size=SKIP_TEXT_FONT_SIZE)
        fit_width(skip_text)
        skip_text.move_to([0, EQUATION_Y, 0])
        self.play(Write(skip_text), run_time=2.5)
        self.wait(WAIT_AFTER_SKIP_TEXT)
        self.play(FadeOut(skip_text))

        # Hop length -> number of hops. Each entry is one demo.
        for index, hop_length in enumerate([1, 2, 3, 6]):
            if index > 0:
                # Narration lead-in ("A length of 2 divided it into 3 equal hops,")
                self.wait(WAIT_BEFORE_HOPS)
            self.run_one_demo(number_line, labels, hop_length)

    def make_hop_arc(self, number_line, start, end, color):
        """
        Build one hop: an arc from start to end on the number line, plus a
        separate arrowhead where the hop lands. Returns (arc, tip).

        The arrowhead is deliberately NOT attached with arc.add_tip(). Doing
        that shortens the arc so it ends at the base of the tip (slightly above
        the line), which made the dot land above the number line and then jump
        down when the next hop began. With a separate tip, every arc starts and
        ends exactly ON the number line, so the dot lands and takes off at the
        same height every time.
        """
        p_start = number_line.n2p(start)
        p_end = number_line.n2p(end)

        # A half-circle arc running left to right over the top
        # (start_angle=PI, angle=-PI sweeps clockwise: left -> top -> right),
        # then squashed to the width/height we want.
        arc = Arc(radius=1, start_angle=PI, angle=-PI, color=color, stroke_width=6)
        arc.stretch_to_fit_width(p_end[0] - p_start[0])
        arc.stretch_to_fit_height(ARC_HEIGHT)
        arc.move_to((p_start + p_end) / 2, aligned_edge=DOWN)

        # Small downward-pointing triangle whose point touches the landing spot.
        # (Triangle points up by default, so rotate it 180 degrees.)
        tip = Triangle(color=color, fill_opacity=1, stroke_width=0)
        tip.rotate(PI).scale(0.11)
        tip.move_to(p_end, aligned_edge=DOWN)  # bottom point sits on the line
        tip.set_z_index(1)
        return arc, tip

    def make_line_pieces(self, number_line, hop_length, num_hops):
        """
        One piece per hop: a colored segment of the number line (same color
        as its hop) plus copies of the tick marks it contains, so that each
        piece keeps its own end ticks once the line is broken apart.
        """
        pieces = VGroup()
        for i in range(num_hops):
            start = i * hop_length
            end = start + hop_length
            segment = Line(number_line.n2p(start), number_line.n2p(end),
                           color=HOP_COLORS[i % len(HOP_COLORS)],
                           stroke_width=SEGMENT_STROKE_WIDTH)
            ticks = VGroup(*[number_line.ticks[k].copy()
                             for k in range(start, end + 1)])
            pieces.add(VGroup(segment, ticks))  # ticks drawn over the segment
        return pieces

    def hop_statements(self, hops_done, hop_length):
        """
        "k hop(s) of h gives us k*h" and "k x h = k*h". The number of hops
        has the color of that hop on the number line, the hop length is
        yellow and the product is purple.
        """
        count_color = HOP_COLORS[(hops_done - 1) % len(HOP_COLORS)]
        product = hops_done * hop_length
        word = "skip of" if hops_done == 1 else "skips of"

        sentence = Tex(str(hops_done), word, str(hop_length), "gives us",
                       str(product), font_size=HOP_SENTENCE_FONT_SIZE,
                       arg_separator=r"\ ")
        mult = MathTex(str(hops_done), r"\times", str(hop_length), "=",
                       str(product), font_size=HOP_MULT_FONT_SIZE)
        for statement in (sentence, mult):
            statement[0].set_color(count_color)
            statement[2].set_color(FACTOR_COLOR)
            enlarge_product(statement[4])
        sentence.move_to([0, HOP_SENTENCE_Y, 0])
        mult.move_to([0, HOP_MULT_Y, 0])
        return sentence, mult

    def run_one_demo(self, number_line, tick_labels, hop_length):
        """
        Animate all hops of one length (with a running statement of how far
        the hops have reached), color the number line by hop, break it into
        its pieces, and then show the matching division equation.
        """
        total = 6
        num_hops = total // hop_length

        # Fewer hops -> each one takes longer, so the pace feels natural.
        hop_time = min(2.0, max(0.7, 3.0 / num_hops))

        # [Show:] [Skips of h]  ("Skips of" white, the number yellow)
        hops_label = Tex("Skips of", str(hop_length), font_size=HOPS_LABEL_FONT_SIZE,
                         arg_separator=r"\ ")
        hops_label[1].set_color(FACTOR_COLOR)
        hops_label.move_to([0, HOP_SENTENCE_Y, 0])
        self.play(FadeIn(hops_label, shift=UP * 0.2))
        self.wait(WAIT_AFTER_HOPS_LABEL)

        # The "hopper" starts at 0 on the number line
        hopper = Dot(number_line.n2p(0), color=HOPPER_COLOR, radius=0.13)
        hopper.set_z_index(5)  # always drawn on top of the arcs and tips
        self.play(FadeIn(hopper, scale=0.5), run_time=0.5)

        arcs = VGroup()           # arcs and their arrowheads
        count_labels = VGroup()   # hop counts 1, 2, 3, ... under the line
        sentence = mult = None    # "k skips of h gives us ..." and "k x h = ..."
        for i in range(num_hops):
            start = i * hop_length
            end = start + hop_length
            hop_color = HOP_COLORS[i % len(HOP_COLORS)]
            arc, tip = self.make_hop_arc(number_line, start, end, hop_color)
            arcs.add(arc, tip)

            # Hop-count label ("1", "2", ...): same color as this hop's arc,
            # centered below the midpoint of the two numbers it spans, and
            # placed under the 0-6 tick labels.
            count_label = Tex(r"\textbf{" + str(i + 1) + "}",
                              font_size=COUNT_FONT_SIZE, color=hop_color)
            count_label.next_to(number_line.n2p((start + end) / 2), DOWN,
                                buff=COUNT_LABEL_BUFF)
            count_labels.add(count_label)

            # The arc draws itself while the dot rides along it. The multiple
            # the dot just left (purple since the last landing) turns white.
            # (Each animation has its own run_time: play(run_time=...) would
            # override them all.)
            # "Skips of h" fades out during the first hop, so it is gone
            # before the first product appears.
            hop = [Create(arc, run_time=hop_time, rate_func=smooth),
                   MoveAlongPath(hopper, arc, run_time=hop_time, rate_func=smooth)]
            if i == 0:
                hop.append(FadeOut(hops_label, run_time=min(0.5, hop_time)))
            else:
                hop.append(tick_labels[start].animate(
                    run_time=0.4, rate_func=smooth).set_color(WHITE).scale(
                    1 / TICK_PRODUCT_SCALE, about_edge=UP))
            self.play(*hop)

            # As the dot lands: the arrowhead and hop count appear, the
            # multiple it landed on turns purple, and the statements update.
            new_sentence, new_mult = self.hop_statements(i + 1, hop_length)
            if sentence is None:
                statements = [FadeIn(new_sentence), FadeIn(new_mult)]
            else:
                statements = [ReplacementTransform(sentence, new_sentence),
                              ReplacementTransform(mult, new_mult)]
            self.play(FadeIn(tip), FadeIn(count_label, shift=UP * 0.15),
                      tick_labels[end].animate.set_color(PRODUCT_COLOR).scale(
                          TICK_PRODUCT_SCALE, about_edge=UP),
                      *statements, run_time=0.5)
            sentence, mult = new_sentence, new_mult
            self.wait(WAIT_ON_HOP_STATEMENT)

        self.wait(WAIT_AFTER_HOPS)

        # The statements are erased and the last multiple (6) turns white
        self.play(FadeOut(sentence), FadeOut(mult),
                  tick_labels[total].animate.set_color(WHITE).scale(
                      1 / TICK_PRODUCT_SCALE, about_edge=UP))

        # Each piece of the number line takes the color of its hop
        pieces = self.make_line_pieces(number_line, hop_length, num_hops)
        self.play(LaggedStart(*[Create(piece[0]) for piece in pieces],
                              lag_ratio=0.3), run_time=1.5)
        self.add(pieces)  # tick copies go on top of the colored segments
        self.wait(WAIT_AFTER_SEGMENT_COLOR)

        # The arcs (and the dot) disappear. The colored pieces now cover
        # the white line completely, so it can be removed unseen.
        self.play(FadeOut(arcs), FadeOut(hopper))
        self.remove(number_line)

        # Each piece travels together with its hop count, so the count stays
        # the same distance below it. The 0-6 tick labels fade out, since
        # they no longer line up once the pieces separate.
        units = [VGroup(pieces[i], count_labels[i]) for i in range(num_hops)]
        self.add(*units)
        shifts = [RIGHT * (i - (num_hops - 1) / 2) * BREAK_GAP
                  for i in range(num_hops)]
        self.play(FadeOut(tick_labels), run_time=0.5)
        # The pieces jump apart, one after the other
        self.play(LaggedStart(*[jump(u, s) for u, s in zip(units, shifts)],
                              lag_ratio=JUMP_LAG))
        self.wait(WAIT_AFTER_BREAK)

        # [Show:] [6 / h = n = 6 over h]  (quotient in the middle, colored
        # like the last hop count, which is the same number)
        last_count_color = HOP_COLORS[(num_hops - 1) % len(HOP_COLORS)]
        equation = division_statement(hop_length, EQUATION_FONT_SIZE,
                                       quotient_color=last_count_color)
        place_by_quotient(equation, 0, EQUATION_Y)
        self.play(Write(equation))
        self.wait(WAIT_AFTER_EQUATION)

        # The pieces jump back together and the tick labels return
        self.play(LaggedStart(*[jump(u, -s) for u, s in zip(units, shifts)],
                              lag_ratio=JUMP_LAG))
        self.play(FadeIn(tick_labels), run_time=0.5)

        # Clear this demo: the white line reappears under the colored pieces
        self.add(number_line)
        self.bring_to_back(number_line)
        self.play(*[FadeOut(u) for u in units], FadeOut(equation))

    # ----------------------------------------------------------------------
    # Part 3: Pairs of related division facts -> multiplication statements
    # ----------------------------------------------------------------------
    def show_factor_pairs(self):
        division_parts = []   # division facts + small arrows (erased later)
        mults = []            # (mult, f1, f2) for the emphasis afterwards

        # Left column: 6/1 = 6 paired with 6/6 = 1, written as 1 x 6 = 6
        # Right column: 6/2 = 3 paired with 6/3 = 2, written as 2 x 3 = 6
        for x, (f1, f2) in zip(PAIR_XS, [(1, 6), (2, 3)]):
            top = place_by_quotient(division_statement(f1, PAIR_FONT_SIZE),
                                    x, PAIR_TOP_Y)
            bottom = place_by_quotient(division_statement(f2, PAIR_FONT_SIZE),
                                       x, PAIR_BOTTOM_Y)

            self.play(Write(top))
            self.wait(WAIT_BETWEEN_FACTS)
            self.play(Write(bottom))
            self.wait(WAIT_AFTER_FACTS)

            # [Show:] [the pair rewritten as one multiplication statement]
            # The two factors are highlighted; the product (6) is purple.
            mult = MathTex(str(f1), r"\times", str(f2), "=", "6",
                           font_size=PAIR_FONT_SIZE)
            mult[0].set_color(listed_color())
            mult[2].set_color(listed_color())
            enlarge_product(mult[4])
            mult.move_to([x, MULT_Y, 0])
            arrow = Arrow([x, PAIR_BOTTOM_Y - 0.7, 0], [x, MULT_Y + 0.5, 0],
                          buff=0, color=GREY_B, stroke_width=6)
            self.play(GrowArrow(arrow), Write(mult))
            self.wait(WAIT_AFTER_MULTIPLICATION)

            division_parts += [top, bottom, arrow]
            mults.append((mult, f1, f2))

        # [Show:] [Most factors come in pairs!]  ("Most" is kept as its own
        # piece so it can be underlined later)
        remark = Tex(r"Most factors come in pairs!", font_size=BODY_FONT_SIZE + 8,
                     substrings_to_isolate=["Most"],
                     tex_to_color_map={"pairs": FACTOR_COLOR})
        remark.move_to([0, REMARK_Y, 0])
        self.play(FadeIn(remark, shift=UP * 0.3))
        self.wait(WAIT_AFTER_REMARK)

        # ------------------------------------------------------------------
        # Part 4: erase the division facts, list the factors of 6 on top,
        #         and point from each multiplication to its two factors
        # ------------------------------------------------------------------
        # [Show:] [Factors of 6: 1, 2, 3, 6]  (typeset as one line, so every
        # character shares a baseline). Pieces: [0] "Factors of 6:",
        # [1] "1,", [2] "2,", [3] "3,", [4] "6"
        factor_list = Tex("Factors of 6:", "1,", "2,", "3,", "6",
                          font_size=FACTOR_LIST_FONT_SIZE, arg_separator=r"\ ")
        for piece in factor_list[1:]:
            piece.set_color(listed_color())
        fit_width(factor_list)
        factor_list.move_to([0, FACTOR_LIST_Y, 0])
        # The digit glyph of each listed factor (without its comma)
        listed = {1: factor_list[1][0], 2: factor_list[2][0],
                  3: factor_list[3][0], 6: factor_list[4][0]}

        # The division facts disappear while the multiplication statements
        # and the remark move up, then the list appears at the top.
        self.play(
            *[FadeOut(m) for m in division_parts],
            *[mult.animate.set_y(MULT_FINAL_Y) for mult, _, _ in mults],
            remark.animate.set_y(REMARK_FINAL_Y),
            run_time=1.5,
        )
        self.play(FadeIn(factor_list, shift=DOWN * 0.3))
        self.wait(WAIT_AFTER_FACTOR_LIST)

        for index, (mult, f1, f2) in enumerate(mults):
            if index > 0:
                self.wait(WAIT_BETWEEN_PAIRS)
            self.link_pair(mult, listed[f1], listed[f2])

        # ------------------------------------------------------------------
        # Part 5: the remark moves to the top, "Most" is underlined, and it
        #         becomes "Except when the number is a square!"
        # ------------------------------------------------------------------
        self.play(
            FadeOut(factor_list),
            *[FadeOut(mult) for mult, _, _ in mults],
            remark.animate.move_to([0, REMARK_TOP_Y, 0]),
            run_time=1.5,
        )
        self.wait(WAIT_BEFORE_UNDERLINE)

        underline = Underline(remark.get_part_by_tex("Most"), buff=0.08,
                              color=FACTOR_COLOR, stroke_width=5)
        self.play(Create(underline), run_time=0.8)
        self.wait(WAIT_AFTER_UNDERLINE)

        square_remark = Tex(r"Except when the number is a square!",
                            font_size=BODY_FONT_SIZE + 8,
                            tex_to_color_map={"square": FACTOR_COLOR})
        fit_width(square_remark)
        square_remark.move_to([0, REMARK_TOP_Y, 0])
        self.play(ReplacementTransform(VGroup(remark, underline), square_remark),
                  run_time=1.5)
        self.wait(WAIT_AFTER_SQUARE_REMARK)

        # Part 6: square numbers
        self.show_squares()

        # [Show:] [See if you can find some more factors!]
        challenge = Tex(r"See if you can find some more factors!",
                        font_size=BODY_FONT_SIZE + 8)
        fit_width(challenge)
        challenge.move_to([0, CHALLENGE_Y, 0])
        self.play(FadeIn(challenge, shift=UP * 0.3))
        self.wait(WAIT_AT_END)

    def link_pair(self, mult, digit_a, digit_b):
        """
        Enlarge one multiplication statement and move it to the center, draw
        an arrowed arc between its two factors in the list, return the
        statement to normal size, then erase the arc.
        """
        home = mult.get_center()

        # 1) Enlarge and center
        self.play(mult.animate.scale(EMPHASIS_SCALE).move_to([0, home[1], 0]),
                  run_time=1.0)

        # 2) Arrowed arc over the list, from one factor to the other. Its
        #    ends sit just above the two digits and it bows upward, so it
        #    never crosses any text (the title is well above it).
        start = digit_a.get_top() + UP * PAIR_ARC_GAP
        end = digit_b.get_top() + UP * PAIR_ARC_GAP
        chord = abs(end[0] - start[0])
        # Bend angle that gives the arc roughly PAIR_ARC_HEIGHT of rise
        # (capped just under a half circle for close-together factors).
        angle = min(4 * np.arctan(2 * PAIR_ARC_HEIGHT / chord), 0.95 * PI)
        arc = CurvedDoubleArrow(start, end, angle=-angle, color=PAIR_ARC_COLOR,
                                stroke_width=5, tip_length=0.18)
        self.play(Create(arc), run_time=1.0)
        self.wait(WAIT_ON_PAIR_ARC)

        # 3) Back to normal size (and back to its column)
        self.play(mult.animate.scale(1 / EMPHASIS_SCALE).move_to(home),
                  run_time=1.0)

        # 4) Erase the arc
        self.play(FadeOut(arc), run_time=0.6)

    # ----------------------------------------------------------------------
    # Part 6: "Factors of n: ..." on the left; working inward from the first
    #         and last factors, the rectangles each pair makes on the right
    # ----------------------------------------------------------------------
    @staticmethod
    def factor_color(factor, root):
        """Orange for the square root, yellow for every other factor."""
        return SIDE_COLOR if factor == root else FACTOR_COLOR

    def grid(self, rows, cols, cell):
        """A block of unit cells, `rows` tall and `cols` wide, at the rectangle spot."""
        block = VGroup(*[
            Square(cell, stroke_color=WHITE, stroke_width=CELL_STROKE_WIDTH,
                   fill_color=SQUARE_FILL_COLOR,
                   fill_opacity=SQUARE_FILL_OPACITY)
            for _ in range(cols * rows)
        ]).arrange_in_grid(rows=rows, cols=cols, buff=0)
        block.move_to([SQUARE_X, SQUARE_CENTER_Y, 0])
        return block

    def side_labels(self, block, width, height, root):
        """Width label under the block and height label to its left."""
        bottom = MathTex(str(width), font_size=SIDE_LABEL_FONT_SIZE,
                         color=self.factor_color(width, root))
        bottom.next_to(block, DOWN, buff=SIDE_LABEL_BUFF)
        left = MathTex(str(height), font_size=SIDE_LABEL_FONT_SIZE,
                       color=self.factor_color(height, root))
        left.next_to(block, LEFT, buff=SIDE_LABEL_BUFF)
        return VGroup(bottom, left)

    def product_statement(self, a, b, n, root, x):
        """ "a x b = n": factors yellow (orange for the root), n purple."""
        statement = MathTex(str(a), r"\times", str(b), "=", str(n),
                            font_size=STATEMENT_FONT_SIZE)
        statement[0].set_color(self.factor_color(a, root))
        statement[2].set_color(self.factor_color(b, root))
        enlarge_product(statement[4])
        statement.move_to([x, STATEMENT_Y, 0])
        return statement

    def list_arrows(self, statement, target_a, target_b, root, a, b):
        """
        Arrows from the two factors of `statement` up to where they appear
        in the list (straight, or rounded if LIST_ARROWS_STRAIGHT is False:
        then the left one bows left and the right one bows right). When both
        point at the same number (the square root), their tips are nudged
        apart so they don't sit on top of each other.
        """
        same = target_a is target_b
        arrows = VGroup()
        for part, target, factor, side in ((statement[0], target_a, a, -1),
                                           (statement[2], target_b, b, 1)):
            start = part.get_top() + UP * LIST_ARROW_GAP
            # Below the digit, and below the box when it is the root
            gap = LIST_ARROW_GAP + (BOX_BUFF if factor == root else 0)
            end = target.get_bottom() + DOWN * gap
            if same:
                end = end + RIGHT * side * 0.08
            color = self.factor_color(factor, root)
            if LIST_ARROWS_STRAIGHT:
                arrow = Arrow(start, end, buff=0, color=color, stroke_width=4,
                              tip_length=0.18,
                              max_stroke_width_to_length_ratio=100,
                              max_tip_length_to_length_ratio=1)
            else:
                arrow = CurvedArrow(start, end, angle=side * LIST_ARROW_BEND,
                                    color=color, stroke_width=4, tip_length=0.18)
            arrows.add(arrow)
        return arrows

    def show_squares(self):
        previous = None
        for n in SQUARE_NUMBERS:
            root = int(round(np.sqrt(n)))
            factors = [d for d in range(1, n + 1) if n % d == 0]
            # Working inward: (1, n), (next, next-to-last), ..., (root, root)
            pairs = [(factors[i], factors[-1 - i])
                     for i in range((len(factors) + 1) // 2)]

            # The list, on two lines so long lists stay in the left half:
            #   Factors of n:
            #   1, 2, ..., n
            header = Tex(f"Factors of {n}:", font_size=SQUARE_LIST_FONT_SIZE)
            items = [f"{d}," for d in factors[:-1]] + [str(factors[-1])]
            numbers = Tex(*items, font_size=SQUARE_LIST_FONT_SIZE,
                          arg_separator=r"\ ")
            numbers.set_color(listed_color())
            factor_list = VGroup(header, numbers).arrange(
                DOWN, buff=SQUARE_LIST_LINE_BUFF)
            fit_width(factor_list, SQUARE_LIST_MAX_WIDTH)
            factor_list.move_to([SQUARE_LIST_X, SQUARE_LIST_Y, 0])
            # Each factor's digits in the list (without the comma)
            listed = {d: VGroup(*numbers[k][:len(str(d))])
                      for k, d in enumerate(factors)}
            # Everything before / after the root in the list. These slide
            # apart a little when the box appears, so it clears the commas.
            glyphs = [glyph for item in numbers for glyph in item]
            root_glyphs = list(listed[root])
            at = glyphs.index(root_glyphs[0])
            list_before = VGroup(*glyphs[:at])
            list_after = VGroup(*glyphs[at + len(root_glyphs):])

            if previous is not None:
                self.play(FadeOut(previous))

            # [Show:] [Factors of n: ...]
            self.play(Write(header), run_time=1.0)
            self.play(Write(numbers), run_time=1.0)
            self.wait(WAIT_AFTER_LIST)

            block = None              # the rectangle on screen
            labels = VGroup()         # its side lengths
            statements = VGroup()     # statements + arrows on screen
            for a, b in pairs:
                if a != b:
                    # "a x b = n": a rows of b (a tall, b wide)
                    cell = RECT_MAX_SIDE / max(a, b)
                    new_block = self.grid(a, b, cell)
                    new_labels = self.side_labels(new_block, b, a, root)
                    first = self.product_statement(
                        a, b, n, root, SQUARE_LIST_X - STATEMENT_SLOT_DX)
                    first_arrows = self.list_arrows(first, listed[a], listed[b],
                                                    root, a, b)
                    if block is None:
                        self.play(Create(new_block), run_time=1.5)
                        block = new_block
                    else:
                        self.play(FadeOut(statements), FadeOut(labels),
                                  Transform(block, new_block), run_time=1.2)
                    labels = new_labels
                    self.play(FadeIn(labels), Write(first))
                    self.play(*[Create(arrow) for arrow in first_arrows])
                    self.wait(WAIT_ON_RECT)

                    # It quickly turns into b rows of a,
                    # with "b x a = n" (the first statement's arrows go)
                    self.play(FadeOut(labels),
                              Rotate(block, PI / 2),
                              run_time=RECT_SWITCH_TIME)
                    # Swap in an unrotated b-by-a grid (it looks identical), so
                    # the next change of shape doesn't twist every cell
                    turned = self.grid(b, a, cell)   # b rows of a
                    self.remove(block)
                    self.add(turned)
                    block = turned
                    labels = self.side_labels(block, a, b, root)
                    second = self.product_statement(
                        b, a, n, root, SQUARE_LIST_X + STATEMENT_SLOT_DX)
                    second_arrows = self.list_arrows(second, listed[b], listed[a],
                                                     root, b, a)
                    self.play(FadeIn(labels), FadeOut(first_arrows),
                              Write(second))
                    self.play(*[Create(arrow) for arrow in second_arrows])
                    self.wait(WAIT_AFTER_SWITCH)
                    statements = VGroup(first, second, second_arrows)
                else:
                    # The square root with itself: the rectangle becomes a
                    # square, with orange sides and side lengths
                    square = self.grid(root, root, SQUARE_SIZE / root)
                    new_labels = self.side_labels(square, root, root, root)
                    left_side = Line(square.get_corner(DL), square.get_corner(UL),
                                     color=SIDE_COLOR, stroke_width=8)
                    bottom_side = Line(square.get_corner(DL), square.get_corner(DR),
                                       color=SIDE_COLOR, stroke_width=8)
                    if block is None:
                        self.play(Create(square), run_time=1.5)
                        block = square
                    else:
                        self.play(FadeOut(statements), FadeOut(labels),
                                  Transform(block, square), run_time=1.2)
                    labels = new_labels
                    self.play(FadeIn(labels), Create(left_side),
                              Create(bottom_side))

                    # The root turns orange in the list and gets a box
                    box = SurroundingRectangle(listed[root], color=SIDE_COLOR,
                                               buff=BOX_BUFF)
                    self.play(
                        listed[root].animate.set_color(SIDE_COLOR),
                        list_before.animate.shift(LEFT * BOX_ROOM),
                        list_after.animate.shift(RIGHT * BOX_ROOM),
                        Create(box),
                    )

                    # "r x r = n", both copies of r pointing to the root
                    statement = self.product_statement(root, root, n, root,
                                                       SQUARE_LIST_X)
                    arrows = self.list_arrows(statement, listed[root],
                                              listed[root], root, root, root)
                    self.play(Write(statement))
                    self.play(*[Create(arrow) for arrow in arrows])
                    self.wait(WAIT_ON_SQUARE)
                    statements = VGroup(statement, arrows, left_side,
                                        bottom_side, box)

            previous = VGroup(factor_list, block, labels, statements)
        # The last square (16) stays on screen for the closing line

    # ----------------------------------------------------------------------
    # Helper: fade out everything on screen EXCEPT the title
    # ----------------------------------------------------------------------
    def clear_screen(self):
        to_clear = [mob for mob in self.mobjects if mob is not self.title]
        if to_clear:
            self.play(*[FadeOut(mob) for mob in to_clear])
        self.wait(0.5)

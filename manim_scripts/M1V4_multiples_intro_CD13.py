"""
Common Multiples: initial video page. Manim Community Edition script.

Render with:
    python -m manim -pql multiples_intro_CD13.py MultiplesIntro      (quick preview)
    python -m manim -pqh multiples_intro_CD13.py MultiplesIntro      (high quality)

Notes
-----
* Only the text shown in the lesson description appears on screen.
  Everything else is narrated, so each section ends with a `self.wait(...)`
  to leave room for the voice-over. Adjust the WAIT_* constants below to
  match the pace of your narration.
* Tex()/MathTex() are used for ALL text (LaTeX's Computer Modern font), so
  every digit is the height of a capital letter and sits on the baseline.
  (The old Text() font used "old-style" numerals, where some digits were
  lowercase-sized and others dipped below the line.) Requires LaTeX.
* The "Common Multiples" title stays on screen the whole time; clear_screen()
  removes everything except the title (and anything passed in `keep`).

Structure
---------
  0. "Common Multiples" title (persistent)
  1. "We're going to talk about multiples...", then "Factors <-> Multiples".
     "Factors" moves up and becomes "Factors of M:" with its definition
     below; then "Multiples" moves down and becomes "Multiples of f:" with
     its definition. Both definitions stay on screen while
     "2 is a factor of 6"  <->  "6 is a multiple of 2"  is shown between
     them. Factor-related words and numbers are yellow; multiple-related
     ones are purple.
  1c. The screen clears. "We've seen that numbers can have common
     factors..." is written, then below it "... they can have common
     multiples too!" ("common factors" yellow, "common multiples" purple).
     The screen clears again before the number lines.
  2. Number line A (multiples of 6): hops on TOP, numbers on the BOTTOM,
     then "Multiples of 6: 6, 12, 18, 24, ..."
  3. Number line B (multiples of 8), below line A: hops on the BOTTOM,
     numbers on TOP, in a different color, then "Multiples of 8: 8, 16, 24, ..."
  4. Every number on the lines except 24 disappears; then, all at once, the
     24 in each list turns purple and the two 24s on the number lines merge
     into a single purple 24
  5. The lists disappear, then the two lines merge into one as the merged
     24 moves to the right of the line
  5b. Everything clears. "We could keep finding more common multiples..."
     appears at the top, then longer lists of multiples of 6 and 8 (up to
     72). Their common multiples 24, 48 and 72 turn purple and move down into
     "Common Multiples of 6 and 8: 24, 48, 72, ...". The top text and the
     long lists are erased, and the common list moves up to where the long
     lists were. "Since 24 is the first and lowest number on this list..."
     is written at the top, with rounded purple boxes around "24" and
     "first and lowest".
  6. The list becomes "Least Common Multiple of 6 and 8: 24", which becomes
     "LCM(6,8) = 24" (the top line goes). The equation shrinks and fades a
     little, and "Let's do some examples to see if you can find the Least
     Common Multiple!" is written below it (two left-aligned lines).

Colors
------
Hops of 6 are blue and hops of 8 green. The numbers 6 and 8 take those
colors only in a list's label, before the colon ("Multiples of 6:",
"Common Multiples of 6 and 8:", "Least Common Multiple of 6 and 8:"). Factor-related words and numbers are yellow; multiple-related
ones (and the common multiples) are pink; the LCM is violet.

Hop style
---------
Same as the Factors hopping video: each hop is an arc that starts and ends
exactly ON the number line, with a separate arrowhead (not add_tip(), which
would shorten the arc) and a yellow dot that rides along the arcs, so the dot
lands and takes off at the same height every time.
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
# The opening narration used to play over one 14-second wait after the title
# ("Now that we've talked about factors, let's talk about multiples. Luckily
# for us: multiples and factors go hand-in-hand! Remember that the factors of
# 6 are: 1, 2, 3, and 6. When we say '2 is a factor of 6'"). It now plays over
# the waits below; re-time them to fit.
WAIT_AFTER_INTRO_TEXT = 3.0   # "We're going to talk about multiples..."
WAIT_AFTER_FACTORS_MULTIPLES = 3.0  # "Factors <-> Multiples"
WAIT_AFTER_FACTOR_DEFINITION = 5.0  # "Factors of M: the numbers you can use..."
WAIT_AFTER_MULTIPLE_DEFINITION = 5.0  # "Multiples of f: the numbers you get..."
WAIT_AFTER_COMMON_FACTORS = 2.5  # "We've seen that numbers can have common
                                 #  factors..."
WAIT_AFTER_COMMON_MULTIPLES = 3.0  # "... they can have common multiples too!"
WAIT_AFTER_FACTOR_TEXT = 3.0  # "It's really the same as saying '6 is a
                              #  multiple of 2'"
WAIT_AFTER_EQUIVALENCE = 10.0 # "Multiples are just the numbers we get
                              #  whenever we skip-count by a certain number.
                              #  The multiples of 6, for example, would be
                              #  6, 12, 18, 24, and so on..."
WAIT_BETWEEN_HOPS = 0.2       # small beat between consecutive hops
WAIT_AFTER_HOPS = 1.0         # beat before a "Multiples of ..." list appears
WAIT_AFTER_LIST_6 = 8.0       # "Just like numbers can have factors in common,
                              #  numbers can also have MULTIPLES in common.
                              #  Let's skip-count by 8s... 8, 16, 24..."
WAIT_BEFORE_HIGHLIGHT = 2.5   # "Do you see it?"
WAIT_AFTER_HIGHLIGHT = 3.0    # "6 and 8 have a COMMON MULTIPLE: 24"
WAIT_AFTER_KEEP_FINDING = 2.0 # "We could keep finding more common multiples..."
WAIT_AFTER_LONG_LISTS = 2.0   # the lists up to 72, before 24/48/72 light up
WAIT_AFTER_COMMON_HIGHLIGHT = 2.0  # 24, 48, 72 highlighted in both lists
WAIT_AFTER_COMMON_LIST = 2.5  # "Common Multiples of 6 and 8: 24, 48, 72, ..."
WAIT_AFTER_SINCE_TEXT = 4.0   # "Since 24 is the first and lowest number..."
WAIT_AFTER_LCM_LIST = 3.0     # "Least Common Multiple of 6 and 8: 24"
WAIT_BEFORE_EXAMPLES = 3.0    # "LCM(6,8) = 24" on its own
WAIT_AT_END = 5.0             # hold the final frame ("Let's do some examples...")

# --------------------------------------------------------------------------
# Style constants
# --------------------------------------------------------------------------
# Font sizes are about 1.4x the old Text() sizes: LaTeX text at a given
# font_size comes out smaller, so this keeps everything the same size on
# screen as before.
TITLE_FONT_SIZE = 90          # same size/weight as the other videos' titles
STATEMENT_FONT_SIZE = 56      # "2 is a factor of 6" statements, the intro
                              # line and the "Factors of M:" labels
PAIR_FONT_SIZE = 72           # "Factors <-> Multiples"
DEFINITION_FONT_SIZE = 44     # the definition under each label
LIST_FONT_SIZE = 48           # "Multiples of 6: 6, 12, 18, 24"
LABEL_FONT_SIZE = 42          # numbers along the number lines
LCM_FONT_SIZE = 134           # the final "LCM(6,8) = 24"
LCM_LIST_FONT_SIZE = 44       # "Least Common Multiple of 6 and 8: 24"
MAX_TEXT_WIDTH = 12.5         # keep text inside the 14.2-unit-wide frame

FACTOR_COLOR = "#F2E15C"        # everything factor-related in the opening
MULTIPLE_COLOR = "#FFAABB"    # everything multiple-related: pink
HOPS_6_COLOR = "#6FA8FF"          # hops of 6
HOPS_8_COLOR = "#009E73"         # hops of 8
# The numbers 6 and 8 take their hop colors only in the label before the
# colon of a list ("Multiples of 6:", "Common Multiples of 6 and 8:", ...):
SIX_COLOR = HOPS_6_COLOR
EIGHT_COLOR = HOPS_8_COLOR
HOPPER_COLOR = "#F2E15C"        # the little dot that does the hopping
COMMON_COLOR = "#FFAABB"      # the common multiples (24, 48, 72): pink, like all multiples
LCM_COLOR = "#9D4EDD"         # the Least Common Multiple line and LCM(6,8) = 24: violet
ARC_STROKE_WIDTH = 6
TIP_SCALE = 0.11              # size of the arrowhead at the end of a hop

# --------------------------------------------------------------------------
# Layout constants. The title occupies roughly y = 2.6 to 3.5 (the frame
# spans x = -7.1 to 7.1 and y = -4 to 4), so everything sits below it.
# --------------------------------------------------------------------------
NUMBER_LINE_END = 24
LINE_LENGTH = 10.6            # leaves room at the right for the merged 24
LINE_LEFT_X = -6.2            # x of the "0" end of both number lines
LINE_RIGHT_X = LINE_LEFT_X + LINE_LENGTH   # x of the "24" end (= 4.4)
LINE_A_Y = 0.6                # number line A (multiples of 6)
LINE_B_Y = -1.0               # number line B (multiples of 8), below A
LINE_MERGED_Y = (LINE_A_Y + LINE_B_Y) / 2  # where the two lines meet (= -0.2)
ARC_HEIGHT = 0.8              # how tall each hop arc is
LABEL_BUFF = 0.3              # gap between a line and its numbers
LIST_6_Y = 2.0                # "Multiples of 6" sits above line A's hops
LIST_8_Y = -3.1               # "Multiples of 8" sits below line B's hops
MERGED_24_GAP = 1.2           # how far right of the merged line the 24 lands
STATEMENT_Y = -0.4            # vertical center of the factor/multiple text
FACTOR_DEF_TOP_Y = 2.2        # top of the "Factors of M:" block (under the title)
MULTIPLE_DEF_TOP_Y = -1.75    # top of the "Multiples of f:" block
DEF_LINE_BUFF = 0.25          # gap between a label and its definition
COMMON_LINE_1_Y = 0.3         # "We've seen that numbers can have common factors..."
COMMON_LINE_2_Y = -1.1        # "... they can have common multiples too!"
LCM_Y = -0.6                  # height of the final "LCM(6,8) = 24"
EXAMPLES_TOP_Y = -1.3         # top of "Let's do some examples..." (two lines)
EXAMPLES_FONT_SIZE = 52
LCM_SHRINK = 0.75             # the equation shrinks to this size...
LCM_DIM_OPACITY = 0.55        # ...and fades to this opacity...
LCM_FINAL_Y = 0.6             # ...and moves up a little, before the examples

# "We could keep finding more common multiples..." scene (Part 5b)
TOP_TEXT_FONT_SIZE = 44       # the text at the top (one line, then two)
TOP_TEXT_TOP_Y = 2.2          # top of that text, just under the title
TEXT_LINE_BUFF = 0.25         # gap between two lines of text
LONG_LIST_FONT_SIZE = 44      # the lists up to 72 and the common multiples
LONG_LIST_6_Y = 0.3
LONG_LIST_8_Y = -0.75
COMMON_LIST_Y = -2.4          # where the common list is first built...
COMMON_LIST_FINAL_Y = -0.2    # ...and where it moves once the long lists go
SINCE_LINE_BUFF = 0.4         # gap between the two "Since 24 ..." lines
                              # (room for the boxes around the first line)
EMPHASIS_BOX_BUFF = 0.12      # padding inside the rounded emphasis boxes
EMPHASIS_BOX_RADIUS = 0.15    # how rounded their corners are
BOXED_WORD_GAP_EM = 0.75      # space (em) on either side of a boxed word


def fit_width(mobject, max_width=MAX_TEXT_WIDTH):
    """Shrink a mobject (only if needed) so it never runs off screen."""
    if mobject.width > max_width:
        mobject.scale_to_fit_width(max_width)
    return mobject


def color_characters(piece, text, colors):
    """
    Color single characters of a typeset piece of text. `text` is what the
    piece says; `colors` maps a character (like "6") to its color. Glyphs
    are matched to the characters of `text` with the spaces left out.
    """
    chars = text.replace(" ", "")
    assert len(chars) == len(piece), (text, len(piece))
    for char, glyph in zip(chars, piece):
        if char in colors:
            glyph.set_color(colors[char])
    return piece


# The colors of 6 and 8 in labels like "Multiples of 6:"
SIX_EIGHT_COLORS = {"6": SIX_COLOR, "8": EIGHT_COLOR}


def make_number_list(prefix_text, numbers, font_size=LIST_FONT_SIZE):
    """
    Build a line like "Multiples of 6: 6, 12, 18, 24, ..." where every number
    is its own object, so individual numbers (like 24) can be recolored later.

    Returns VGroup(prefix, items):
        lst[0]     -> the label text ("Multiples of 6:")
        lst[1][k]  -> the k-th number with its comma ("24,")
        lst[1][-1] -> the closing "..."
    Use number_glyphs(lst, n) to get just the digits of the number n.
    """
    # The whole line is typeset as ONE LaTeX string, so every character sits
    # on the same baseline with normal spacing. Each piece is still its own
    # submobject: tex[0] is the label, tex[1], tex[2], ... are the numbers.
    pieces = [prefix_text] + [f"{n}," for n in numbers] + [r"\ldots"]
    # arg_separator puts a real space between the pieces
    tex = Tex(*pieces, font_size=font_size, arg_separator=r"\ ")

    prefix = tex[0]
    # 6 and 8 in the label take their colors; the listed numbers don't
    color_characters(prefix, prefix_text, SIX_EIGHT_COLORS)
    items = VGroup(*tex[1:])
    number_list = VGroup(prefix, items)
    number_list.numbers = list(numbers)
    return number_list


def number_glyphs(number_list, n):
    """The digits of the number n in a list (without its comma)."""
    item = number_list[1][number_list.numbers.index(n)]
    return VGroup(*item[:len(str(n))])


def left_align(mobjects, x_left):
    """Line up the left edges of several mobjects at x_left."""
    for mob in mobjects:
        mob.shift(RIGHT * (x_left - mob.get_left()[0]))


class HopLine:
    """
    Everything belonging to one number line, kept in plain attributes (not in
    a VGroup, so nothing gets hidden inside a group that gets faded out whole).
    """

    def __init__(self, y):
        self.line = NumberLine(
            x_range=[0, NUMBER_LINE_END, 1],
            length=LINE_LENGTH,
            include_tip=False,
            include_numbers=False,
        )
        self.line.move_to([LINE_LEFT_X + LINE_LENGTH / 2, y, 0])
        self.arcs = []      # the hop arcs
        self.tips = []      # the arrowheads
        self.labels = {}    # number -> Text label
        self.dot = None     # the yellow hopper

    def drawn_parts(self):
        """The line, arcs and arrowheads (what slides when lines merge)."""
        return [self.line, *self.arcs, *self.tips]


class MultiplesIntro(Scene):
    def construct(self):
        # ------------------------------------------------------------------
        # [ShowTitle:] [Common Multiples]  (stays on screen the whole video)
        # ------------------------------------------------------------------
        self.title = Tex(r"\textbf{Common Multiples}", font_size=TITLE_FONT_SIZE)
        self.title.to_edge(UP, buff=0.5)  # keeps it horizontally centered

        self.play(Write(self.title))
        self.wait(WAIT_AFTER_TITLE)

        self.show_definitions()
        self.show_factor_multiple_statements()
        self.clear_screen()

        self.show_common_lines()
        self.clear_screen()

        self.show_multiples_of_6()
        self.show_multiples_of_8()
        self.highlight_common_multiple()
        self.merge_number_lines()

        # Everything (except the title) clears; then more common multiples,
        # ending with LCM(6,8) = 24
        self.clear_screen()
        self.show_more_common_multiples()

    # ----------------------------------------------------------------------
    # Part 1a: "We're going to talk about multiples...", "Factors <->
    #          Multiples", then a definition for each word
    # ----------------------------------------------------------------------
    def definition_block(self, word, letter, word_color, letter_color,
                         definition_pieces, top_y, left_x):
        """
        Two left-aligned lines:
            <Word> of <letter>:
            <definition>
        Returns (label, definition). label[0] is the word, so the word from
        "Factors <-> Multiples" can move into its place. In the definition,
        the letter is colored like it is in the label.
        """
        label = Tex(word, "of", f"${letter}$:", font_size=STATEMENT_FONT_SIZE,
                    arg_separator=r"\ ")
        label[0].set_color(word_color)
        label[2][0].set_color(letter_color)   # the letter, not the colon
        definition = Tex(*definition_pieces, f"${letter}$",
                         font_size=DEFINITION_FONT_SIZE, arg_separator=r"\ ")
        definition[-1].set_color(letter_color)
        label.next_to([left_x, top_y, 0], DOWN, buff=0, aligned_edge=LEFT)
        definition.next_to(label, DOWN, buff=DEF_LINE_BUFF, aligned_edge=LEFT)
        return label, definition

    def show_definitions(self):
        # [Show:] [We're going to talk about multiples...]
        intro = Tex("We're going to talk about", "multiples...",
                    font_size=STATEMENT_FONT_SIZE, arg_separator=r"\ ")
        intro[1].set_color(MULTIPLE_COLOR)
        intro.move_to([0, STATEMENT_Y, 0])
        self.play(Write(intro), run_time=1.5)
        self.wait(WAIT_AFTER_INTRO_TEXT)

        # [Show:] [Factors <-> Multiples]
        factors_word = Tex("Factors", font_size=PAIR_FONT_SIZE, color=FACTOR_COLOR)
        multiples_word = Tex("Multiples", font_size=PAIR_FONT_SIZE,
                             color=MULTIPLE_COLOR)
        arrow = DoubleArrow(LEFT * 0.7, RIGHT * 0.7, buff=0, color=WHITE)
        pair = VGroup(factors_word, arrow, multiples_word).arrange(RIGHT, buff=0.4)
        pair.move_to([0, STATEMENT_Y, 0])
        self.play(FadeOut(intro), FadeIn(pair, shift=UP * 0.3))
        self.wait(WAIT_AFTER_FACTORS_MULTIPLES)

        # Both definition blocks share one left edge, centered on the wider
        # of the two definitions.
        factor_label, factor_def = self.definition_block(
            "Factors", "M", FACTOR_COLOR, MULTIPLE_COLOR,
            ["the numbers you can use to skip-count to"],
            FACTOR_DEF_TOP_Y, 0)
        multiple_label, multiple_def = self.definition_block(
            "Multiples", "f", MULTIPLE_COLOR, FACTOR_COLOR,
            ["the numbers you get when you skip-count by"],
            MULTIPLE_DEF_TOP_Y, 0)
        width = max(factor_def.width, multiple_def.width, factor_label.width,
                    multiple_label.width)
        for block in (VGroup(factor_label, factor_def),
                      VGroup(multiple_label, multiple_def)):
            block.shift(RIGHT * (-width / 2 - block.get_left()[0]))

        # [Show:] [Factors of M: the numbers you can use to skip-count to
        #          M]   "Factors" moves up into place (the arrow goes)
        # (A plain move and resize; once it lands, the word is swapped for the
        # identical label word so the rest of the label lines up with it.)
        self.play(factors_word.animate.scale(STATEMENT_FONT_SIZE / PAIR_FONT_SIZE)
                  .move_to(factor_label[0]),
                  FadeOut(arrow), run_time=1.2)
        self.remove(factors_word)
        self.add(factor_label[0])
        self.play(Write(factor_label[1:]), run_time=0.8)
        self.play(Write(factor_def), run_time=2.0)
        self.wait(WAIT_AFTER_FACTOR_DEFINITION)

        # [Show:] [Multiples of f: the numbers you get when you skip-count by
        #          f]   "Multiples" moves down into place
        self.play(multiples_word.animate.scale(STATEMENT_FONT_SIZE / PAIR_FONT_SIZE)
                  .move_to(multiple_label[0]), run_time=1.2)
        self.remove(multiples_word)
        self.add(multiple_label[0])
        self.play(Write(multiple_label[1:]), run_time=0.8)
        self.play(Write(multiple_def), run_time=2.0)
        self.wait(WAIT_AFTER_MULTIPLE_DEFINITION)

    # ----------------------------------------------------------------------
    # Part 1b: "2 is a factor of 6" <-> "6 is a multiple of 2"
    #          (shown between the two definitions, which stay on screen)
    # ----------------------------------------------------------------------
    def show_factor_multiple_statements(self):
        # Each statement is one line of text with the numbers and the key
        # word as separate pieces, so they can be colored:
        #   factor-related (yellow): the 2s and "factor"
        #   multiple-related (purple): the 6s and "multiple"
        left = Tex("``", "2", r"\ is a\ ", "factor", r"\ of\ ", "6", "''",
                   font_size=STATEMENT_FONT_SIZE, arg_separator="")
        right = Tex("``", "6", r"\ is a\ ", "multiple", r"\ of\ ", "2", "''",
                    font_size=STATEMENT_FONT_SIZE, arg_separator="")
        for k in (1, 3):
            left[k].set_color(FACTOR_COLOR)
            right[k].set_color(MULTIPLE_COLOR)
        left[5].set_color(MULTIPLE_COLOR)
        right[5].set_color(FACTOR_COLOR)
        arrow = DoubleArrow(LEFT * 0.55, RIGHT * 0.55, buff=0, color=WHITE)

        # Lay out the finished line first so we know where the left statement
        # must end up once the arrow and right statement join it.
        layout = VGroup(left, arrow, right).arrange(RIGHT, buff=0.4)
        fit_width(layout)
        layout.move_to([0, STATEMENT_Y, 0])
        left_final_position = left.get_center()

        # [Show:] ["2 is a factor of 6"]  (centered on its own)
        left.move_to([0, STATEMENT_Y, 0])
        self.play(FadeIn(left, shift=UP * 0.3))
        self.wait(WAIT_AFTER_FACTOR_TEXT)

        # [Show:] ["2 is a factor of 6" <-> "6 is a multiple of 2"]
        # The first statement slides left to make room for the arrow and the
        # second statement.
        self.play(
            left.animate.move_to(left_final_position),
            FadeIn(arrow),
            FadeIn(right, shift=LEFT * 0.3),
            run_time=1.5,
        )
        # Narration: "Multiples are just the numbers we get whenever we
        # skip-count by a certain number. The multiples of 6, for example,
        # would be 6, 12, 18, 24, and so on..."
        self.wait(WAIT_AFTER_EQUIVALENCE)

    # ----------------------------------------------------------------------
    # Part 1c: "We've seen that numbers can have common factors..."
    #          "... they can have common multiples too!"
    # ----------------------------------------------------------------------
    def show_common_lines(self):
        # "common" takes the color of the word after it
        line_1 = Tex("We've seen that numbers can have", "common factors...",
                     font_size=STATEMENT_FONT_SIZE, arg_separator=r"\ ")
        line_1[1][:-3].set_color(FACTOR_COLOR)   # the words, not the "..."
        line_2 = Tex("... they can have", "common multiples", "too!",
                     font_size=STATEMENT_FONT_SIZE, arg_separator=r"\ ")
        line_2[1].set_color(MULTIPLE_COLOR)
        for line, y in ((line_1, COMMON_LINE_1_Y), (line_2, COMMON_LINE_2_Y)):
            fit_width(line)
            line.move_to([0, y, 0])

        self.play(Write(line_1), run_time=2.0)
        self.wait(WAIT_AFTER_COMMON_FACTORS)
        self.play(Write(line_2), run_time=2.0)
        self.wait(WAIT_AFTER_COMMON_MULTIPLES)

    # ----------------------------------------------------------------------
    # Part 2: Number line A, multiples of 6 (hops on top, numbers on bottom)
    # ----------------------------------------------------------------------
    def show_multiples_of_6(self):
        # [Show:] [number line with hops 0->6, 6->12, 12->18, 18->24]
        self.a = HopLine(LINE_A_Y)
        self.run_hops(self.a, hop_length=6, hops_on_top=True, color=HOPS_6_COLOR)
        self.wait(WAIT_AFTER_HOPS)

        # [Show:] [Multiples of 6: 6, 12, 18, 24]
        self.list_6 = make_number_list("Multiples of 6:", [6, 12, 18, 24])
        fit_width(self.list_6)
        self.list_6.move_to([0, LIST_6_Y, 0])
        self.play(FadeIn(self.list_6, shift=DOWN * 0.3))
        # Narration: "Just like numbers can have factors in common, numbers can
        # also have MULTIPLES in common. Let's skip-count by 8s... 8, 16, 24..."
        self.wait(WAIT_AFTER_LIST_6)

    # ----------------------------------------------------------------------
    # Part 3: Number line B, multiples of 8 (numbers on top, hops on bottom)
    # ----------------------------------------------------------------------
    def show_multiples_of_8(self):
        # [Show:] [separate number line below, with hops 0->8, 8->16, 16->24]
        self.b = HopLine(LINE_B_Y)
        self.run_hops(self.b, hop_length=8, hops_on_top=False, color=HOPS_8_COLOR)
        self.wait(WAIT_AFTER_HOPS)

        # [Show:] [Multiples of 8: 8, 16, 24]
        self.list_8 = make_number_list("Multiples of 8:", [8, 16, 24])
        fit_width(self.list_8)
        self.list_8.move_to([0, LIST_8_Y, 0])
        # Its "Multiples" starts at the same x as the one in the list above
        left_align([self.list_8], self.list_6.get_left()[0])
        self.play(FadeIn(self.list_8, shift=UP * 0.3))

    # ----------------------------------------------------------------------
    # Hop helpers (same style as the Factors hopping video)
    # ----------------------------------------------------------------------
    def make_hop(self, hop_line, start, end, color, hops_on_top):
        """
        One hop: an arc from start to end that begins and ends exactly ON the
        number line, plus a separate arrowhead pointing at the landing spot.
        Returns (arc, tip).

        The arrowhead is deliberately NOT attached with arc.add_tip(), because
        that shortens the arc so it ends slightly off the line, and the dot
        riding along it would land at the wrong height.
        """
        p_start = hop_line.line.n2p(start)
        p_end = hop_line.line.n2p(end)

        # Half-circle over the top (clockwise from the left end) or under the
        # bottom (counterclockwise), squashed to the size we want.
        arc = Arc(radius=1, start_angle=PI, angle=-PI if hops_on_top else PI,
                  color=color, stroke_width=ARC_STROKE_WIDTH)
        arc.stretch_to_fit_width(p_end[0] - p_start[0])
        arc.stretch_to_fit_height(ARC_HEIGHT)
        arc.move_to((p_start + p_end) / 2,
                    aligned_edge=DOWN if hops_on_top else UP)

        # Triangle whose point touches the landing spot on the line
        tip = Triangle(color=color, fill_opacity=1, stroke_width=0)
        tip.scale(TIP_SCALE)
        if hops_on_top:
            tip.rotate(PI)  # point down, arriving from above
            tip.move_to(p_end, aligned_edge=DOWN)
        else:
            tip.move_to(p_end, aligned_edge=UP)  # point up, arriving from below
        tip.set_z_index(1)
        return arc, tip

    def make_label(self, hop_line, n, hops_on_top):
        """A number next to the line, on the side opposite the hops."""
        label = MathTex(str(n), font_size=LABEL_FONT_SIZE)
        side = DOWN if hops_on_top else UP
        label.next_to(hop_line.line.n2p(n), side, buff=LABEL_BUFF)
        return label

    def run_hops(self, hop_line, hop_length, hops_on_top, color):
        """Draw a number line and animate every hop of the given length."""
        # The line, with its "0" label and the hopper waiting at 0
        hop_line.labels[0] = self.make_label(hop_line, 0, hops_on_top)
        hop_line.dot = Dot(hop_line.line.n2p(0), color=HOPPER_COLOR, radius=0.13)
        hop_line.dot.set_z_index(5)  # always drawn on top of the arcs and tips

        self.play(Create(hop_line.line), run_time=2)
        self.play(FadeIn(hop_line.labels[0]), FadeIn(hop_line.dot, scale=0.5),
                  run_time=0.5)

        num_hops = NUMBER_LINE_END // hop_length
        # Fewer hops -> each one takes longer, so the pace feels natural.
        hop_time = min(2.0, max(0.7, 3.0 / num_hops))

        for end in range(hop_length, NUMBER_LINE_END + 1, hop_length):
            start = end - hop_length
            arc, tip = self.make_hop(hop_line, start, end, color, hops_on_top)
            hop_line.arcs.append(arc)
            hop_line.tips.append(tip)

            # The arc draws itself while the dot rides along it
            self.play(
                Create(arc),
                MoveAlongPath(hop_line.dot, arc),
                run_time=hop_time,
                rate_func=smooth,
            )

            # The arrowhead and the landing number appear as the dot lands
            label = self.make_label(hop_line, end, hops_on_top)
            hop_line.labels[end] = label
            self.play(FadeIn(tip),
                      FadeIn(label, shift=(UP if hops_on_top else DOWN) * 0.15),
                      run_time=0.25)
            self.wait(WAIT_BETWEEN_HOPS)

    # ----------------------------------------------------------------------
    # Part 4: Highlight the shared 24. The 24s on the number lines merge into
    #         one purple 24 at the same moment the listed 24s turn purple.
    # ----------------------------------------------------------------------
    def highlight_common_multiple(self):
        # Narration: "Do you see it?"
        self.wait(WAIT_BEFORE_HIGHLIGHT)

        # Every number on the number lines except the 24s disappears (along
        # with the hopper dots). The lists stay, because their 24s are about
        # to be highlighted.
        disappearing = [self.a.dot, self.b.dot]
        for hop_line in (self.a, self.b):
            disappearing += [lbl for n, lbl in hop_line.labels.items() if n != 24]
        self.play(*[FadeOut(m) for m in disappearing], run_time=1.0)
        self.wait(0.5)

        # Narration: "6 and 8 have a COMMON MULTIPLE: 24"
        # All at once: the listed 24s turn purple, and the two 24s on the
        # number lines glide to a meeting point at the right-hand end of the
        # lines (halfway between them), turning purple as they merge. The top
        # line's 24 becomes the merged 24; the bottom line's 24 glides to the
        # same spot while fading out, so only one remains.
        listed_24s = [
            number_glyphs(self.list_6, 24),   # the 24 in "Multiples of 6"
            number_glyphs(self.list_8, 24),   # the 24 in "Multiples of 8"
        ]
        meeting_point = np.array([LINE_RIGHT_X, LINE_MERGED_Y, 0.0])
        self.play(
            *[m.animate.set_color(COMMON_COLOR) for m in listed_24s],
            self.a.labels[24].animate.move_to(meeting_point)
            .set_color(COMMON_COLOR).scale(1.4),
            self.b.labels[24].animate.move_to(meeting_point)
            .set_color(COMMON_COLOR).scale(1.4).set_opacity(0),
            run_time=1.5,
        )
        # The faded duplicate is invisible now; remove it for good
        self.remove(self.b.labels[24])

        # A pulse on every purple 24 (the listed ones and the merged one)
        self.play(*[Indicate(m, color=COMMON_COLOR, scale_factor=1.4)
                    for m in listed_24s + [self.a.labels[24]]])
        self.wait(WAIT_AFTER_HIGHLIGHT)

    # ----------------------------------------------------------------------
    # Part 5: The lists disappear, then the two lines merge as the merged
    #         24 moves to the right
    # ----------------------------------------------------------------------
    def merge_number_lines(self):
        # Step 1: the lists disappear, leaving the two lines and the 24
        self.play(FadeOut(self.list_6), FadeOut(self.list_8), run_time=1.0)
        self.wait(0.5)

        # Step 2: slide the two lines (and their hops) together until they sit
        # on top of each other, while the merged 24 moves to the right of
        # where the merged line ends up.
        shift = LINE_A_Y - LINE_MERGED_Y   # how far each line travels (0.8)
        final_24_position = np.array(
            [LINE_RIGHT_X + MERGED_24_GAP, LINE_MERGED_Y, 0.0]
        )

        animations = []
        for part in self.a.drawn_parts():
            animations.append(part.animate.shift(DOWN * shift))

        for part in self.b.drawn_parts():
            if part is self.b.line:
                # B's line fades as it lands on A's line, so only one line
                # (not two stacked copies) is left behind.
                animations.append(part.animate.shift(UP * shift).set_opacity(0))
            else:
                animations.append(part.animate.shift(UP * shift))

        animations.append(self.a.labels[24].animate.move_to(final_24_position))

        self.play(*animations, run_time=3.0)

        # B's faded line is invisible now; remove it for good
        self.remove(self.b.line)

    # ----------------------------------------------------------------------
    # Part 5b: more common multiples (24, 48, 72) and why 24 is the LEAST one
    # ----------------------------------------------------------------------
    def show_more_common_multiples(self):
        common = [24, 48, 72]

        # [Show:] [We could keep finding more common multiples...]  (top)
        keep_text = Tex("We could keep finding more", "common multiples...",
                        font_size=TOP_TEXT_FONT_SIZE, arg_separator=r"\ ")
        keep_text[1][:-3].set_color(MULTIPLE_COLOR)   # the words, not "..."
        keep_text.next_to([0, TOP_TEXT_TOP_Y, 0], DOWN, buff=0)
        self.play(Write(keep_text), run_time=1.5)
        self.wait(WAIT_AFTER_KEEP_FINDING)

        # [Show:] [two longer lists, up to 72]  (left edges lined up)
        long_6 = make_number_list("Multiples of 6:", list(range(6, 73, 6)),
                                  font_size=LONG_LIST_FONT_SIZE)
        long_8 = make_number_list("Multiples of 8:", list(range(8, 73, 8)),
                                  font_size=LONG_LIST_FONT_SIZE)
        for lst, y in ((long_6, LONG_LIST_6_Y), (long_8, LONG_LIST_8_Y)):
            fit_width(lst)
            lst.move_to([0, y, 0])
        left_align([long_6, long_8], -max(long_6.width, long_8.width) / 2)
        self.play(FadeIn(long_6, shift=DOWN * 0.2),
                  FadeIn(long_8, shift=UP * 0.2), run_time=1.0)
        self.wait(WAIT_AFTER_LONG_LISTS)

        # 24, 48 and 72 light up in both lists
        in_6 = [number_glyphs(long_6, n) for n in common]
        in_8 = [number_glyphs(long_8, n) for n in common]
        self.play(*[g.animate.set_color(COMMON_COLOR) for g in in_6 + in_8],
                  run_time=1.0)
        self.play(*[Indicate(g, color=COMMON_COLOR, scale_factor=1.3)
                    for g in in_6 + in_8])
        self.wait(WAIT_AFTER_COMMON_HIGHLIGHT)

        # [Show:] [Common Multiples of 6 and 8: 24, 48, 72, ...]
        # Copies of the highlighted numbers move down into the new list (the
        # pair from each list merges into one number), then the rest of the
        # list appears around them.
        common_list = make_number_list("Common Multiples of 6 and 8:", common,
                                       font_size=LONG_LIST_FONT_SIZE)
        common_list[0][:len("CommonMultiples")].set_color(MULTIPLE_COLOR)
        targets = [number_glyphs(common_list, n) for n in common]
        for target in targets:
            target.set_color(COMMON_COLOR)
        fit_width(common_list)
        common_list.move_to([0, COMMON_LIST_Y, 0])

        merging = [g.copy() for g in in_8]
        self.play(
            *[TransformFromCopy(g, t) for g, t in zip(in_6, targets)],
            *[m.animate.move_to(t).set_opacity(0)
              for m, t in zip(merging, targets)],
            run_time=1.5,
        )
        self.remove(*merging)   # invisible now
        target_glyphs = [glyph for t in targets for glyph in t]
        rest = VGroup(common_list[0], *[
            glyph for item in common_list[1] for glyph in item
            if not any(glyph is t for t in target_glyphs)
        ])
        self.play(FadeIn(rest), run_time=0.8)
        self.wait(WAIT_AFTER_COMMON_LIST)

        # Everything but the common multiples is erased, and that list moves
        # up to where the two longer lists were.
        common_shown = VGroup(*targets, rest)
        self.play(FadeOut(keep_text), FadeOut(long_6), FadeOut(long_8),
                  run_time=1.0)

        # [Show:] [Since 24 is the first and lowest number on this list...]
        # At the top. "Since" and "Common" in the list below start at the
        # same x. Every gap in this line borders a boxed piece, so the gaps
        # are a little wider than a normal space to leave room for the boxes.
        since_text = Tex("Since", "24", "is the", "first and lowest",
                         "number on this list...", font_size=TOP_TEXT_FONT_SIZE,
                         arg_separator=rf"\hspace{{{BOXED_WORD_GAP_EM}em}}")
        since_text[1].set_color(COMMON_COLOR)
        since_text.next_to([0, TOP_TEXT_TOP_Y, 0], DOWN, buff=0)

        x_left = -max(since_text.width, common_list.width) / 2
        left_align([since_text], x_left)
        common_final = common_shown.copy()
        common_final.move_to([0, COMMON_LIST_FINAL_Y, 0])
        left_align([common_final], x_left)
        self.play(common_shown.animate.move_to(common_final), run_time=1.2)

        # Rounded ("squircle") boxes go around "24" and "first and lowest"
        # as the line is written
        boxes = VGroup(*[
            SurroundingRectangle(since_text[k], color=COMMON_COLOR,
                                 buff=EMPHASIS_BOX_BUFF,
                                 corner_radius=EMPHASIS_BOX_RADIUS,
                                 stroke_width=4)
            for k in (1, 3)
        ])
        self.play(Write(since_text), run_time=2.0)
        self.play(*[Create(box) for box in boxes], run_time=0.8)
        self.play(Indicate(targets[0], color=COMMON_COLOR, scale_factor=1.4))
        self.wait(WAIT_AFTER_SINCE_TEXT)

        # ------------------------------------------------------------------
        # Part 6: the list becomes "Least Common Multiple of 6 and 8: 24",
        #         which becomes LCM(6,8) = 24
        # ------------------------------------------------------------------
        # [Show:] [Least Common Multiple of 6 and 8: 24]  (same spot, same
        # left edge; matching letters and numbers slide into place)
        lcm_list_text = "Least Common Multiple of 6 and 8:"
        lcm_list = Tex(lcm_list_text, "24", font_size=LCM_LIST_FONT_SIZE,
                       arg_separator=r"\ ")
        lcm_list[0][:len("LeastCommonMultiple")].set_color(LCM_COLOR)
        color_characters(lcm_list[0], lcm_list_text, SIX_EIGHT_COLORS)
        lcm_list[1].set_color(LCM_COLOR)
        lcm_list.move_to([0, COMMON_LIST_FINAL_Y, 0])
        left_align([lcm_list], x_left)
        self.play(TransformMatchingShapes(common_shown, lcm_list), run_time=1.8)
        self.wait(WAIT_AFTER_LCM_LIST)

        # [Show:] [LCM(6,8) = 24]  (the line at the top goes)
        lcm = MathTex(r"\mathrm{LCM}(6, 8) = 24", font_size=LCM_FONT_SIZE,
                      color=LCM_COLOR)
        fit_width(lcm)
        lcm.move_to([0, LCM_Y, 0])
        self.play(FadeOut(since_text), FadeOut(boxes),
                  TransformMatchingShapes(lcm_list, lcm), run_time=2.0)
        self.wait(WAIT_BEFORE_EXAMPLES)

        # The equation gets a little smaller and fainter...
        self.play(lcm.animate.scale(LCM_SHRINK).set_opacity(LCM_DIM_OPACITY)
                  .move_to([0, LCM_FINAL_Y, 0]), run_time=1.0)

        # ...and [Let's do some examples to see if you can find the Least
        # Common Multiple!] is written below it (two left-aligned lines)
        examples_1 = Tex("Let's do some examples to see if you can",
                         font_size=EXAMPLES_FONT_SIZE)
        examples_2 = Tex("find the", "Least Common Multiple!",
                         font_size=EXAMPLES_FONT_SIZE, arg_separator=r"\ ")
        examples_2[1][:-1].set_color(LCM_COLOR)   # the words, not the "!"
        examples = VGroup(examples_1, examples_2).arrange(
            DOWN, buff=TEXT_LINE_BUFF, aligned_edge=LEFT)
        examples.next_to([0, EXAMPLES_TOP_Y, 0], DOWN, buff=0)
        self.play(Write(examples), run_time=2.5)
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

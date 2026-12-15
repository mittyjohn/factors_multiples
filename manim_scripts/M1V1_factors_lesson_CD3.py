"""
Factors lesson (revised): Manim Community Edition script.

Render with:
    python -m manim -pql CD3_factors_lesson.py FactorsLesson      (quick preview)
    python -m manim -pqh CD3_factors_lesson.py FactorsLesson      (high quality)

Notes
-----
* Only the text shown in the lesson description appears on screen.
  Everything else is narrated, so each section ends with a `self.wait(...)`
  to leave room for the voice-over. Adjust the WAIT_* constants below to
  match the pace of your narration.
* Tex()/MathTex() are used for ALL text (LaTeX's Computer Modern font), to
  match the other videos. This requires a working LaTeX install.
* LaTeX text comes out smaller than Text() at the same font_size, so the
  sizes below are about 1.45x the old Text() sizes: everything is the same
  size on screen as before, only the font has changed.
"""

from manim import *

# --------------------------------------------------------------------------
# Timing constants (seconds): tweak these to fit your narration
# --------------------------------------------------------------------------
WAIT_AFTER_TITLE = 7.0        # "In this first module... What is a factor?
                              #  Before we talk about that, let's play a
                              #  quick skip-counting game."
WAIT_AFTER_NUMBER_LINE = 2.0  # pause once the number line is drawn
WAIT_AFTER_HEADER = 1.0       # pause after "There are only 2 rules:"
WAIT_BETWEEN_RULES = 5.0      # time to narrate each rule
WAIT_AT_END = 5.0             # hold the final frame

# --------------------------------------------------------------------------
# Style constants
# --------------------------------------------------------------------------
TITLE_FONT_SIZE = 90           # same as the Common Multiples title
RULE_FONT_SIZE = 46            # the two rules
RULE_HEADER_FONT_SIZE = 52     # "There are only 2 rules:"
LABEL_FONT_SIZE = 44           # the numbers 0-6 under the number line
MAX_TEXT_WIDTH = 12.5         # keep text inside the 14.2-unit-wide frame


def fit_width(mobject, max_width=MAX_TEXT_WIDTH):
    """Shrink a mobject (only if needed) so it never runs off screen."""
    if mobject.width > max_width:
        mobject.scale_to_fit_width(max_width)
    return mobject


class FactorsLesson(Scene):
    def construct(self):
        # ------------------------------------------------------------------
        # Title: "Factors", title font size, centered at top
        # ------------------------------------------------------------------
        title = Tex(r"\textbf{Factors}", font_size=TITLE_FONT_SIZE)
        title.to_edge(UP, buff=0.5)  # to_edge(UP) keeps it horizontally centered

        self.play(Write(title))
        # Narration: "In this first module, you're going to learn about factors
        # and multiples, starting with factors. What is a factor? Before we talk
        # about that, let's play a quick skip-counting game."
        self.wait(WAIT_AFTER_TITLE)

        # ------------------------------------------------------------------
        # [Show:] [Number line from 0 to 6]
        # Built without include_numbers; the labels are added manually with
        # MathTex() so they can be sized and placed exactly.
        # ------------------------------------------------------------------
        number_line = NumberLine(
            x_range=[0, 6, 1],      # start, end, step
            length=10,
            include_tip=False,
            include_numbers=False,
        )
        # Sits in the lower part of the frame so the title and the rules
        # above it have room and nothing overlaps.
        number_line.shift(DOWN * 1.8)

        # One label per integer tick, placed just below the line
        labels = VGroup(*[
            MathTex(str(n), font_size=LABEL_FONT_SIZE).next_to(number_line.n2p(n), DOWN, buff=0.3)
            for n in range(0, 7)
        ])

        self.play(Create(number_line), run_time=2)
        self.play(LaggedStart(*[FadeIn(lbl, shift=UP * 0.15) for lbl in labels],
                              lag_ratio=0.15))
        self.wait(WAIT_AFTER_NUMBER_LINE)

        # ------------------------------------------------------------------
        # [Show:] There are only 2 rules: ...
        # Each line is its own Tex object so the rules can appear one at a
        # time, synced to the narration.
        # ------------------------------------------------------------------
        rules_header = Tex(r"\textbf{There are only 2 rules:}",
                           font_size=RULE_HEADER_FONT_SIZE)
        rule_1 = Tex(
            "1. We can skip-count however far we want.",
            font_size=RULE_FONT_SIZE,
        )
        rule_2 = Tex(
            "2. We have to start at 0, and we have to land exactly at 6.",
            font_size=RULE_FONT_SIZE,
        )

        # Stack the rules, left-aligned, and shrink if too wide for the frame
        rules = VGroup(rules_header, rule_1, rule_2)
        rules.arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        fit_width(rules)
        # Place the block directly under the title, between the title and
        # the number line (next_to also centers it horizontally on the title)
        rules.next_to(title, DOWN, buff=0.6)

        # Reveal the header, then each rule in turn
        self.play(FadeIn(rules_header, shift=RIGHT * 0.3))
        self.wait(WAIT_AFTER_HEADER)

        self.play(FadeIn(rule_1, shift=RIGHT * 0.3))
        self.wait(WAIT_BETWEEN_RULES)

        self.play(FadeIn(rule_2, shift=RIGHT * 0.3))
        self.wait(WAIT_BETWEEN_RULES)

        # Hold the final frame so the narration can finish
        self.wait(WAIT_AT_END)

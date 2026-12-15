"""
Module 2: Making Connections
Part 1: Tiles and Rectangles
Video 2 (everything AFTER the Square Tile Game page)

Render (Manim Community Edition):
    manim -pql module2_part1_tiling_CD2.py Module2Part1Tiling     (quick preview)
    manim -pqh module2_part1_tiling_CD2.py Module2Part1Tiling     (final quality)

Timing: each narration line is marked with "# NARRATION:" and followed by
self.wait(...) placeholders sized at roughly 2.5 words per second. Adjust the
waits once the audio is recorded.
"""

from manim import *

# --------------------------------------------------------------------------
# COLOR-BLIND FRIENDLY PALETTE (shared by every video and the website)
#   a #6FA8FF blue | b #009E73 bluish green | times / "groups of" #29EAFF cyan
#   factors #F2E15C yellow | GCF and tiles #FF7F0E orange
#   multiples #FFAABB pink | LCM #9D4EDD violet | red X #E6194B | check #66FFB2
# --------------------------------------------------------------------------
# ---- Palette (matches the intro video) ------------------------------------
A_COLOR = "#6FA8FF"       # side "a" = 8  (height)
B_COLOR = "#009E73"      # side "b" = 12 (base)
RECT_FILL = BLUE_E

# Tile colors: 1x1 white, then yellow -> orange (bigger = more orange).
# Keep these in sync with the Square Tile Game page.
TILE_COLORS = {
    1: "#FFFFFF",   # white
    2: "#F2E15C",   # factor yellow
    3: "#F9B035",   # amber (halfway)
    4: "#FF7F0E",   # GCF orange
    5: "#FF7F0E",   # GCF orange
}

# ---- Rectangle geometry (same as the intro video) --------------------------
UNIT = 0.4
ROWS, COLS = 8, 12


class Module2Part1Tiling(Scene):
    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------
    def make_gridlines(self, rect):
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

    def make_tile(self, size, row, col):
        """Square tile of side `size` whose top-left cell is (row, col)."""
        tl = self.rect.get_corner(UL)
        tile = Square(
            side_length=size * UNIT,
            fill_color=TILE_COLORS[size], fill_opacity=1,
            stroke_color=BLACK, stroke_width=1.5,
        )
        tile.move_to(tl + RIGHT * (col + size / 2) * UNIT + DOWN * (row + size / 2) * UNIT)
        return tile

    def make_tile_set(self, size):
        """All tiles of one size covering the 8 x 12 rectangle, in reading order."""
        tiles = VGroup()
        for row in range(0, ROWS, size):
            for col in range(0, COLS, size):
                tiles.add(self.make_tile(size, row, col))
        return tiles

    def make_hop(self, start, end, outward, color):
        """One curved hop arrow from start to end, bulging toward `outward`."""
        d = end - start
        cross = d[0] * outward[1] - d[1] * outward[0]
        angle = -PI / 3 if cross > 0 else PI / 3
        s = start + outward * 0.08
        e = end + outward * 0.08
        arc = ArcBetweenPoints(s, e, angle=angle, color=color, stroke_width=4)
        chord = np.linalg.norm(e - s)
        arc.add_tip(tip_length=min(0.18, 0.35 * chord))
        return arc

    def hop_arrows(self, direction, outward, hop, count, color):
        """`count` consecutive hops of `hop` units from the top-left corner."""
        tl = self.rect.get_corner(UL)
        arrows = VGroup()
        for k in range(count):
            s = tl + direction * hop * UNIT * k
            e = s + direction * hop * UNIT
            arrows.add(self.make_hop(s, e, outward, color))
        return arrows

    def hop_label(self, hop, color=WHITE):
        lab = Tex("hops of ", f"${hop}$").scale(0.9)
        lab[1].set_color(color)
        lab.move_to(self.rect.get_corner(UR) + RIGHT * 1.5 + UP * 0.3)
        return lab

    def red_x(self, point, size=0.14):
        return VGroup(
            Line(point + size * (UL), point + size * (DR)),
            Line(point + size * (UR), point + size * (DL)),
        ).set_stroke("#E6194B", width=6)

    # ------------------------------------------------------------------
    def construct(self):
        self.camera.background_color = BLACK

        # ---- Persistent scene elements (same look as the intro video) -----
        title = Text("Tiling Rectangles", weight=BOLD).scale(0.9)
        title.to_edge(UP, buff=0.4)
        underline = Line(LEFT, RIGHT).set_width(title.width + 0.6)
        underline.next_to(title, DOWN, buff=0.15).set_stroke(GREY_B, 2)

        rect = Rectangle(
            width=COLS * UNIT, height=ROWS * UNIT,
            stroke_color=WHITE, stroke_width=4,
            fill_color=RECT_FILL, fill_opacity=0.35,
        ).move_to(UP * 0.25)
        self.rect = rect
        gridlines = self.make_gridlines(rect)
        eight_label = MathTex("8", color=A_COLOR).scale(1.2).next_to(rect, LEFT, buff=0.3)
        twelve_label = MathTex("12", color=B_COLOR).scale(1.2).next_to(rect, DOWN, buff=0.3)

        self.play(
            FadeIn(VGroup(title, underline, rect, gridlines, eight_label, twelve_label)),
            run_time=0.8,
        )

        # ==================================================================
        # 1x1 tiles
        # ==================================================================
        # NARRATION: "The gridlines you see on this rectangle should tell you
        #             that 1x1 tiles can fully and evenly cover it."
        self.wait(1.5)
        self.play(gridlines.animate.set_stroke("#F2E15C", width=2.5, opacity=1), run_time=0.8)
        self.wait(0.6)
        self.play(gridlines.animate.set_stroke(WHITE, width=1, opacity=0.45), run_time=0.8)

        tiles1 = self.make_tile_set(1)
        self.play(LaggedStart(*[FadeIn(t) for t in tiles1], lag_ratio=0.03), run_time=3)
        self.wait(1.5)

        # ==================================================================
        # 2x2 tiles
        # ==================================================================
        # NARRATION: "You may have discovered that 2x2-tiles also work"
        tiles2 = self.make_tile_set(2)
        self.play(LaggedStart(*[FadeIn(t) for t in tiles2], lag_ratio=0.1), run_time=2.5)
        self.wait(1.5)

        # ==================================================================
        # 4x4 tiles
        # ==================================================================
        # NARRATION: "But for the LARGEST square tile that will cover this
        #             rectangle, we need a 4x4-tile"
        self.wait(3)
        tiles4 = self.make_tile_set(4)
        self.play(LaggedStart(*[FadeIn(t) for t in tiles4], lag_ratio=0.25), run_time=2)
        self.wait(1.5)

        # ==================================================================
        # Sidelengths that worked: 1, 2, 4
        # ==================================================================
        # NARRATION: "So the sidelengths that worked were 1, 2, and 4."
        sidelengths = Tex("Sidelengths that worked: ", "1", ", ", "2", ", ", "4").scale(1.0)
        sidelengths[1].set_color(TILE_COLORS[1])
        sidelengths[3].set_color(TILE_COLORS[2])
        sidelengths[5].set_color(TILE_COLORS[4])
        sidelengths.to_edge(DOWN, buff=0.8)
        self.play(Write(sidelengths), run_time=1.5)
        self.wait(2.5)

        # NARRATION: "You might be wondering: what makes these numbers so special?"
        special = Tex("What makes ", "1", ", ", "2", ", and ", "4", " so special?").scale(1.0)
        special[1].set_color(TILE_COLORS[1])
        special[3].set_color(TILE_COLORS[2])
        special[5].set_color(TILE_COLORS[4])
        special.move_to(sidelengths)
        self.play(FadeTransform(sidelengths, special), run_time=1)
        self.wait(3)

        # NARRATION: "The answer is that these are the common factors of 8 and 12!"
        answer = Tex(
            "Common factors of ", "$8$", " and ", "$12$", ": ", "1", ", ", "2", ", ", "4"
        ).scale(1.0)
        answer[1].set_color(A_COLOR)
        answer[3].set_color(B_COLOR)
        answer[5].set_color(TILE_COLORS[1])
        answer[7].set_color(TILE_COLORS[2])
        answer[9].set_color(TILE_COLORS[4])
        answer.move_to(special)
        self.play(FadeTransform(special, answer), run_time=1.5)
        self.play(*[Indicate(answer[k], color="#F2E15C") for k in (5, 7, 9)])
        self.wait(2.5)

        # ==================================================================
        # Closer look at the rectangle: clear tiles and text
        # ==================================================================
        # NARRATION: "But hold on, we were just talking about rectangles, how
        #             did common factors show up? Let's take a closer look at
        #             our rectangle."
        self.wait(3)
        self.play(FadeOut(tiles1), FadeOut(tiles2), FadeOut(tiles4), FadeOut(answer), run_time=1.5)
        self.wait(4)

        # ==================================================================
        # Hops along the length-12 side
        # ==================================================================
        # NARRATION: "Let's start with the longer side of length 12."
        top_edge = Line(rect.get_corner(UL), rect.get_corner(UR), color=B_COLOR, stroke_width=7)
        self.play(Create(top_edge), Indicate(twelve_label, color=B_COLOR), run_time=1)
        self.wait(3)

        # NARRATION: "Looking just at this side, we can imagine our skip-counting
        #             game from Module 1. Just like before, the hops will only
        #             work if we use factors of 12."
        self.wait(10.5)

        # NARRATION: "This means we can use hops of 1, 2, 3, 4, 6, or 12."
        # (cycle through the hop sizes one at a time so they never overlap)
        shown = None
        for h in [1, 2, 3, 4, 6, 12]:
            arrows = self.hop_arrows(RIGHT, UP, h, COLS // h, B_COLOR)
            label = self.hop_label(h, color=B_COLOR)
            group = VGroup(arrows, label)
            if shown is not None:
                self.play(FadeOut(shown), run_time=0.3)
            self.play(
                LaggedStart(*[FadeIn(a) for a in arrows], lag_ratio=0.08),
                FadeIn(label),
                run_time=0.8,
            )
            self.wait(0.5)
            shown = group
        self.wait(1)

        # ==================================================================
        # Hops of 3 on the length-8 side (they don't land)
        # ==================================================================
        # NARRATION: "But not all of these same hops will work for the other
        #             side of our rectangle."
        left_edge = Line(rect.get_corner(UL), rect.get_corner(DL), color=A_COLOR, stroke_width=7)
        self.play(
            FadeOut(shown),
            FadeOut(top_edge),
            Create(left_edge),
            eight_label.animate.shift(LEFT * 0.4),   # make room for the hop arcs
            run_time=1.2,
        )
        self.wait(4.5)

        # NARRATION: "If we choose 3, for example, our hops wouldn't land in the
        #             right place"
        arrows3 = self.hop_arrows(DOWN, LEFT, 3, 3, A_COLOR)   # 0->3, 3->6, 6->9
        label3 = self.hop_label(3, color=A_COLOR)
        self.play(FadeIn(label3), run_time=0.5)
        for a in arrows3:
            self.play(FadeIn(a), run_time=0.7)
            self.wait(0.2)
        landing = rect.get_corner(UL) + DOWN * 9 * UNIT
        miss = self.red_x(landing + RIGHT * 0.35)
        self.play(Create(miss), run_time=0.6)
        self.wait(3)

        # ==================================================================
        # A common factor (4) works on both sides
        # ==================================================================
        # NARRATION: "This doesn't work because 3 is not a factor of 8."
        self.wait(4)
        self.play(FadeOut(arrows3), FadeOut(label3), FadeOut(miss), run_time=1)

        # NARRATION: "For these hops to work along BOTH sides of this rectangle,
        #             we need to use a number that's a factor of 8 AND a factor
        #             of 12."
        self.wait(5.5)

        # NARRATION: "In other words, what we need is a common factor."
        self.wait(1.5)
        top_hop4 = self.hop_arrows(RIGHT, UP, 4, 1, B_COLOR)      # top-left -> 4 right
        left_hop4 = self.hop_arrows(DOWN, LEFT, 4, 1, A_COLOR)    # top-left -> 4 down
        self.play(FadeIn(top_hop4), FadeIn(left_hop4), FadeOut(left_edge), run_time=1.5)
        self.wait(2.5)

        # ==================================================================
        # The tile hops along both sides at once
        # ==================================================================
        # NARRATION: "What does this have to do with the square tile, you ask?"
        self.wait(4.5)

        # NARRATION: "Well, this is because our tile basically hops along both
        #             sides of our rectangle at the same time."
        # Tiles go in (row, col) in cell units; each new tile brings its hop arrow(s).
        top_all = self.hop_arrows(RIGHT, UP, 4, 3, B_COLOR)     # arrows 1, 2, 3 on top
        left_all = self.hop_arrows(DOWN, LEFT, 4, 2, A_COLOR)   # arrows 1, 2 on the left

        final_tiles = {
            (0, 0): self.make_tile(4, 0, 0),
            (4, 0): self.make_tile(4, 4, 0),
            (0, 4): self.make_tile(4, 0, 4),
            (4, 4): self.make_tile(4, 4, 4),
            (0, 8): self.make_tile(4, 0, 8),
            (4, 8): self.make_tile(4, 4, 8),
        }

        # Top-left tile (first hop arrows are already on screen)
        self.play(FadeIn(final_tiles[(0, 0)]), run_time=1.2)
        self.wait(0.4)
        # Tile below + second left-side hop
        self.play(FadeIn(final_tiles[(4, 0)]), FadeIn(left_all[1]), run_time=1.2)
        self.wait(0.4)
        # Tile to the right + second top hop
        self.play(FadeIn(final_tiles[(0, 4)]), FadeIn(top_all[1]), run_time=1.2)
        self.wait(0.4)
        # Diagonal tile (both hop arrows already shown)
        self.play(FadeIn(final_tiles[(4, 4)]), run_time=1.0)
        self.wait(0.4)
        # Remaining top-right tile + third top hop
        self.play(FadeIn(final_tiles[(0, 8)]), FadeIn(top_all[2]), run_time=1.2)
        self.wait(0.4)
        self.play(FadeIn(final_tiles[(4, 8)]), run_time=1.0)
        self.wait(1)

        # ==================================================================
        # Closing line
        # ==================================================================
        # NARRATION: "Now that we've connected tiles with common factors, go
        #             ahead and try it out with some other rectangles!"
        self.wait(7)

"""Why the harmonic series diverges (Oresme's grouping argument).

Render with
    manim -qh harmonic.py HarmonicDiverges
(-ql for a quick low-quality preview).
"""
from manim import *

PAPER = "#fbfaf7"
INK = "#1b1b1b"
MUTED = "#6b6b6b"
ACCENT = "#a8382e"
GROUP_COLOURS = ["#1b1b1b", "#555555", "#a8382e", "#1f5fbf", "#3d7a3d"]

config.background_color = PAPER
Tex.set_default(color=INK)
MathTex.set_default(color=INK)


class HarmonicDiverges(Scene):
    def construct(self):
        N = 16
        unit_h = 4.2          # height of the bar for n = 1
        bar_w = 0.62
        gap = 0.1
        base_y = -2.0
        left_x = -6.0

        # ---------- opening question ----------
        series = MathTex(
            r"\sum_{n=1}^{\infty} \frac{1}{n} = 1 + \frac{1}{2} + \frac{1}{3} + \frac{1}{4} + \cdots"
        ).scale(1.1)
        q = Tex(r"The terms shrink to $0$. Is the sum finite?", color=MUTED).scale(0.8)
        q.next_to(series, DOWN, buff=0.6)
        self.play(Write(series))
        self.play(FadeIn(q, shift=UP * 0.2))
        self.wait(1.5)
        self.play(series.animate.scale(0.75).to_edge(UP, buff=0.35), FadeOut(q))

        # ---------- bars of height 1/n ----------
        def group_of(n):
            # 1 -> 0, 2 -> 1, 3..4 -> 2, 5..8 -> 3, 9..16 -> 4
            k = 0
            while 2 ** k < n:
                k += 1
            return k

        axis = Line(
            [left_x - 0.2, base_y, 0],
            [left_x + N * (bar_w + gap) + 0.1, base_y, 0],
            color=INK, stroke_width=2,
        )
        bars, labels = VGroup(), VGroup()
        for n in range(1, N + 1):
            h = unit_h / n
            x = left_x + (n - 1) * (bar_w + gap)
            bar = Rectangle(width=bar_w, height=h, stroke_width=1.5,
                            stroke_color=INK, fill_opacity=0.85,
                            fill_color=GROUP_COLOURS[group_of(n)])
            bar.move_to([x + bar_w / 2, base_y + h / 2, 0])
            bars.add(bar)
            lab = MathTex("1" if n == 1 else rf"\tfrac{{1}}{{{n}}}", color=MUTED).scale(0.5)
            lab.next_to(bar, DOWN, buff=0.12)
            labels.add(lab)

        self.play(Create(axis))
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.12),
                  LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.12),
                  run_time=3)
        idea = Tex(r"Group the terms in blocks of $1, 1, 2, 4, 8, \dots$", color=MUTED).scale(0.7)
        idea.next_to(series, DOWN, buff=0.3)
        self.play(FadeIn(idea))
        self.wait(1)

        # ---------- lower every bar in a block to the block's smallest term ----------
        group_ranges = {2: (3, 4), 3: (5, 8), 4: (9, 16)}
        braces = VGroup()
        for k, (a, b) in group_ranges.items():
            block = VGroup(*[bars[n - 1] for n in range(a, b + 1)])
            ghosts = VGroup(*[
                bars[n - 1].copy().set_fill(opacity=0).set_stroke(MUTED, 1, opacity=0.6)
                for n in range(a, b + 1)
            ])
            self.add(ghosts)
            low_h = unit_h / b
            anims = []
            for n in range(a, b + 1):
                bar = bars[n - 1]
                target = bar.copy().stretch_to_fit_height(low_h)
                target.move_to([bar.get_center()[0], base_y + low_h / 2, 0])
                anims.append(Transform(bar, target))
            self.play(*anims, run_time=1.2)

            count = b - a + 1
            brace = Brace(VGroup(block, labels[a - 1:b]), DOWN, buff=0.08, color=GROUP_COLOURS[k])
            txt = MathTex(
                rf"\ge {count}\cdot\tfrac{{1}}{{{b}}} = \tfrac12",
                color=GROUP_COLOURS[k],
            ).scale(0.6)
            txt.next_to(brace, DOWN, buff=0.08)
            self.play(GrowFromCenter(brace), Write(txt))
            braces.add(VGroup(brace, txt))
            self.wait(0.6)

        # brace for the single 1/2
        b2 = Brace(VGroup(bars[1], labels[1]), DOWN, buff=0.08, color=GROUP_COLOURS[1])
        t2 = MathTex(r"=\tfrac12", color=GROUP_COLOURS[1]).scale(0.6).next_to(b2, DOWN, buff=0.45)
        self.play(GrowFromCenter(b2), Write(t2))
        self.wait(1)

        # ---------- conclusion ----------
        bound = MathTex(
            r"1 + \frac12 + \cdots + \frac{1}{2^k} \;\ge\; 1 + \frac{k}{2}",
        ).scale(0.85)
        bound.to_edge(RIGHT, buff=0.5).shift(UP * 1.6)
        box = SurroundingRectangle(bound, color=ACCENT, buff=0.18, corner_radius=0.08)
        self.play(FadeOut(idea))
        self.play(Write(bound), Create(box))
        self.wait(0.8)
        arrow = MathTex(r"\longrightarrow \infty \text{ as } k\to\infty", color=ACCENT).scale(0.8)
        arrow.next_to(box, DOWN, buff=0.25)
        self.play(Write(arrow))
        self.wait(1.5)

        # ---------- the punchline: divergence is very slow ----------
        everything = VGroup(axis, bars, labels, braces, b2, t2, bound, box, arrow, series)
        ghosts_left = [m for m in self.mobjects if m not in everything]
        self.play(FadeOut(everything), *[FadeOut(m) for m in ghosts_left])
        slow1 = MathTex(r"\sum_{n=1}^{\infty}\frac{1}{n} = \infty").scale(1.2)
        slow2 = Tex(r"but slowly. The partial sums first pass $10$ after $12\,367$ terms.",
                    color=MUTED).scale(0.75)
        slow2.next_to(slow1, DOWN, buff=0.5)
        self.play(Write(slow1))
        self.play(FadeIn(slow2, shift=UP * 0.2))
        self.wait(3)

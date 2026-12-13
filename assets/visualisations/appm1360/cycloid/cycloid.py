"""The cycloid: the curve traced by a point on the rim of a rolling circle.

Render with
    manim -qh cycloid.py Cycloid
(-ql for a quick low-quality preview).
"""
from manim import *
import numpy as np

PAPER = "#fbfaf7"
INK = "#1b1b1b"
MUTED = "#6b6b6b"
ACCENT = "#a8382e"
BLUE = "#1f5fbf"

config.background_color = PAPER
Tex.set_default(color=INK)
MathTex.set_default(color=INK)


class Cycloid(Scene):
    def construct(self):
        r = 0.98                       # circle radius in scene units
        x0 = -6.15                     # where the rolling starts
        ground_y = -2.5
        turns = 2

        def P(t):                      # point on the rim at angle t
            return np.array([x0 + r * (t - np.sin(t)), ground_y + r * (1 - np.cos(t)), 0])

        def C(t):                      # centre of the circle
            return np.array([x0 + r * t, ground_y + r, 0])

        # ---------- title ----------
        title = Tex("The cycloid").scale(1.1).to_edge(UP, buff=0.4)
        sub = Tex("the path of a point on the rim of a rolling wheel", color=MUTED).scale(0.7)
        sub.next_to(title, DOWN, buff=0.15)
        self.play(Write(title), FadeIn(sub))

        # ---------- ground, circle, point ----------
        ground = Line([x0 - 0.4, ground_y, 0], [x0 + r * 2 * PI * turns + 0.4, ground_y, 0],
                      color=INK, stroke_width=2)
        t = ValueTracker(0)

        wheel = always_redraw(lambda: Circle(radius=r, color=INK, stroke_width=2.5)
                              .move_to(C(t.get_value())))
        spoke = always_redraw(lambda: Line(C(t.get_value()), P(t.get_value()),
                                           color=MUTED, stroke_width=2))
        hub = always_redraw(lambda: Dot(C(t.get_value()), radius=0.04, color=INK))
        dot = always_redraw(lambda: Dot(P(t.get_value()), radius=0.08, color=ACCENT))
        trace = always_redraw(lambda: ParametricFunction(
            P, t_range=[0, max(t.get_value(), 1e-3)], color=ACCENT, stroke_width=4))

        self.play(Create(ground))
        self.play(Create(wheel), FadeIn(hub), Create(spoke), FadeIn(dot))
        self.add(trace)

        # ---------- parametric equations ----------
        eqs = MathTex(
            r"x(t) &= r\,(t - \sin t)\\ y(t) &= r\,(1 - \cos t)"
        ).scale(0.85)
        eqs.to_corner(UR, buff=0.5).shift(DOWN * 1.1)
        box = SurroundingRectangle(eqs, color=MUTED, buff=0.2, corner_radius=0.08, stroke_width=1.5)
        self.play(Write(eqs), Create(box))

        # angle readout
        t_label = always_redraw(lambda: MathTex(
            rf"t = {t.get_value() / PI:.2f}\,\pi", color=MUTED).scale(0.7)
            .next_to(box, DOWN, buff=0.2))
        self.add(t_label)

        # ---------- roll ----------
        self.play(t.animate.set_value(2 * PI), run_time=5, rate_func=linear)
        self.wait(0.4)

        # one arch: width 2 pi r, height 2r
        width = BraceBetweenPoints(P(0), P(2 * PI), DOWN, buff=0.15, color=BLUE)
        width_lab = MathTex(r"2\pi r", color=BLUE).scale(0.75).next_to(width, DOWN, buff=0.1)
        top = P(PI)
        height = DoubleArrow([top[0], ground_y, 0], top, buff=0, color=BLUE,
                             stroke_width=2.5, tip_length=0.15)
        height_lab = MathTex("2r", color=BLUE).scale(0.75).next_to(height, LEFT, buff=0.1)
        self.play(GrowFromCenter(width), Write(width_lab))
        self.play(GrowArrow(height), Write(height_lab))
        self.wait(0.6)

        self.play(t.animate.set_value(2 * PI * turns), run_time=5, rate_func=linear)
        self.wait(0.4)

        # ---------- facts about one arch ----------
        facts = VGroup(
            MathTex(r"\text{arc length of one arch} = \int_0^{2\pi}\!\sqrt{x'(t)^2 + y'(t)^2}\,dt = 8r"),
            MathTex(r"\text{area under one arch} = \int_0^{2\pi}\! y(t)\,x'(t)\,dt = 3\pi r^2"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).scale(0.72)
        facts.next_to(sub, DOWN, buff=0.35).to_edge(LEFT, buff=0.6)
        self.play(FadeOut(t_label))
        self.play(Write(facts[0]))
        self.wait(1)
        self.play(Write(facts[1]))
        self.wait(3)

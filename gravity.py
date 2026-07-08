from manim import *

class EdAnimation(Scene):
    def construct(self):
        title = Text("How Gravity Works", font_size=44, color=WHITE)
        self.play(Write(title))
        self.wait(1)
        self.play(title.animate.to_edge(UP))

        earth = Circle(radius=1, color=BLUE, fill_opacity=0.8)
        earth_label = Text("Earth", font_size=24, color=WHITE).move_to(earth)
        self.play(FadeIn(earth), Write(earth_label))
        self.wait(0.5)

        moon = Circle(radius=0.3, color=GRAY, fill_opacity=0.8)
        moon.move_to(RIGHT * 3.5)
        moon_label = Text("Moon", font_size=18, color=WHITE).move_to(moon)
        self.play(FadeIn(moon), Write(moon_label))

        gravity_arrow = Arrow(moon.get_left(), earth.get_right(), color=YELLOW)
        gravity_label = Text("Gravitational pull", font_size=20, color=YELLOW)
        gravity_label.next_to(gravity_arrow, UP)
        self.play(GrowArrow(gravity_arrow), Write(gravity_label))
        self.wait(1)

        orbit = Circle(radius=3.5, color=YELLOW, stroke_opacity=0.3)
        self.play(Create(orbit))
        self.play(MoveAlongPath(moon, orbit), run_time=4, rate_func=linear)

        insight = Text("Gravity is just mass bending space", font_size=26, color=GREEN)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(2)

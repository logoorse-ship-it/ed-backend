from manim import *

class EdAnimation(Scene):
    def construct(self):
        title = Text("How a Black Hole Forms", font_size=40, color=WHITE)
        self.play(Write(title))
        self.wait(1)
        self.play(title.animate.to_edge(UP))

        star = Circle(radius=1.5, color=YELLOW, fill_opacity=0.9)
        star_label = Text("Massive Star", font_size=24, color=WHITE).move_to(star)
        self.play(FadeIn(star), Write(star_label))
        self.wait(1)

        dying = Text("Nuclear fuel runs out...", font_size=24, color=RED)
        dying.to_edge(DOWN)
        self.play(Write(dying))
        self.play(star.animate.set_color(RED).scale(1.3), run_time=1.5)
        self.wait(0.5)

        self.play(
            star.animate.scale(0.1).set_color(BLACK).set_stroke(WHITE, width=2),
            FadeOut(star_label),
            run_time=2
        )

        event_horizon = Circle(radius=0.5, color=WHITE, fill_opacity=0)
        event_horizon.set_stroke(WHITE, width=2, opacity=0.6)
        eh_label = Text("Event Horizon", font_size=20, color=WHITE)
        eh_label.next_to(event_horizon, RIGHT)
        self.play(Create(event_horizon), Write(eh_label))

        for i in range(3):
            ring = Circle(radius=0.5 + i*0.4, color=ORANGE, fill_opacity=0)
            ring.set_stroke(ORANGE, width=1, opacity=0.4 - i*0.1)
            self.play(Create(ring), run_time=0.5)

        fact = Text("Gravity so strong not even light escapes", font_size=24, color=ORANGE)
        fact.to_edge(DOWN)
        self.play(Transform(dying, fact))
        self.wait(2)

from manim import *

class EdAnimation(Scene):
    def construct(self):
        title = Text("DNA Replication", font_size=40, color=WHITE)
        self.play(Write(title))
        self.wait(1)
        self.play(title.animate.to_edge(UP))

        strand1 = Line(LEFT*3, RIGHT*3, color=BLUE, stroke_width=6)
        strand2 = Line(LEFT*3, RIGHT*3, color=RED, stroke_width=6)
        strand2.shift(DOWN*0.5)

        label1 = Text("Original Strand", font_size=24, color=BLUE).next_to(strand1, UP)
        label2 = Text("Complementary Strand", font_size=24, color=RED).next_to(strand2, DOWN)

        self.play(Create(strand1), Write(label1))
        self.wait(0.5)
        self.play(Create(strand2), Write(label2))
        self.wait(1)

        unzip = Text("Step 1: Unzipping", font_size=28, color=YELLOW).to_edge(DOWN)
        self.play(Write(unzip))
        self.play(
            strand1.animate.shift(UP*1),
            strand2.animate.shift(DOWN*1),
            run_time=2
        )
        self.wait(1)

        new1 = Line(LEFT*3, RIGHT*3, color=GREEN, stroke_width=6).next_to(strand1, DOWN, buff=0.1)
        new2 = Line(LEFT*3, RIGHT*3, color=ORANGE, stroke_width=6).next_to(strand2, UP, buff=0.1)

        self.play(Transform(unzip, Text("Step 2: New strands form", font_size=28, color=YELLOW).to_edge(DOWN)))
        self.play(Create(new1), Create(new2), run_time=2)
        self.wait(1)

        done = Text("2 identical DNA copies created!", font_size=32, color=GREEN)
        self.play(Transform(unzip, done))
        self.wait(2)

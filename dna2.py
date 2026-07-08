from manim import *

class EdAnimation(Scene):
    def construct(self):
        title = Text("DNA Replication", font_size=48, color=WHITE)
        subtitle = Text("How your genetic code copies itself", font_size=24, color=GRAY)
        subtitle.next_to(title, DOWN)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(1)
        self.play(FadeOut(title), FadeOut(subtitle))

        axes = Axes(x_range=[0, 4, 1], y_range=[-2, 2, 1],
                   x_length=8, y_length=4, axis_config={"include_tip": False})

        strand1 = axes.plot(lambda x: np.sin(2*x), color=BLUE, stroke_width=4)
        strand2 = axes.plot(lambda x: -np.sin(2*x), color=RED, stroke_width=4)

        helix_label = Text("DNA Double Helix", font_size=28, color=WHITE).to_edge(UP)
        s1_label = Text("Strand 1", font_size=20, color=BLUE).to_edge(LEFT)
        s2_label = Text("Strand 2", font_size=20, color=RED).to_edge(LEFT).shift(DOWN*0.5)

        self.play(Write(helix_label))
        self.play(Create(strand1), Create(strand2), run_time=2)
        self.play(Write(s1_label), Write(s2_label))
        self.wait(1)

        base_pairs = VGroup()
        for i in range(1, 9):
            x = i * 0.5
            y1 = np.sin(2*x)
            y2 = -np.sin(2*x)
            p1 = axes.c2p(x, y1)
            p2 = axes.c2p(x, y2)
            pair = Line(p1, p2, color=YELLOW, stroke_width=2, stroke_opacity=0.6)
            base_pairs.add(pair)

        pair_label = Text("Base pairs hold strands together", font_size=20, color=YELLOW).to_edge(DOWN)
        self.play(Create(base_pairs), Write(pair_label), run_time=2)
        self.wait(1)

        self.play(FadeOut(pair_label))
        unzip_label = Text("Step 1: Helicase enzyme unzips the helix", font_size=22, color=GREEN).to_edge(DOWN)
        self.play(Write(unzip_label))
        self.play(
            strand1.animate.shift(UP*1.2),
            strand2.animate.shift(DOWN*1.2),
            FadeOut(base_pairs),
            run_time=2
        )
        self.wait(1)

        self.play(FadeOut(unzip_label))
        new_label = Text("Step 2: New complementary strands form", font_size=22, color=ORANGE).to_edge(DOWN)
        self.play(Write(new_label))

        new_strand1 = axes.plot(lambda x: -np.sin(2*x) + 1.2, color=GREEN, stroke_width=4)
        new_strand2 = axes.plot(lambda x: np.sin(2*x) - 1.2, color=ORANGE, stroke_width=4)

        self.play(Create(new_strand1), Create(new_strand2), run_time=2)
        self.wait(1)

        self.play(FadeOut(new_label), FadeOut(helix_label), FadeOut(s1_label), FadeOut(s2_label))
        final = Text("Result: 2 identical DNA molecules", font_size=32, color=WHITE).to_edge(UP)
        copy1 = Text("Copy 1", font_size=20, color=BLUE).shift(LEFT*3 + UP*0.5)
        copy2 = Text("Copy 2", font_size=20, color=RED).shift(RIGHT*3 + UP*0.5)
        self.play(Write(final), Write(copy1), Write(copy2))
        self.wait(2)

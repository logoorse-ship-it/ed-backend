from manim import *

class EdAnimation(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=0, theta=0)

        title = Text("DNA Replication", font_size=52, color=WHITE)
        subtitle = Text("The most important copy-paste in the universe",
                       font_size=22, color=BLUE_B)
        subtitle.next_to(title, DOWN, buff=0.3)
        self.play(Write(title), run_time=1.5)
        self.play(FadeIn(subtitle, shift=UP*0.3))
        self.wait(1.5)
        self.play(FadeOut(title), FadeOut(subtitle))

        self.set_camera_orientation(phi=75*DEGREES, theta=-90*DEGREES)

        label_top = Text("DNA Double Helix", font_size=28, color=WHITE)
        label_top.to_corner(UL)
        self.add_fixed_in_frame_mobjects(label_top)
        self.play(Write(label_top))

        helix1 = ParametricFunction(
            lambda t: np.array([np.cos(t), np.sin(t), t * 0.3]),
            t_range=[0, 4*PI],
            color=BLUE,
            stroke_width=5
        )
        helix2 = ParametricFunction(
            lambda t: np.array([np.cos(t + PI), np.sin(t + PI), t * 0.3]),
            t_range=[0, 4*PI],
            color=RED,
            stroke_width=5
        )

        base_pairs = VGroup()
        for i in range(20):
            t = i * (4*PI/20)
            p1 = np.array([np.cos(t), np.sin(t), t * 0.3])
            p2 = np.array([np.cos(t+PI), np.sin(t+PI), t * 0.3])
            pair = Line(p1, p2, color=YELLOW, stroke_width=2, stroke_opacity=0.6)
            base_pairs.add(pair)

        dots1 = VGroup()
        dots2 = VGroup()
        colors_a = [GREEN, ORANGE, PURPLE, PINK]
        for i in range(20):
            t = i * (4*PI/20)
            p1 = np.array([np.cos(t), np.sin(t), t * 0.3])
            p2 = np.array([np.cos(t+PI), np.sin(t+PI), t * 0.3])
            d1 = Dot3D(p1, radius=0.1, color=colors_a[i % 4])
            d2 = Dot3D(p2, radius=0.1, color=colors_a[(i+2) % 4])
            dots1.add(d1)
            dots2.add(d2)

        self.play(Create(helix1), Create(helix2), run_time=3)
        self.begin_ambient_camera_rotation(rate=0.15)
        self.play(Create(base_pairs), run_time=2)
        self.play(FadeIn(dots1), FadeIn(dots2), run_time=1.5)
        self.wait(2)
        self.stop_ambient_camera_rotation()

        bp_label = Text("Base pairs: A-T and G-C", font_size=22, color=YELLOW)
        bp_label.to_corner(DL)
        self.add_fixed_in_frame_mobjects(bp_label)
        self.play(Write(bp_label))
        self.wait(1.5)

        self.play(FadeOut(bp_label))
        unzip_label = Text("Step 1: Helicase enzyme unzips the helix",
                          font_size=22, color=GREEN)
        unzip_label.to_corner(DL)
        self.add_fixed_in_frame_mobjects(unzip_label)
        self.play(Write(unzip_label))

        enzyme = Dot3D(np.array([1, 0, 0]), radius=0.2, color=WHITE)
        enzyme_label = Text("Helicase", font_size=16, color=WHITE)
        enzyme_label.to_corner(UR)
        self.add_fixed_in_frame_mobjects(enzyme_label)
        self.play(FadeIn(enzyme), Write(enzyme_label))

        self.play(
            enzyme.animate.move_to(np.array([1, 0, 3.5])),
            FadeOut(base_pairs),
            helix1.animate.shift(LEFT * 1.5),
            helix2.animate.shift(RIGHT * 1.5),
            dots1.animate.shift(LEFT * 1.5),
            dots2.animate.shift(RIGHT * 1.5),
            run_time=3
        )
        self.wait(1)

        self.play(FadeOut(unzip_label), FadeOut(enzyme_label))
        new_label = Text("Step 2: DNA Polymerase builds new strands",
                        font_size=22, color=ORANGE)
        new_label.to_corner(DL)
        self.add_fixed_in_frame_mobjects(new_label)
        self.play(Write(new_label))

        new_helix1 = ParametricFunction(
            lambda t: np.array([np.cos(t+PI) - 1.5, np.sin(t+PI), t * 0.3]),
            t_range=[0, 4*PI],
            color=GREEN,
            stroke_width=5
        )
        new_helix2 = ParametricFunction(
            lambda t: np.array([np.cos(t) + 1.5, np.sin(t), t * 0.3]),
            t_range=[0, 4*PI],
            color=ORANGE,
            stroke_width=5
        )

        self.begin_ambient_camera_rotation(rate=0.1)
        self.play(Create(new_helix1), Create(new_helix2), run_time=3)
        self.wait(1)
        self.stop_ambient_camera_rotation()

        self.play(FadeOut(new_label))
        result = Text("2 perfect identical copies of DNA", font_size=28, color=WHITE)
        result.to_edge(UP)
        self.add_fixed_in_frame_mobjects(result)

        copy1_label = Text("Copy 1", font_size=20, color=BLUE)
        copy1_label.to_corner(DL)
        copy2_label = Text("Copy 2", font_size=20, color=RED)
        copy2_label.to_corner(DR)
        self.add_fixed_in_frame_mobjects(copy1_label, copy2_label)

        self.play(Write(result), Write(copy1_label), Write(copy2_label))
        self.begin_ambient_camera_rotation(rate=0.2)
        self.wait(3)
        self.stop_ambient_camera_rotation()

        fact = Text("This happens 37 trillion times in your body right now",
                   font_size=20, color=GRAY)
        fact.to_edge(DOWN)
        self.add_fixed_in_frame_mobjects(fact)
        self.play(Write(fact))
        self.wait(2)

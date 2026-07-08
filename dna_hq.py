from manim import *

class EdAnimation(MovingCameraScene):
    def construct(self):
        # ── HOOK ──────────────────────────────────────────
        hook = Text("Right now, inside every cell in your body,", 
                   font_size=32, color=WHITE)
        hook2 = Text("something extraordinary is happening.", 
                    font_size=32, color=BLUE_B)
        hook_group = VGroup(hook, hook2).arrange(DOWN, buff=0.3)
        
        self.play(Write(hook), run_time=2)
        self.play(FadeIn(hook2, shift=UP*0.2), run_time=1.5)
        self.wait(2)
        self.play(FadeOut(hook_group), run_time=1)

        # ── SETUP: THE DOUBLE HELIX ───────────────────────
        title = Text("DNA Replication", font_size=48, color=WHITE)
        subtitle = Text("How life copies itself perfectly", 
                       font_size=24, color=BLUE_B)
        title_group = VGroup(title, subtitle).arrange(DOWN, buff=0.3)
        
        self.play(Write(title), run_time=1.5)
        self.play(FadeIn(subtitle), run_time=1)
        self.wait(1.5)
        self.play(title_group.animate.scale(0.5).to_edge(UP), run_time=1.5)

        # Build helix with sine curves
        strand1 = FunctionGraph(
            lambda x: np.sin(x * 1.5) * 0.8,
            x_range=[-4, 4],
            color=BLUE,
            stroke_width=5
        )
        strand2 = FunctionGraph(
            lambda x: -np.sin(x * 1.5) * 0.8,
            x_range=[-4, 4],
            color=YELLOW,
            stroke_width=5
        )
        
        s1_label = Text("Strand 1", font_size=20, color=BLUE).next_to(strand1, UP, buff=0.3)
        s2_label = Text("Strand 2", font_size=20, color=YELLOW).next_to(strand2, DOWN, buff=0.3)

        self.play(Create(strand1), run_time=2, rate_func=smooth)
        self.play(Create(strand2), run_time=2, rate_func=smooth)
        self.play(FadeIn(s1_label), FadeIn(s2_label), run_time=1)
        self.wait(1.5)

        # Base pairs
        base_pairs = VGroup()
        for i in range(-3, 4):
            x = i * 1.0
            y1 = np.sin(x * 1.5) * 0.8
            y2 = -np.sin(x * 1.5) * 0.8
            if abs(y1 - y2) > 0.1:
                pair = Line(
                    np.array([x, y1, 0]),
                    np.array([x, y2, 0]),
                    color=GREEN,
                    stroke_width=2,
                    stroke_opacity=0.7
                )
                base_pairs.add(pair)

        bp_label = Text("Base pairs hold the strands together", 
                       font_size=22, color=GREEN).to_edge(DOWN)
        self.play(Create(base_pairs), run_time=2, rate_func=smooth)
        self.play(Write(bp_label), run_time=1)
        self.wait(2)

        # ── CORE CONCEPT: UNZIPPING ───────────────────────
        self.play(FadeOut(bp_label), run_time=0.5)
        
        step1 = Text("Step 1: Helicase unzips the helix", 
                    font_size=26, color=WHITE).to_edge(DOWN)
        self.play(Write(step1), run_time=1)

        # Camera zooms in on center
        self.play(
            self.camera.frame.animate.scale(0.7).move_to(ORIGIN),
            run_time=1.5,
            rate_func=smooth
        )
        self.wait(0.5)

        # Strands separate
        self.play(
            strand1.animate.shift(UP * 1.5),
            strand2.animate.shift(DOWN * 1.5),
            s1_label.animate.shift(UP * 1.5),
            s2_label.animate.shift(DOWN * 1.5),
            FadeOut(base_pairs),
            run_time=2.5,
            rate_func=smooth
        )
        self.wait(1)

        # Camera zooms back out
        self.play(
            self.camera.frame.animate.scale(1.4).move_to(ORIGIN),
            run_time=1.5,
            rate_func=smooth
        )

        # ── KEY INSIGHT: NEW STRANDS FORM ─────────────────
        self.play(FadeOut(step1), run_time=0.5)
        step2 = Text("Step 2: Each strand becomes a template", 
                    font_size=26, color=WHITE).to_edge(DOWN)
        self.play(Write(step2), run_time=1)

        new_strand1 = FunctionGraph(
            lambda x: -np.sin(x * 1.5) * 0.8 + 1.5,
            x_range=[-4, 4],
            color=GREEN,
            stroke_width=5
        )
        new_strand2 = FunctionGraph(
            lambda x: np.sin(x * 1.5) * 0.8 - 1.5,
            x_range=[-4, 4],
            color=GREEN,
            stroke_width=5
        )
        
        new_label1 = Text("New strand", font_size=18, color=GREEN).next_to(new_strand1, UP, buff=0.2)
        new_label2 = Text("New strand", font_size=18, color=GREEN).next_to(new_strand2, DOWN, buff=0.2)

        self.play(
            Create(new_strand1), 
            Create(new_strand2),
            run_time=3,
            rate_func=smooth
        )
        self.play(FadeIn(new_label1), FadeIn(new_label2), run_time=1)
        self.wait(2)

        # ── RECAP ─────────────────────────────────────────
        self.play(
            FadeOut(VGroup(
                strand1, strand2, new_strand1, new_strand2,
                s1_label, s2_label, new_label1, new_label2, step2
            )),
            run_time=1.5
        )
        
        self.play(
            self.camera.frame.animate.scale(1).move_to(ORIGIN),
            run_time=1
        )

        result = Text("Result: 2 perfect identical copies", 
                     font_size=36, color=WHITE)
        copy1 = Text("Copy 1 ✓", font_size=28, color=BLUE)
        copy2 = Text("Copy 2 ✓", font_size=28, color=YELLOW)
        copies = VGroup(copy1, copy2).arrange(RIGHT, buff=2)
        final_group = VGroup(result, copies).arrange(DOWN, buff=0.8)

        self.play(Write(result), run_time=1.5)
        self.play(FadeIn(copies), run_time=1)
        self.wait(1.5)

        # Surprising closing fact
        fact = Text(
            "Your body replicates 3.2 billion base pairs\nevery time a single cell divides.",
            font_size=24,
            color=GREEN,
            line_spacing=1.4
        )
        fact.to_edge(DOWN)
        self.play(Write(fact), run_time=2)
        self.wait(3)

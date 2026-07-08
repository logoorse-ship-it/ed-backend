from manim import *

class EdAnimation(MovingCameraScene):
    def construct(self):
        self.camera.background_color = BLACK
        
        # SCENE 1: Hook - Before/After
        plane_left = Polygon([-1.5, 0, 0], [-0.5, 0.5, 0], [0.5, 0.5, 0], [1.5, 0, 0], 
                             [0.5, -0.3, 0], [-0.5, -0.3, 0], color=BLUE, fill_opacity=0.7)
        plane_right = Polygon([-1.5, 0, 0], [-0.5, 0.5, 0], [0.5, 0.5, 0], [1.5, 0, 0], 
                              [0.5, -0.3, 0], [-0.5, -0.3, 0], color=BLUE, fill_opacity=0.7)
        
        plane_left.move_to(LEFT*3 + DOWN*1.5)
        plane_right.move_to(RIGHT*3 + UP*1.5)
        
        arrow_down = Arrow(start=LEFT*3 + DOWN*0.5, end=LEFT*3 + DOWN*2.5, color=RED, stroke_width=4, buff=0)
        arrow_up = Arrow(start=RIGHT*3 + DOWN*1.5, end=RIGHT*3 + UP*1.5, color=GREEN, stroke_width=4, buff=0)
        
        label_before = Text("Stationary", font_size=48, color=WHITE).move_to(LEFT*3 + UP*2.5)
        label_after = Text("Airborne", font_size=48, color=WHITE).move_to(RIGHT*3 + UP*2.5)
        
        self.play(FadeIn(plane_left), FadeIn(arrow_down), FadeIn(label_before), run_time=1.5)
        self.wait(1)
        self.play(FadeIn(plane_right), FadeIn(arrow_up), FadeIn(label_after), run_time=1.5)
        self.wait(1)
        
        if self.mobjects:
            self.play(FadeOut(*self.mobjects), run_time=0.5)
        
        # SCENE 2: Setup - Wing with particle flow
        wing = Polygon([-1, -0.3, 0], [1, -0.3, 0], [1.2, 0.3, 0], [-1.2, 0.5, 0], color=BLUE, fill_opacity=0.6)
        wing.move_to(DOWN*0.5)
        
        particles_in = VGroup(*[Dot(radius=0.08, color=YELLOW) for _ in range(6)])
        particles_in.arrange(DOWN, buff=0.4).move_to(LEFT*3 + UP*0.2)
        
        self.play(FadeIn(wing), run_time=1)
        self.play(FadeIn(particles_in), run_time=0.8)
        self.wait(0.5)
        
        self.play(particles_in.animate.shift(RIGHT*4), run_time=2, rate_func=linear)
        self.wait(0.5)
        
        if self.mobjects:
            self.play(FadeOut(*self.mobjects), run_time=0.5)
        
        # SCENE 3: Core Concept - Force vectors
        wing2 = Polygon([-1, -0.3, 0], [1, -0.3, 0], [1.2, 0.3, 0], [-1.2, 0.5, 0], color=BLUE, fill_opacity=0.6)
        wing2.move_to(UP*0)
        
        arrow_down_force = Arrow(start=[0, -1.5, 0], end=[0, -0.5, 0], color=RED, stroke_width=5, buff=0)
        arrow_up_force = Arrow(start=[0, 0.3, 0], end=[0, 1.8, 0], color=GREEN, stroke_width=5, buff=0)
        
        label_action = Text("Air pushed down", font_size=40, color=WHITE).move_to(DOWN*2.5)
        label_reaction = Text("Wing pushed up", font_size=40, color=WHITE).move_to(UP*2.3)
        
        self.play(FadeIn(wing2), run_time=1)
        self.play(GrowArrow(arrow_down_force), FadeIn(label_action), run_time=1.5)
        self.wait(0.5)
        self.play(GrowArrow(arrow_up_force), FadeIn(label_reaction), run_time=1.5)
        self.wait(1)
        
        if self.mobjects:
            self.play(FadeOut(*self.mobjects), run_time=0.5)
        
        # SCENE 4: Key Insight - Pressure zones
        wing3 = Polygon([-0.8, -0.2, 0], [0.8, -0.2, 0], [1, 0.35, 0], [-1.1, 0.5, 0], color=BLUE, fill_opacity=0.7)
        wing3.move_to(UP*0.2)
        
        pressure_high = Rectangle(width=3, height=1.2, color=RED, fill_opacity=0.4, stroke_width=3)
        pressure_high.move_to(DOWN*1.2)
        
        pressure_low = Rectangle(width=3, height=1.2, color=BLUE, fill_opacity=0.4, stroke_width=3)
        pressure_low.move_to(UP*1.5)
        
        label_low = Text("Lower Pressure", font_size=40, color=BLUE).move_to(UP*2.2)
        label_high = Text("Higher Pressure", font_size=40, color=RED).move_to(DOWN*2)
        
        self.play(FadeIn(wing3), run_time=1)
        self.play(FadeIn(pressure_low), FadeIn(label_low), run_time=1.5)
        self.wait(0.5)
        self.play(FadeIn(pressure_high), FadeIn(label_high), run_time=1.5)
        self.wait(1)
        
        self.play(pressure_low.animate.set_fill(opacity=0.7), pressure_high.animate.set_fill(opacity=0.7), run_time=1.5)
        self.wait(1)
from manim import *

class Test(Scene):
    def construct(self):
        text = Text("Ed — Ask anything. See everything.", color=WHITE)
        self.play(Write(text))
        self.wait(2)

import anthropic
import subprocess
import os
import sys
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic()

# ── STEP 1: Plan the MECHANISM, not just a list of scenes ──
OUTLINE_PROMPT = """You are a 3Blue1Brown-style science communicator. Your job is NOT to describe pretty visuals — it's to identify the actual cause-and-effect mechanism behind the answer, and plan how to make that mechanism visible.

For the given question, do this:

1. First, in one sentence, state the CORE MECHANISM: what causes what. (e.g. "Air moves faster over the curved top of a wing, lowering pressure there, so higher pressure below pushes the wing up.")

2. Then break that mechanism into 4-5 scenes. For EACH scene, specify:
   - CAUSE: what changes or acts first
   - EFFECT: what happens as a result
   - VISUAL DEVICE: exactly how this will be shown so the cause→effect link is visible on screen. Choose from: flowing particles/dots, a force vector (arrow) that grows/shrinks with magnitude, a before/after side-by-side comparison, a quantity that visibly increases/decreases, or a highlighted region that changes color/size in response to the cause.
   - LAYOUT: where on screen this happens — use the full canvas (top/bottom/left/right/center), not just a single horizontal line. Specify vertical position too.

Do NOT describe static labeled shapes. Every scene must show something CHANGING as a direct result of something else changing. If a scene doesn't show a cause producing an effect, redo it.

Format exactly like this:
CORE MECHANISM: [one sentence]

SCENE 1 (Hook): CAUSE: [...] EFFECT: [...] VISUAL DEVICE: [...] LAYOUT: [...]
SCENE 2 (Setup): CAUSE: [...] EFFECT: [...] VISUAL DEVICE: [...] LAYOUT: [...]
SCENE 3 (Core Concept): CAUSE: [...] EFFECT: [...] VISUAL DEVICE: [...] LAYOUT: [...]
SCENE 4 (Key Insight): CAUSE: [...] EFFECT: [...] VISUAL DEVICE: [...] LAYOUT: [...]
SCENE 5 (Surprising Fact): CAUSE: [...] EFFECT: [...] VISUAL DEVICE: [...] LAYOUT: [...]"""

# ── STEP 2: Turn the mechanism-driven outline into real Manim code ──
CODE_PROMPT = """You are an expert Manim animator. Convert the given cause-and-effect outline into a complete Manim Python script that makes each mechanism visually obvious.

STRICT RULES:
- from manim import * at the top
- Class name: EdAnimation
- Use MovingCameraScene not Scene
- Duration: 60-90 seconds total, matching the 5 scenes given
- Use rate_func=smooth on all animations
- Use VGroup with .arrange() for grouping, never manual coordinates
- Color palette ONLY: WHITE BLUE YELLOW GREEN RED
- Use Transform between ideas, never FadeOut then FadeIn
- Every self.play() must have explicit run_time
- Minimum 5 self.wait() calls
- Use Text() not MathTex() unless showing real equations
- Maximum 130 lines of code
- Keep the total script concise enough to finish completely — prioritize finishing all 5 scenes over adding extra visual detail to any single scene
- Return ONLY raw Python code, zero markdown, zero backticks, zero explanation
- NEVER call run_time as an argument on .shift(), .move_to(), .rotate(), or any Mobject method directly — run_time only belongs inside self.play(...)
- Use obj.animate.shift(...) inside self.play() for any movement
- CRITICAL: every coordinate/point must have exactly 3 numbers (x, y, z) — always end points with 0 for 2D, e.g. use [-2, 0, 0] never [-2, 0]. This applies to Polygon points, move_to, and any raw coordinate list.
- CRITICAL: for put_start_and_end_on() and any Arrow start/end points, always use full 3D vectors like ORIGIN, UP*2, LEFT*3, or explicit [x, y, 0] — never a 2-value coordinate like [x, y] or a bare number
- CRITICAL: before starting each new scene section (except the very first), clear the previous one first with: if self.mobjects: self.play(FadeOut(*self.mobjects), run_time=0.5) — this guards against calling FadeOut with nothing on screen, which crashes. Never let text or shapes from one scene overlap with the next.
- Every scene must show a CAUSE producing an EFFECT using the specified VISUAL DEVICE — do not just draw a static shape with a label
- CRITICAL — USE THE FULL 2D CANVAS: do not place everything on one horizontal line through the center. Actively use UP, DOWN, LEFT, RIGHT, and diagonal positions (UP+LEFT, DOWN+RIGHT, etc). Stack elements vertically when comparing things. Position labels above/below rather than only beside. Vary vertical height between scenes so the video doesn't feel flat.
- CRITICAL: objects must fill a meaningful portion of the frame, not cluster tiny in the middle of empty space. Text font_size should be 40-64 for main labels. Shapes should be at least 2-3 units across. Dots should be radius 0.08-0.12, never smaller.
- Do not set self.camera.frame.height manually — leave the default frame size and instead make objects large enough to fill it naturally
- Vary the wing/object shape slightly between scenes (different scale, rotation, or added detail like a curved top using Arc) so scenes feel distinct, not like the same shape copy-pasted five times
- Use stroke_width=4 or higher on lines and arrows so they read clearly against the black background, not thin/faint

Match these patterns for showing cause-and-effect, based on the VISUAL DEVICE specified per scene:

PATTERN — flowing particles (use for anything involving flow, movement, speed comparison):
    dots = VGroup(*[Dot(radius=0.05, color=BLUE) for _ in range(8)])
    dots.arrange(RIGHT, buff=0.3).move_to(UP*1.5)
    self.play(FadeIn(dots), run_time=0.5)
    self.play(dots.animate.shift(RIGHT*4), run_time=1.5, rate_func=linear)

PATTERN — force vector that grows with magnitude:
    arrow = Arrow(start=ORIGIN, end=UP*0.5, color=YELLOW, buff=0)
    self.play(GrowArrow(arrow), run_time=1)
    self.play(arrow.animate.put_start_and_end_on(ORIGIN, UP*2), run_time=1.5)

PATTERN — before/after comparison, stacked vertically:
    before = VGroup(Circle(radius=0.5, color=BLUE), Text("Before", font_size=24)).arrange(DOWN)
    after = VGroup(Circle(radius=1.0, color=RED), Text("After", font_size=24)).arrange(DOWN)
    before.move_to(UP*1.5)
    after.move_to(DOWN*1.5)
    self.play(FadeIn(before), run_time=1)
    self.play(FadeIn(after), run_time=1)

PATTERN — quantity that visibly grows/shrinks in response to a cause:
    bar = Rectangle(width=0.5, height=1, color=GREEN, fill_opacity=0.8)
    bar.move_to(DOWN*1)
    self.play(Create(bar), run_time=1)
    self.play(bar.animate.stretch_to_fit_height(3).move_to(DOWN*0.5), run_time=1.5)

PATTERN — staggered reveal, using full width and varied height:
    words = VGroup(*[Text(w, font_size=40) for w in ["a", "b", "c"]])
    words.arrange(RIGHT, buff=0.4)
    words.move_to(UP*2)
    self.play(LaggedStartMap(FadeIn, words, shift=0.5*UP, lag_ratio=0.25), run_time=2)

PATTERN — diagonal/multi-axis positioning for comparing multiple things at once:
    top_left = Circle(color=BLUE).move_to(UP*2 + LEFT*3)
    bottom_right = Square(color=RED).move_to(DOWN*2 + RIGHT*3)
    self.play(FadeIn(top_left), FadeIn(bottom_right), run_time=1.5)
"""


def get_outline(question):
    print(f"\nGenerating: {question}")
    print("Step 1/2 — Claude identifying the mechanism...")

    response = client.messages.create(
        model="claude-sonnet-5",
        max_tokens=1200,
        system=OUTLINE_PROMPT,
        messages=[{"role": "user", "content": f"Question: {question}"}]
    )
    outline = next(block.text for block in response.content if block.type == "text").strip()
    print("Outline ready:\n" + outline + "\n")
    return outline


def get_code(question, outline):
    print("Step 2/2 — Claude writing the Manim script...")

    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=6000,
        system=CODE_PROMPT,
        messages=[{
            "role": "user",
            "content": f"Question: {question}\n\nOutline to follow:\n{outline}"
        }]
    )
    code = next(block.text for block in response.content if block.type == "text").strip()

    if code.startswith("```"):
        code = code.split("```")[1]
        if code.startswith("python"):
            code = code[len("python"):]
        code = code.strip()

    return code


def generate_and_render(question):
    outline = get_outline(question)
    code = get_code(question, outline)

    print("Script generated")

    script_path = os.path.join(os.getcwd(), "ed_output.py")
    with open(script_path, "w") as f:
        f.write(code)

    print("Rendering...")
    result = subprocess.run([
        "manim", "-pql", script_path, "EdAnimation"
    ], capture_output=True, text=True)

    if result.returncode == 0:
        print("Done! Video playing.")
    else:
        print("Error:")
        print(result.stderr[-800:])


if __name__ == "__main__":
    if len(sys.argv) > 1:
        question = " ".join(sys.argv[1:])
    else:
        question = input("What do you want to learn? ")
    generate_and_render(question)
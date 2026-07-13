from flask import Flask, jsonify, request, send_file
from flask_cors import CORS
import anthropic
import openai
import subprocess
import os
import uuid
import threading
import requests
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

client = anthropic.Anthropic()
openai_client = openai.OpenAI()
ELEVENLABS_API_KEY = os.environ.get("ELEVENLABS_API_KEY")
VOICE_ID = "EST9Ui6982FZPSi7gCHi"

jobs = {}
cache = {}

OUTLINE_PROMPT = """You are a 3Blue1Brown-style science communicator. Your job is NOT to describe pretty visuals — it's to identify the actual cause-and-effect mechanism behind the answer, and plan how to make that mechanism visible.

For the given question, do this:

1. First, in one sentence, state the CORE MECHANISM: what causes what.

2. Then break that mechanism into 4-5 scenes. For EACH scene, specify:
   - CAUSE: what changes or acts first
   - EFFECT: what happens as a result
   - VISUAL DEVICE: exactly how this will be shown so the cause→effect link is visible on screen. Choose from: flowing particles/dots, a force vector (arrow) that grows/shrinks with magnitude, a before/after side-by-side comparison, a quantity that visibly increases/decreases, or a highlighted region that changes color/size in response to the cause.
   - LAYOUT: where on screen this happens — use the full canvas (top/bottom/left/right/center), not just a single horizontal line. Specify vertical position too.

Do NOT describe static labeled shapes. Every scene must show something CHANGING as a direct result of something else changing.

Format exactly like this:
CORE MECHANISM: [one sentence]

SCENE 1 (Hook): CAUSE: [...] EFFECT: [...] VISUAL DEVICE: [...] LAYOUT: [...]
SCENE 2 (Setup): CAUSE: [...] EFFECT: [...] VISUAL DEVICE: [...] LAYOUT: [...]
SCENE 3 (Core Concept): CAUSE: [...] EFFECT: [...] VISUAL DEVICE: [...] LAYOUT: [...]
SCENE 4 (Key Insight): CAUSE: [...] EFFECT: [...] VISUAL DEVICE: [...] LAYOUT: [...]
SCENE 5 (Surprising Fact): CAUSE: [...] EFFECT: [...] VISUAL DEVICE: [...] LAYOUT: [...]"""

NARRATION_PROMPT = """You are a science communicator writing spoken narration for a short educational video.

Given the question and the scene outline below, write a natural-sounding spoken script, 3-5 sentences, that a narrator would read aloud while watching the video. Match the pacing to the scenes — it should take roughly 60-90 seconds to read aloud at a natural pace.

Return ONLY the narration text, no scene labels, no markdown, no stage directions — just the words to be spoken."""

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
- Maximum 150 lines of code
- Return ONLY raw Python code, zero markdown, zero backticks, zero explanation
- NEVER call run_time as an argument on .shift(), .move_to(), .rotate(), or any Mobject method directly — run_time only belongs inside self.play(...)
- Use obj.animate.shift(...) inside self.play() for any movement
- CRITICAL: never place an .animate call (e.g. obj.animate.shift(...)) inside a VGroup(...), list, or any container — .animate builders can ONLY be used directly inside self.play(...), nowhere else
- CRITICAL: every coordinate/point must have exactly 3 numbers (x, y, z) — always end points with 0 for 2D, e.g. use [-2, 0, 0] never [-2, 0]. This applies to Polygon points, move_to, and any raw coordinate list.
- CRITICAL: for put_start_and_end_on() and any Arrow start/end points, always use full 3D vectors like ORIGIN, UP*2, LEFT*3, or explicit [x, y, 0] — never a 2-value coordinate like [x, y] or a bare number
- CRITICAL: before starting each new scene section (except the very first), clear the previous one first with: if self.mobjects: self.play(FadeOut(*self.mobjects), run_time=0.5) — this guards against calling FadeOut with nothing on screen, which crashes. Never let text or shapes from one scene overlap with the next.
- CRITICAL: labels must never overlap the shape they describe. Always position text with next_to(shape, UP, buff=0.3) or next_to(shape, DOWN, buff=0.3) — never use .move_to() to place text at the same location as a shape.
- CRITICAL: this is a hard requirement, not a suggestion — sum every run_time and self.wait() value in your response before finalizing, and if the total is under 60 seconds, go back and increase wait times and run_times until it reaches at least 60 seconds. A video under 60 seconds is a FAILED response.
- Every scene must show a CAUSE producing an EFFECT using the specified VISUAL DEVICE — do not just draw a static shape with a label
- CRITICAL — USE THE FULL 2D CANVAS: do not place everything on one horizontal line through the center. Actively use UP, DOWN, LEFT, RIGHT, and diagonal positions. Stack elements vertically when comparing things. Vary vertical height between scenes so the video doesn't feel flat.
- CRITICAL: objects must fill a meaningful portion of the frame. Text font_size should be 40-64 for main labels. Shapes should be at least 2-3 units across. Dots should be radius 0.08-0.12, never smaller.
- Do not set self.camera.frame.height manually — leave the default frame size and instead make objects large enough to fill it naturally
- Use stroke_width=4 or higher on lines and arrows so they read clearly against the black background

Match these patterns for showing cause-and-effect, based on the VISUAL DEVICE specified per scene:

PATTERN — flowing particles:
    dots = VGroup(*[Dot(radius=0.1, color=BLUE) for _ in range(8)])
    dots.arrange(RIGHT, buff=0.3).move_to(UP*1.5)
    self.play(FadeIn(dots), run_time=0.5)
    self.play(dots.animate.shift(RIGHT*4), run_time=1.5, rate_func=linear)

PATTERN — force vector that grows with magnitude:
    arrow = Arrow(start=ORIGIN, end=UP*0.5, color=YELLOW, buff=0, stroke_width=6)
    self.play(GrowArrow(arrow), run_time=1)
    self.play(arrow.animate.put_start_and_end_on(ORIGIN, UP*2), run_time=1.5)

PATTERN — before/after comparison, stacked vertically, labels offset:
    circle = Circle(radius=0.5, color=BLUE)
    label = Text("Before", font_size=32)
    label.next_to(circle, DOWN, buff=0.3)
    before = VGroup(circle, label)
    before.move_to(UP*1.5)
    self.play(FadeIn(before), run_time=1)

PATTERN — quantity that visibly grows/shrinks:
    bar = Rectangle(width=0.5, height=1, color=GREEN, fill_opacity=0.8, stroke_width=4)
    bar.move_to(DOWN*1)
    self.play(Create(bar), run_time=1)
    self.play(bar.animate.stretch_to_fit_height(3).move_to(DOWN*0.5), run_time=1.5)

PATTERN — diagonal/multi-axis positioning:
    top_left = Circle(color=BLUE).move_to(UP*2 + LEFT*3)
    bottom_right = Square(color=RED).move_to(DOWN*2 + RIGHT*3)
    self.play(FadeIn(top_left), FadeIn(bottom_right), run_time=1.5)
"""


def get_text(response):
    return next(block.text for block in response.content if block.type == "text").strip()


def generate_narration_audio(text, output_path):
    response = requests.post(
        f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}",
        headers={
            "xi-api-key": ELEVENLABS_API_KEY,
            "Content-Type": "application/json"
        },
        json={
            "text": text,
            "model_id": "eleven_turbo_v2_5",
            "voice_settings": {"stability": 0.5, "similarity_boost": 0.75}
        }
    )
    if response.status_code == 200:
        with open(output_path, "wb") as f:
            f.write(response.content)
        return True
    else:
        print("ElevenLabs error:", response.status_code, response.text[:300])
        return False


def run_job(job_id, question):
    try:
        jobs[job_id] = {"status": "planning"}

        outline_response = openai_client.chat.completions.create(
            model="gpt-5.5",
            max_completion_tokens=3000,
            messages=[
                {"role": "system", "content": OUTLINE_PROMPT},
                {"role": "user", "content": f"Question: {question}"}
            ]
        )
        outline = outline_response.choices[0].message.content.strip()
        if not outline:
            raise ValueError("OpenAI returned empty outline")

        jobs[job_id]["status"] = "generating"

        code_response = openai_client.chat.completions.create(
            model="gpt-5.5",
            max_completion_tokens=12000,
            messages=[
                {"role": "system", "content": CODE_PROMPT},
                {"role": "user", "content": f"Question: {question}\n\nOutline to follow:\n{outline}"}
            ]
        )
        code = code_response.choices[0].message.content.strip()
        if not code:
            raise ValueError("OpenAI returned empty code")

        if code.startswith("```"):
            code = code.split("```")[1]
            if code.startswith("python"):
                code = code[len("python"):]
            code = code.strip()

        jobs[job_id]["status"] = "narrating"

        narration_response = openai_client.chat.completions.create(
            model="gpt-4o-mini",
            max_tokens=500,
            messages=[
                {"role": "system", "content": NARRATION_PROMPT},
                {"role": "user", "content": f"Question: {question}\n\nOutline:\n{outline}"}
            ]
        )
        narration_text = narration_response.choices[0].message.content.strip()

        narration_path = f"/tmp/narration_{job_id}.mp3"
        narration_ok = generate_narration_audio(narration_text, narration_path)

        jobs[job_id]["status"] = "rendering"

        script_path = f"/tmp/{job_id}.py"
        with open(script_path, "w") as f:
            f.write(code)

        result = subprocess.run([
            "manim", "-ql", "--media_dir", f"/tmp/media_{job_id}",
            script_path, "EdAnimation"
        ], capture_output=True, text=True, timeout=300)

        video_path = f"/tmp/media_{job_id}/videos/{job_id}/480p15/EdAnimation.mp4"

        if result.returncode == 0 and os.path.exists(video_path):
            jobs[job_id] = {
                "status": "done",
                "path": video_path,
                "narration_path": narration_path if narration_ok else None
            }
            cache[question] = jobs[job_id]
        else:
            jobs[job_id] = {"status": "error", "error": result.stderr[-500:]}
    except Exception as e:
        jobs[job_id] = {"status": "error", "error": str(e)}


@app.route("/ask", methods=["POST"])
def ask():
    question = request.json.get("question", "")
    if not question:
        return jsonify({"error": "No question"}), 400

    if question in cache and os.path.exists(cache[question]["path"]):
        job_id = "cached_" + str(uuid.uuid4())[:8]
        jobs[job_id] = cache[question]
        return jsonify({"job_id": job_id, "cached": True})

    job_id = str(uuid.uuid4())[:8]
    thread = threading.Thread(target=run_job, args=(job_id, question))
    thread.start()
    return jsonify({"job_id": job_id, "cached": False})


@app.route("/status/<job_id>")
def status(job_id):
    return jsonify(jobs.get(job_id, {"status": "not_found"}))


@app.route("/video/<job_id>")
def video(job_id):
    job = jobs.get(job_id)
    if job and job["status"] == "done":
        return send_file(job["path"], mimetype="video/mp4")
    return jsonify({"error": "Not ready"}), 404


@app.route("/narration/<job_id>")
def narration(job_id):
    job = jobs.get(job_id)
    if job and job.get("narration_path") and os.path.exists(job["narration_path"]):
        return send_file(job["narration_path"], mimetype="audio/mpeg")
    return jsonify({"error": "Not available"}), 404


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5001))
    app.run(host="0.0.0.0", port=port, debug=False)
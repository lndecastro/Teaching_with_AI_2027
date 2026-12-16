"""Draw the figures of the Teaching with AI 2027 book in the AI Literacy 2027 visual style.

Requires cairocffi and the Inter font. Edit the text here and re-run, rather than editing the PNGs.

Usage: python scripts/draw_figures.py book/images
"""
import sys
import cairocffi as cairo

OUT = sys.argv[1]
S = 2  # render scale for crisp output

INK = (0.12, 0.16, 0.22)
MUTED = (0.36, 0.40, 0.46)
AXIS = (0.33, 0.38, 0.45)
PAL = {
    "blue": ((0.89, 0.93, 0.97), (0.18, 0.43, 0.64)),
    "green": ((0.88, 0.94, 0.91), (0.16, 0.49, 0.36)),
    "orange": ((0.98, 0.90, 0.87), (0.76, 0.25, 0.05)),
    "purple": ((0.94, 0.90, 0.98), (0.49, 0.23, 0.93)),
    "grey": ((0.94, 0.95, 0.96), (0.55, 0.58, 0.62)),
}


AXIS = (0.33, 0.38, 0.45)
PAL = {
    "blue": ((0.89, 0.93, 0.97), (0.18, 0.43, 0.64)),
    "green": ((0.88, 0.94, 0.91), (0.16, 0.49, 0.36)),
    "orange": ((0.98, 0.90, 0.87), (0.76, 0.25, 0.05)),
    "purple": ((0.94, 0.90, 0.98), (0.49, 0.23, 0.93)),
    "grey": ((0.94, 0.95, 0.96), (0.55, 0.58, 0.62)),
}


def surface(w, h):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w * S, h * S)
    c = cairo.Context(surf)
    c.scale(S, S)
    c.set_source_rgb(1, 1, 1)
    c.paint()
    return surf, c


def font(c, size, weight="normal", italic=False):
    c.select_font_face("Inter", cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL,
                       cairo.FONT_WEIGHT_BOLD if weight == "bold" else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)


def wrap(c, text, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if c.text_extents(trial)[4] <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(c, text, x, y, width, size, color=INK, weight="normal", italic=False,
               align="center", lh=1.3):
    font(c, size, weight, italic)
    c.set_source_rgb(*color)
    lines = wrap(c, text, width)
    for i, line in enumerate(lines):
        adv = c.text_extents(line)[4]
        tx = x + (width - adv) / 2 if align == "center" else x
        c.move_to(tx, y + size + i * size * lh)
        c.show_text(line)
    return len(lines) * size * lh


def rrect(c, x, y, w, h, r=10):
    c.new_path()
    c.arc(x + w - r, y + r, r, -1.5708, 0)
    c.arc(x + w - r, y + h - r, r, 0, 1.5708)
    c.arc(x + r, y + h - r, r, 1.5708, 3.1416)
    c.arc(x + r, y + r, r, 3.1416, 4.7124)
    c.close_path()


def box(c, x, y, w, h, color, lw=2.0, r=10):
    fill, stroke = PAL[color]
    rrect(c, x, y, w, h, r)
    c.set_source_rgb(*fill)
    c.fill_preserve()
    c.set_source_rgb(*stroke)
    c.set_line_width(lw)
    c.stroke()


def title(c, t, sub=None):
    text_block(c, t, 40, 22, 2000, 26, INK, "bold", align="left")
    if sub:
        text_block(c, sub, 40, 62, 2000, 16, MUTED, align="left")


def arrow(c, x0, y0, x1, y1, color=AXIS, lw=2.0):
    import math
    c.set_source_rgb(*color)
    c.set_line_width(lw)
    c.move_to(x0, y0)
    c.line_to(x1, y1)
    c.stroke()
    a = math.atan2(y1 - y0, x1 - x0)
    c.move_to(x1, y1)
    c.line_to(x1 - 10 * math.cos(a - 0.4), y1 - 10 * math.sin(a - 0.4))
    c.line_to(x1 - 10 * math.cos(a + 0.4), y1 - 10 * math.sin(a + 0.4))
    c.close_path()
    c.fill()


def dual_pillar(fname="DualPillarFramework2027.png"):
    w, h = 1500, 900
    surf, c = surface(w, h)
    title(c, "The Dual Pillar Framework, 2027 Edition",
          "Two pillars on a common foundation, joined by the capstone portfolio")

    # Capstone (top)
    box(c, 120, 105, 1260, 80, "purple")
    text_block(c, "Capstone: the AI-Enhanced Course Portfolio", 120, 117, 1260, 20, INK, "bold")
    text_block(c, "Pedagogical Integration Plan + Course Ecosystem and Workflow, assessed with one rubric",
               120, 147, 1260, 15, MUTED)

    # Pillar 1
    px, py, pw, ph = 120, 215, 580, 520
    box(c, px, py, pw, ph, "green")
    text_block(c, "Part 2 — Pedagogical Integration", px, py + 14, pw, 21, INK, "bold")
    text_block(c, "How learning is designed when AI is present (Modules 6–12)", px, py + 46, pw, 15, MUTED)
    principles = ["6  Intentional Role Definition", "7  Progressive Integration", "8  Productive Friction",
                  "9  Prompt and Delegation Literacy", "10  Verification-First Learning",
                  "11  Hybrid Assessment", "12  Transparency, Ethics, and Accountability"]
    for i, p in enumerate(principles):
        y = py + 88 + i * 60
        box(c, px + 40, y, pw - 80, 46, "grey", lw=1.4, r=8)
        text_block(c, p, px + 60, y + 13, pw - 120, 16, INK, align="left")

    # Pillar 2
    qx = 800
    box(c, qx, py, pw, ph, "blue")
    text_block(c, "Part 3 — Instrumental Augmentation", qx, py + 14, pw, 21, INK, "bold")
    text_block(c, "How AI supports the teaching workflow (Modules 13–21)", qx, py + 46, pw, 15, MUTED)
    box(c, qx + 40, py + 88, pw - 80, 96, "grey", lw=1.4, r=8)
    text_block(c, "Course ecosystem (Modules 13–14)", qx + 40, py + 98, pw - 80, 16, INK, "bold")
    text_block(c, "AI Workspace · Personalized Assistants and the Course AI Tutor · agents · skills",
               qx + 60, py + 128, pw - 120, 15, INK)
    phases = ["A  Planning (15)", "B  Class design (16)", "C  Assignments (17)", "D  Delivery (18)",
              "E  Student support (19)", "F  Assessment, feedback (20)", "G  Reflection (21)"]
    for i, p in enumerate(phases):
        col, row = i % 2, i // 2
        x = qx + 40 + col * 255
        y = py + 214 + row * 70
        box(c, x, y, 245, 52, "grey", lw=1.4, r=8)
        text_block(c, p, x + 14, y + 16, 225, 15, INK, align="left")

    # Link between pillars
    arrow(c, px + pw + 10, py + ph / 2, qx - 10, py + ph / 2)
    arrow(c, qx - 10, py + ph / 2 + 30, px + pw + 10, py + ph / 2 + 30)
    text_block(c, "Pedagogical", px + pw + 5, py + ph / 2 - 46, 100, 13, MUTED)
    text_block(c, "lens", px + pw + 5, py + ph / 2 - 28, 100, 13, MUTED)

    # Foundation
    box(c, 120, 765, 1260, 95, "orange")
    text_block(c, "Part 1 — AI Foundations (Modules 1–5, shared with AI Literacy 2027)", 120, 777, 1260, 20, INK, "bold")
    text_block(c, "Ethics and responsible AI · prompt engineering · context engineering · AI agents · models and tools, "
               "each with a TwAI Practice page", 140, 809, 1220, 15, MUTED)

    surf.write_to_png(f"{OUT}/{fname}")


def workflow(fname="TeachingWorkflow2027.png"):
    w, h = 1700, 600
    surf, c = surface(w, h)
    title(c, "The AI-Enhanced Teaching Workflow",
          "Seven phases, each supported by the course ecosystem and supervised by the instructor")
    phases = [
        ("A", "Planning", "Module 15", "Outcomes, learners, AI policy, syllabus, AI integration map"),
        ("B", "Class design", "Module 16", "Sessions, materials, interactive artifacts, validation"),
        ("C", "Assignments", "Module 17", "AI-integration categories, authentic tasks, rubrics"),
        ("D", "Delivery", "Module 18", "Active learning, AI in the classroom, live checks"),
        ("E", "Student support", "Module 19", "Course AI Tutor, study resources, early support"),
        ("F", "Assessment and feedback", "Module 20", "Supervised feedback, calibration, integrity review"),
        ("G", "Reflection", "Module 21", "Ecosystem evaluation, improvement log, revision"),
    ]
    bw, gap, x0, y0, bh = 200, 32, 60, 120, 250
    for i, (letter, name, mod, tasks) in enumerate(phases):
        x = x0 + i * (bw + gap)
        box(c, x, y0, bw, bh, "blue")
        text_block(c, letter, x, y0 + 14, bw, 30, (0.18, 0.43, 0.64), "bold")
        text_block(c, name, x + 10, y0 + 62, bw - 20, 18, INK, "bold")
        text_block(c, mod, x, y0 + 128, bw, 14, MUTED)
        text_block(c, tasks, x + 16, y0 + 158, bw - 32, 14, INK)
        if i < len(phases) - 1:
            arrow(c, x + bw + 4, y0 + bh / 2, x + bw + gap - 4, y0 + bh / 2)
    # loop back from G to A
    yl = y0 + bh + 26
    xa = x0 + bw / 2
    xg = x0 + 6 * (bw + gap) + bw / 2
    c.set_source_rgb(*AXIS)
    c.set_line_width(2)
    c.move_to(xg, y0 + bh + 4)
    c.line_to(xg, yl)
    c.line_to(xa, yl)
    c.stroke()
    arrow(c, xa, yl, xa, y0 + bh + 6)
    text_block(c, "Next offering: improvements feed the next planning cycle", xa, yl + 6, xg - xa, 14, MUTED)
    box(c, x0, 465, 7 * bw + 6 * gap, 100, "green")
    text_block(c, "Course ecosystem (Modules 13–14)", x0, 477, 7 * bw + 6 * gap, 18, INK, "bold")
    text_block(c, "AI Workspace and knowledge base (instructor) · skills and supervised agents (instructor) · "
               "Personalized Assistants and the Course AI Tutor (students) · tools and connectors (least privilege) · "
               "artifacts (released after instructor approval)", x0 + 40, 509, 7 * bw + 6 * gap - 80, 14, MUTED)
    surf.write_to_png(f"{OUT}/{fname}")


if __name__ == "__main__":
    dual_pillar()
    workflow()

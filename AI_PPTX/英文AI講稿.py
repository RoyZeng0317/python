from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

BG = RGBColor(14, 22, 38)
PANEL = RGBColor(25, 38, 59)
WHITE = RGBColor(241, 245, 249)
MUTED = RGBColor(173, 188, 207)
CYAN = RGBColor(64, 210, 220)
GREEN = RGBColor(104, 220, 164)
ORANGE = RGBColor(255, 184, 92)
RED = RGBColor(255, 119, 119)

def add_bg(slide):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = BG

def add_text(slide, x, y, w, h, text, size=20, color=WHITE, bold=False, align=None):
    shape = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = shape.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = Inches(0.06)
    tf.margin_right = Inches(0.06)
    tf.margin_top = Inches(0.04)
    tf.margin_bottom = Inches(0.03)
    for i, line in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line
        p.font.name = "Aptos"
        p.font.size = Pt(size)
        p.font.bold = bold
        p.font.color.rgb = color
        if align is not None:
            p.alignment = align
        p.space_after = Pt(7)
    return shape

def add_panel(slide, x, y, w, h, lines, size=18):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = PANEL
    shape.line.color.rgb = PANEL
    tf = shape.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = Inches(0.22)
    tf.margin_right = Inches(0.18)
    tf.margin_top = Inches(0.15)
    tf.margin_bottom = Inches(0.10)
    for i, (txt, color, bold) in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = txt
        p.font.name = "Aptos"
        p.font.size = Pt(size)
        p.font.color.rgb = color
        p.font.bold = bold
        p.space_after = Pt(8)
    return shape

def new_slide(title=None, section=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide)
    if title:
        add_text(slide, 0.58, 0.24, 11.5, 0.65, title, 26, WHITE, True)
        if section:
            add_text(slide, 11.55, 0.36, 1.15, 0.28, section, 10, CYAN, True, PP_ALIGN.RIGHT)
        line = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(0.58), Inches(1.02), Inches(12.15), Inches(0.025)
        )
        line.fill.solid()
        line.fill.fore_color.rgb = CYAN
        line.line.color.rgb = CYAN
    add_text(slide, 0.60, 7.10, 8.5, 0.20, "MARKDOWN × AI  |  A SIMPLE PROMPTING GUIDE", 9, MUTED)
    add_text(slide, 12.0, 7.08, 0.7, 0.24, f"{len(prs.slides):02d}", 10, MUTED, False, PP_ALIGN.RIGHT)
    return slide

# 1 Cover
s = new_slide()
for x, y, d, c in [(10.8, 0.55, 1.5, CYAN), (11.75, 1.45, 0.75, GREEN), (9.9, 2.0, 0.48, ORANGE)]:
    sh = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(d), Inches(d))
    sh.fill.solid()
    sh.fill.fore_color.rgb = c
    sh.line.color.rgb = c
add_text(s, 0.85, 1.20, 8.7, 0.5, "AI PROMPTING SKILLS", 18, CYAN, True)
add_text(s, 0.82, 1.95, 10.8, 1.15, "Markdown Prompting", 40, WHITE, True)
add_text(s, 0.88, 3.35, 9.5, 1.0, "Write clear instructions for AI\nand reduce unnecessary token use.", 24, MUTED)
add_panel(s, 0.9, 5.12, 6.6, 1.0, [
    ("THE MAIN IDEA", CYAN, True),
    ("Use fewer words, but keep the important information.", WHITE, False)
], 17)
add_text(s, 0.9, 6.52, 7.0, 0.3, "For GPT, Claude, Gemini, and other AI models", 12, MUTED)

# 2 Main idea
s = new_slide("Markdown Does Not Always Save Tokens", "01 / IDEA")
add_panel(s, 0.72, 1.45, 5.8, 3.9, [
    ("A COMMON MYTH", RED, True),
    ("“Markdown always uses fewer tokens.”", WHITE, False),
    ("This is not always true.", ORANGE, True),
    ("Markdown symbols can also use tokens.", MUTED, False)
], 20)
add_panel(s, 6.82, 1.45, 5.8, 3.9, [
    ("A BETTER IDEA", GREEN, True),
    ("Markdown helps us organize our questions.", WHITE, False),
    ("The real benefit", CYAN, True),
    ("We can remove repeated words and unclear sentences.", MUTED, False)
], 20)
add_text(s, 1.0, 5.82, 11.2, 0.65, "Token use depends on the text, the model, and the answer length.", 17, MUTED, False, PP_ALIGN.CENTER)

# 3 What is Markdown
s = new_slide("What Is Markdown?", "02 / BASICS")
add_text(s, 0.78, 1.42, 5.25, 1.5,
         "Markdown is a simple way to write and organize text.\n\nWe use small symbols to show the structure of information.",
         21, WHITE)
add_panel(s, 6.35, 1.35, 6.0, 4.8, [
    ("COMMON MARKDOWN SYMBOLS", CYAN, True),
    ("# Main title     ## Small title", WHITE, False),
    ("- List item      1. Step one", WHITE, False),
    ("**Important**    `Code`", WHITE, False),
    ("```Code block```", WHITE, False),
    ("| Name | Detail |  Table", WHITE, False)
], 19)
add_text(s, 0.9, 3.55, 4.9, 1.35, "These symbols help us show:\n- The task\n- The rules\n- The information\n- The answer format", 18, MUTED)

# 4 Benefits
s = new_slide("Why Is Markdown Useful?", "03 / BENEFITS")
benefits = [
    ("01  LESS REPEATING", "Write each rule one time.", CYAN),
    ("02  CLEARER QUESTIONS", "Show the task and rules clearly.", GREEN),
    ("03  FEWER EXTRA QUESTIONS", "Help AI understand what we need.", ORANGE),
    ("04  EASY TO USE AGAIN", "Save a format and use it later.", CYAN),
]
for i, (head, desc, color) in enumerate(benefits):
    x = 0.82 + (i % 2) * 6.12
    y = 1.52 + (i // 2) * 2.25
    add_panel(s, x, y, 5.7, 1.72, [(head, color, True), (desc, WHITE, False)], 18)

# 5 Normal prompt
s = new_slide("Example 1: A Normal Question", "04 / EXAMPLE")
add_text(s, 0.88, 1.35, 11.5, 0.45, "Goal: Ask AI to make a study plan for a Python beginner.", 18, CYAN, True)
add_panel(s, 0.88, 2.0, 11.5, 3.65, [
    ("NORMAL PROMPT", ORANGE, True),
    ("I want to learn Python. Please make a study plan for me. I am a beginner. I want to start with the basics. Please give me some practice every day. I also want to make a small project at the end. Please use a table.", WHITE, False)
], 21)
add_text(s, 1.0, 5.95, 11.0, 0.5, "The needs are all in one long paragraph.", 17, MUTED, False, PP_ALIGN.CENTER)

# 6 Markdown prompt
s = new_slide("Example 2: A Markdown Question", "04 / EXAMPLE")
add_panel(s, 0.88, 1.35, 11.5, 4.95, [
    ("# TASK: Make a Python study plan", CYAN, True),
    ("## MY LEVEL\n- I am a beginner.", WHITE, False),
    ("## MY NEEDS\n- Start with the basics.\n- Give me short daily practice.\n- Make the lessons easy at first.\n- Add one small project at the end.", WHITE, False),
    ("## ANSWER FORMAT\n- Use a table.\n- Show the topic, practice, and goal for each day.", GREEN, False)
], 17)
add_text(s, 1.0, 6.42, 11.0, 0.3, "The information is now clear and easy to find.", 15, MUTED, False, PP_ALIGN.CENTER)

# 7 Template
s = new_slide("A Simple Prompt Template", "05 / TEMPLATE")
add_panel(s, 0.88, 1.35, 11.5, 5.05, [
    ("# ROLE", CYAN, True),
    ("You are a [job or subject] teacher.", WHITE, False),
    ("# TASK", CYAN, True),
    ("Help me to [your goal].", WHITE, False),
    ("# BACKGROUND", CYAN, True),
    ("- My level: [beginner / middle / advanced]\n- My situation: [your situation]", WHITE, False),
    ("# RULES", CYAN, True),
    ("- [Rule 1]\n- [Rule 2]", WHITE, False),
    ("# ANSWER FORMAT", CYAN, True),
    ("Use [a list / a table / code]. Keep the answer clear.", WHITE, False)
], 16)
add_text(s, 1.0, 6.48, 11.0, 0.28, "Change the words in [brackets] for your own task.", 14, MUTED, False, PP_ALIGN.CENTER)

# 8 Four syntax tools
s = new_slide("Four Useful Markdown Tools", "06 / TOOLS")
tools = [
    ("TITLES  #", "Divide the question into parts.", "## Task\n## Rules\n## Answer", CYAN),
    ("LISTS  -", "Show important points.", "- Use simple English\n- Give examples", GREEN),
    ("CODE BLOCKS", "Keep code in one clear place.", "```python\nprint('Hello')\n```", ORANGE),
    ("TABLES  |", "Compare information.", "| Name | Detail |\n|---|---|\n| A | ... |", CYAN)
]
for i, (head, desc, example, color) in enumerate(tools):
    x = 0.78 + (i % 2) * 6.15
    y = 1.42 + (i // 2) * 2.55
    add_panel(s, x, y, 5.75, 2.05, [(head, color, True), (desc, WHITE, False), (example, MUTED, False)], 16)

# 9 Six habits
s = new_slide("Six Ways to Use Fewer Tokens", "07 / TIPS")
tips = [
    "Remove extra words.",
    "Do not repeat the same rule.",
    "Say what kind of answer you need.",
    "Give only important background information.",
    "Use examples when they are helpful.",
    "Keep the answer focused on your task."
]
for i, tip in enumerate(tips):
    y = 1.35 + i * 0.82
    circ = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.98), Inches(y + 0.03), Inches(0.38), Inches(0.38))
    circ.fill.solid()
    circ.fill.fore_color.rgb = CYAN
    circ.line.color.rgb = CYAN
    add_text(s, 1.58, y, 10.5, 0.5, tip, 19, WHITE)

# 10 Caution
s = new_slide("Do Not Remove Important Information", "08 / CARE")
add_panel(s, 0.85, 1.45, 5.65, 3.95, [
    ("BAD IDEAS", RED, True),
    ("- Make the prompt too short.\n- Remove important details.\n- Use words that AI may not know.\n- Remove useful examples.", WHITE, False)
], 19)
add_panel(s, 6.78, 1.45, 5.65, 3.95, [
    ("BETTER IDEAS", GREEN, True),
    ("- Keep important information.\n- Say the goal first.\n- Write clear rules.\n- Choose the right amount of detail.", WHITE, False)
], 19)
add_text(s, 1.0, 5.85, 11.2, 0.6, "The best prompt is not always the shortest one.", 20, CYAN, True, PP_ALIGN.CENTER)

# 11 Test
s = new_slide("How Can We Test It?", "09 / TEST")
add_text(s, 0.9, 1.38, 11.5, 0.5, "We can use a simple A/B test.", 22, WHITE, True)
for i, (tag, desc) in enumerate([
    ("A", "Try a normal prompt."),
    ("B", "Try a Markdown prompt."),
    ("C", "Use the same AI model and the same task.")
]):
    add_panel(s, 1.0, 2.1 + i * 1.0, 10.9, 0.75, [(tag + "     " + desc, CYAN if i < 2 else GREEN, True)], 19)
add_text(s, 1.0, 5.45, 11.1, 1.0,
         "Compare:\n- Input tokens\n- Answer quality\n- Number of extra questions\n\nDifferent AI models may count tokens in different ways.",
         17, MUTED)

# 12 Conclusion
s = new_slide("Conclusion", "10 / END")
add_text(s, 0.9, 1.55, 11.5, 0.85, "Markdown helps us write clear AI questions.", 29, CYAN, True, PP_ALIGN.CENTER)
add_panel(s, 1.35, 3.0, 10.6, 2.35, [
    ("A GOOD PROMPT HAS:", WHITE, True),
    ("A clear goal + important information + clear rules + an answer format", WHITE, False),
    ("", WHITE, False),
    ("First, help AI understand. Then, make the prompt shorter.", GREEN, True)
], 20)
add_text(s, 1.0, 6.25, 11.3, 0.45, "Thank you for listening!", 18, MUTED, False, PP_ALIGN.CENTER)

out = "Markdown_Prompting_A2_English_Presentation.pptx"
prs.save(out)
print(out)

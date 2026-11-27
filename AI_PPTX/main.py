
from pptx import Presentation
from pptx.util import Inches, Pt

# Create a presentation
prs = Presentation()

# Add a slide
slide = prs.slides.add_slide(
    prs.slide_layouts[6]
)

# Add a title
box = slide.shapes.add_textbox(
    Inches(1), Inches(1),
    Inches(10), Inches(1)
)

paragraph = box.text_frame.paragraphs[0]
paragraph.text = "Hello, PowerPoint!"
paragraph.font.size = Pt(32)
paragraph.font.bold = True

# Save the presentation
prs.save("test.pptx")

print("PPTX created successfully!")

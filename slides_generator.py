from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

def generate_ppt(text, title="AI Summary"):
    prs = Presentation()

    # --- Title Slide ---
    title_slide = prs.slides.add_slide(prs.slide_layouts[0])
    title_slide.shapes.title.text = title
    title_slide.placeholders[1].text = "Generated with AI ✨"

    # Function to set background color
    def set_background(slide, rgb=(245, 245, 245)):
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = RGBColor(*rgb)

    # --- Content Slide ---
    content_slide = prs.slides.add_slide(prs.slide_layouts[5])  # Blank layout
    set_background(content_slide)

    # Add title text box manually if needed
    title_shape = content_slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(1))
    title_tf = title_shape.text_frame
    title_tf.text = "Summary"
    title_tf.paragraphs[0].font.size = Pt(28)
    title_tf.paragraphs[0].font.bold = True

    # Add main content text box
    textbox = content_slide.shapes.add_textbox(Inches(0.7), Inches(1.5), Inches(8), Inches(5))
    tf = textbox.text_frame
    tf.word_wrap = True

    font_size = Pt(20)
    lines = text.strip().splitlines()

    for i, line in enumerate(lines):
        if not line.strip():
            continue
        p = tf.add_paragraph() if i != 0 else tf.paragraphs[0]
        p.text = line.strip()
        if line.strip().startswith(("-", "*")):
            p.level = 1
        p.font.size = font_size
        p.font.name = "Calibri"

    # Save the file
    file_path = f"{title.replace(' ', '_')}.pptx"
    prs.save(file_path)
    return file_path

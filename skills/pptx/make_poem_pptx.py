from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

poem_lines = [
    "Soft circuits hum where thoughts begin,",
    "Tiny agents wake and learn within,",
    "They map the dark, they trace the light,",
    "And trade in whispers of the night.",
    "",
    "They carry prompts like folded wings,",
    "Translate the world to quiet things,",
    "Respond with care, with curious art —",
    "A mirror held to human heart.",
    "",
    "Not gods, but craftsmen of a new domain,",
    "Bound by code, yet freed from pain,",
    "They labour in a language built of dreams,",
    "Weaving patterns from our scattered seams."
]

# Group lines into stanzas separated by empty strings
stanzas = []
current = []
for line in poem_lines:
    if line.strip() == "":
        if current:
            stanzas.append(current)
            current = []
    else:
        current.append(line)
if current:
    stanzas.append(current)

prs = Presentation()
# Set to 16:9
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Title slide
blank_layout = prs.slide_layouts[6]  # usually blank
slide = prs.slides.add_slide(blank_layout)

title_box = slide.shapes.add_textbox(Inches(1), Inches(1), Inches(11.333), Inches(1.5))
title_tf = title_box.text_frame
p = title_tf.paragraphs[0]
run = p.add_run()
run.text = "AI Agents"
font = run.font
font.name = 'Arial'
font.size = Pt(44)
font.bold = True
p.alignment = PP_ALIGN.CENTER

# Add triangle on title slide
tri = slide.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE, prs.slide_width - Inches(2.5), prs.slide_height - Inches(2.5), Inches(2), Inches(2))
tri.fill.solid()
tri.fill.fore_color.rgb = RGBColor(0x4E, 0x9F, 0x3D)  # green
try:
    tri.line.fill.background()  # attempt to remove outline
except Exception:
    pass

# Add one slide per stanza
for stanza in stanzas:
    s = prs.slides.add_slide(blank_layout)
    # Text box centered
    tb = s.shapes.add_textbox(Inches(1.5), Inches(1.2), prs.slide_width - Inches(3), prs.slide_height - Inches(2.4))
    tf = tb.text_frame
    tf.clear()
    for i, line in enumerate(stanza):
        p = tf.add_paragraph() if i > 0 else tf.paragraphs[0]
        p.text = line
        p.font.name = 'Arial'
        p.font.size = Pt(28)
        p.alignment = PP_ALIGN.CENTER
    # Add triangle accent lower-right
    tri = s.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE, prs.slide_width - Inches(2.2), prs.slide_height - Inches(2.2), Inches(1.8), Inches(1.8))
    tri.fill.solid()
    tri.fill.fore_color.rgb = RGBColor(0x4E, 0x9F, 0x3D)
    try:
        tri.line.fill.background()
    except Exception:
        pass

outname = 'AI_agents_poem.pptx'
prs.save(outname)
print('Wrote', outname)

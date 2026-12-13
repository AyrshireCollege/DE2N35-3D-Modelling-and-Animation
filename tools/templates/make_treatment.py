"""Build the one-page A4 treatment template and the Last Light worked example.

    python tools/templates/make_treatment.py

Writes public/templates/DE2N35_Treatment_Template.docx (prompts to replace)
and public/templates/LastLight_Treatment_v002.docx (the filled-in example).
The Last Light budget figures come from the Scope Calculator's worked example.
"""

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

OUT = Path(__file__).resolve().parents[2] / "public" / "templates"
GREY = RGBColor(0x55, 0x55, 0x55)

# (heading, prompt for the template, Last Light text)
FIELDS = [
    ("Title",
     "The game’s name and what this film is (for example: announcement teaser).",
     "Last Light: announcement teaser"),
    ("Duration",
     "30 seconds: 720 frames at 24 fps, 1920 × 1080, delivered as H.264 MP4 and a PNG sequence.",
     "30 seconds: 720 frames at 24 fps, 1920 × 1080, delivered as H.264 MP4 and a PNG sequence."),
    ("Target audience",
     "Who is it for? Age rating, the kind of player, and where they will see it (store page, YouTube, social).",
     "Players aged 12+ who enjoy cosy puzzle and exploration games on PC and console. "
     "They will see it on the Steam store page and YouTube."),
    ("Aims",
     "What should viewers feel, and what should they do afterwards? One or two sentences.",
     "Viewers should feel curious about the abandoned lighthouse and fond of its keeper. "
     "Afterwards they should wishlist the game."),
    ("Structure",
     "What happens in each of the five beats, with times: hook, hero, key object, reveal, title.",
     "0–5 s hook: a door creaks open into darkness. "
     "5–12 s hero: the keeper steps into the abandoned lighthouse room. "
     "12–18 s key object: the keeper finds the old lantern and lifts it. "
     "18–25 s reveal: the lantern is lit and the camera pulls back as warm light fills the room. "
     "25–30 s title: “Last Light”, then “Wishlist now”. Eight shots: three camera-only, "
     "four with the keeper moving, one with acting and a camera move."),
    ("Equipment",
     "The hardware, software and other resources you will use, including any licensed music or downloaded assets (and their licence).",
     "College lab PC, Blender 5.3, drawing tablet (college loan), headphones. "
     "Music: one royalty-free track with a CC0 licence. No downloaded models."),
    ("Budget",
     "Copy from your Scope Calculator: hours planned, days, day rate, labour, equipment and software, 10% contingency, total.",
     "37.5 hours planned (Scope Calculator) = 5.4 days at the class day rate of £150 = £810.00 labour. "
     "Equipment and software £0.00 (college-provided; Blender is free; CC0 music). "
     "Contingency 10%: £81.00. Total: £891.00."),
]


def rule(paragraph):
    """Bottom border under a paragraph (a horizontal rule)."""
    p_pr = paragraph._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    for k, v in (("val", "single"), ("sz", "6"), ("space", "1"), ("color", "999999")):
        bottom.set(qn(f"w:{k}"), v)
    bdr.append(bottom)
    p_pr.append(bdr)


def build(example: bool) -> Document:
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, side, Cm(2))
    normal = doc.styles["Normal"]
    normal.font.name, normal.font.size = "Arial", Pt(11)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
    normal.paragraph_format.space_after = Pt(4)
    for name, size in (("Title", 20), ("Heading 1", 13)):
        st = doc.styles[name]
        st.font.name, st.font.size, st.font.bold = "Arial", Pt(size), True
        st.font.color.rgb = RGBColor(0, 0, 0)
        st.element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
        st.paragraph_format.space_before = Pt(0 if name == "Title" else 8)
        st.paragraph_format.space_after = Pt(2)
        st.paragraph_format.keep_with_next = True

    doc.add_paragraph("Treatment: Last Light" if example else "Treatment: [your game’s title]", style="Title")
    meta = doc.add_paragraph()
    meta.add_run("Name: ").bold = True
    meta.add_run("Last Light team" if example else "__________________")
    meta.add_run("    Date: ").bold = True
    meta.add_run("Week 2" if example else "__________")
    meta.add_run("    Version: ").bold = True
    meta.add_run("v002" if example else "v001")
    rule(meta)

    for heading, prompt, text in FIELDS:
        doc.add_paragraph(heading, style="Heading 1")
        p = doc.add_paragraph()
        r = p.add_run(text if example else prompt)
        if not example:
            r.italic, r.font.color.rgb = True, GREY

    foot = sec.footer.paragraphs[0]
    foot.text = ("DE2N 35 Outcome 1 · Treatment · one A4 page. "
                 + ("Worked example." if example else "Replace every grey line with your own words."))
    foot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for r in foot.runs:
        r.font.size, r.font.color.rgb = Pt(9), GREY
    return doc


OUT.mkdir(parents=True, exist_ok=True)
build(False).save(OUT / "DE2N35_Treatment_Template.docx")
build(True).save(OUT / "LastLight_Treatment_v002.docx")
print("wrote treatment template and example")

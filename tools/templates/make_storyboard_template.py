"""Build the A4 landscape storyboard template (8 panels, 16:9).

    python tools/templates/make_storyboard_template.py

Writes public/templates/DE2N35_Storyboard_Template.docx. Students paste a
Blender frame (or draw) into each 16:9 box and fill the lines underneath.
Use two copies of the page for more than 8 frames.
"""

from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_ROW_HEIGHT_RULE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

OUT = Path(__file__).resolve().parents[2] / "public" / "templates" / "DE2N35_Storyboard_Template.docx"
GREY = RGBColor(0x55, 0x55, 0x55)
COL_W = Cm(6.6)
FRAME_H = Cm(3.71)  # 16:9 of 6.6 cm


def borders(table, size=8):
    tbl_pr = table._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{edge}")
        for k, v in (("val", "single"), ("sz", str(size)), ("space", "0"), ("color", "333333")):
            e.set(qn(f"w:{k}"), v)
        b.append(e)
    tbl_pr.append(b)


doc = Document()
sec = doc.sections[0]
sec.orientation = WD_ORIENT.LANDSCAPE
sec.page_width, sec.page_height = Cm(29.7), Cm(21)
for side in ("left_margin", "right_margin"):
    setattr(sec, side, Cm(1.5))
sec.top_margin, sec.bottom_margin = Cm(1.2), Cm(1.0)
normal = doc.styles["Normal"]
normal.font.name, normal.font.size = "Arial", Pt(10)
normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
normal.paragraph_format.space_after = Pt(0)

head = doc.add_paragraph()
r = head.add_run("Storyboard: [your game’s title]")
r.bold, r.font.size = True, Pt(16)
meta = doc.add_paragraph()
for label, blank in (("Name: ", "______________   "), ("Date: ", "________   "), ("Version: ", "v001   "),
                     ("Page: ", "1 of __   "), ("Length: ", "30 s (720 frames at 24 fps)")):
    meta.add_run(label).bold = True
    meta.add_run(blank)
meta.paragraph_format.space_after = Pt(6)

table = doc.add_table(rows=4, cols=4)
table.autofit = False
borders(table)
LINES = ["Shot ___   Time ___:___ – ___:___   (___ s)", "Shot size and lens:", "Action:", "Camera move / sound:"]
for row_i in range(4):
    row = table.rows[row_i]
    is_frame = row_i % 2 == 0
    row.height = FRAME_H if is_frame else Cm(3.0)
    row.height_rule = WD_ROW_HEIGHT_RULE.EXACTLY
    for cell in row.cells:
        cell.width = COL_W
        p = cell.paragraphs[0]
        if is_frame:
            run = p.add_run("16:9 frame: paste a Blender render or draw")
            run.font.size, run.italic, run.font.color.rgb = Pt(8), True, GREY
        else:
            for k, line in enumerate(LINES):
                para = p if k == 0 else cell.add_paragraph()
                run = para.add_run(line)
                run.font.size = Pt(9)
                if k:
                    para.paragraph_format.space_before = Pt(5)

foot = sec.footer.paragraphs[0]
foot.text = ("DE2N 35 Outcome 1 · Storyboard · at least 8 key frames for 30 seconds. "
             "Draw arrows on frames for camera moves, and label them in words.")
for r in foot.runs:
    r.font.size, r.font.color.rgb = Pt(8), GREY
OUT.parent.mkdir(parents=True, exist_ok=True)
doc.save(OUT)
print("wrote", OUT)

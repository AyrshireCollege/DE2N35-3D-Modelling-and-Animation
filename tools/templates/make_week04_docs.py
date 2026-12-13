"""Week 4 documents: production plan (template + Last Light example), greenlight
sign-off form and the project folder zip.

    python tools/templates/make_week04_docs.py

Writes to public/templates/:
  DE2N35_Production_Plan_Template.docx   A4 landscape, Weeks 5-18
  LastLight_Production_Plan_v001.docx    the worked example (hours match the
                                         Week 2 Scope Calculator: 37.5 of 38.0 h)
  DE2N35_Greenlight_Signoff.docx         the client sign-off form
  DE2N35_Project_Folders.zip             Surname_Teaser/ with the six folders
"""

import zipfile
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_ROW_HEIGHT_RULE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

OUT = Path(__file__).resolve().parents[2] / "public" / "templates"
OUT.mkdir(parents=True, exist_ok=True)
GREY = RGBColor(0x55, 0x55, 0x55)

# Week, class topic, gate
WEEKS = [
    (5, "Greybox", ""), (6, "Hero prop", ""), (7, "Environment kit", ""),
    (8, "Character I", ""), (9, "Character II", "Check-in"), (10, "UVs", ""),
    (11, "Surfacing", ""), (12, "Asset review", "Outcome 2"), (13, "Bring it to life", ""),
    (14, "Rigging", ""), (15, "Layout and blocking", "Animatic"), (16, "Polish and light", ""),
    (17, "Delivery", "Outcome 3"), (18, "Premiere", "Remediation"),
]

# Last Light: task, done when, hours, priority. Hours add up to the Scope
# Calculator's 37.5 h (assets 20 + shots 14.5 + edit/title/render 3).
LL = {
    5: ("Greybox walls rebuilt as single pieces with a real doorway and window; table from one cube",
        "Openings go right through the walls; table top at 0.75 m; every camera still frames its shot", 2.5),
    6: ("Lantern rebuilt as the hero prop in the PS1 style",
        "Under 1,000 triangles; origin on the base; matches the lantern sheet", 3.0),
    7: ("Kit: floor, wall, doorway, window and corner pieces, plus the spiral stair landmark; room rebuilt from the kit; crate and barrel",
        "Pieces on a 1 m grid, each under 150 triangles; stair 3.0 m tall, matches the room sheet; props under 300 triangles", 3.0),
    8: ("Keeper: head, hat, coat and arms from overlapping pieces",
        "Lines up with every guide line on the turnaround", 3.0),
    9: ("Keeper: legs and hands; clean-up checklist",
        "Under 3,000 triangles (aim 800–2,000); clean-up passes", 2.0),
    10: ("Keeper, kit, stair and props unwrapped",
         "No stretching on the checker; kit pieces share one texel density", 2.5),
    11: ("Palette on props and kit; keeper painted texture (256 × 256)",
         "Every asset surfaced; Closest interpolation on every texture", 1.5),
    12: ("Fixes from the asset review; turntables",
         "4+ surfaced models handed in", 0.5),
    13: ("Shot 6: the keeper lifts the lantern (acting and camera)",
         "Plays smoothly with ease in and out and a hold", 3.5),
    14: ("Keeper rig; shot 1 camera push-in",
         "The keeper poses without pieces pulling apart; shot 1 moves", 3.0),
    15: ("Shots 2 and 3 blocked: the keeper enters and looks round",
         "The 30 s animatic plays; client feedback written down", 4.0),
    16: ("Shots 4 and 5: spots the lantern, walks to it; shot 7 pull-back; lighting",
         "Arcs and holds checked; lit with a three-point rig and world light", 5.0),
    17: ("Shot 8 tilt and title; edit, title card, final render",
         "720 PNG frames and an MP4, exactly 30 s", 4.0),
    18: ("Showreel entry", "Turntables, wireframes and the teaser in one reel", 0.0),
}
LL_SHOULD = "Should (only with spare time): lantern flicker as it lights (Week 16); animated title text (Week 17)."
LL_COULD = "Could: dust in the light beam; door creak and footstep sounds."


def font(doc):
    normal = doc.styles["Normal"]
    normal.font.name, normal.font.size = "Arial", Pt(10)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
    normal.paragraph_format.space_after = Pt(2)


def page(doc, landscape):
    sec = doc.sections[0]
    if landscape:
        sec.orientation = WD_ORIENT.LANDSCAPE
        sec.page_width, sec.page_height = Cm(29.7), Cm(21)
    else:
        sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, side, Cm(1.5))
    return sec


def borders(table):
    b = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{edge}")
        for k, v in (("val", "single"), ("sz", "6"), ("space", "0"), ("color", "444444")):
            e.set(qn(f"w:{k}"), v)
        b.append(e)
    table._tbl.tblPr.append(b)


def shade(cell, hex_fill):
    tc = cell._tc.get_or_add_tcPr()
    s = OxmlElement("w:shd")
    s.set(qn("w:val"), "clear"), s.set(qn("w:color"), "auto"), s.set(qn("w:fill"), hex_fill)
    tc.append(s)


def cell_text(cell, text, bold=False, size=9, italic=False, color=None):
    p = cell.paragraphs[0]
    r = p.add_run(text)
    r.bold, r.italic, r.font.size = bold, italic, Pt(size)
    if color:
        r.font.color.rgb = color


def heading(doc, text, size=16):
    r = doc.add_paragraph().add_run(text)
    r.bold, r.font.size = True, Pt(size)


def plan(example):
    doc = Document()
    font(doc)
    page(doc, landscape=True)
    heading(doc, "Production plan: " + ("Last Light (worked example)" if example else "[your game’s title]"))
    meta = doc.add_paragraph()
    pairs = ([("Name: ", "Last Light team   "), ("Version: ", "v001   "), ("Signed off: ", "Week 4   "),
              ("Hours planned: ", "37.5 of 38.0 (Scope Calculator)")] if example else
             [("Name: ", "______________   "), ("Version: ", "v001   "), ("Signed off: ", "Week 4   "),
              ("Hours planned: ", "____ of ____ (Scope Calculator)")])
    for label, value in pairs:
        meta.add_run(label).bold = True
        meta.add_run(value)
    cols = ["Week", "Class topic", "My task this week", "Done when…", "Hours", "Done ✓ (date)"]
    widths = [Cm(1.4), Cm(3.4), Cm(8.6), Cm(8.2), Cm(1.5), Cm(3.6)]
    t = doc.add_table(rows=1 + len(WEEKS), cols=len(cols))
    t.autofit = False
    borders(t)
    for c, (name, w) in enumerate(zip(cols, widths)):
        cell = t.rows[0].cells[c]
        cell.width = w
        shade(cell, "D9D9D9")
        cell_text(cell, name, bold=True)
    total = 0.0
    for r, (wk, topic, gate) in enumerate(WEEKS, start=1):
        row = t.rows[r]
        row.height = Cm(0.95)
        row.height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
        for c, w in enumerate(widths):
            row.cells[c].width = w
        cell_text(row.cells[0], str(wk), bold=True)
        cell_text(row.cells[1], topic + (f" · {gate}" if gate else ""), bold=bool(gate))
        if gate:
            shade(row.cells[1], "FFF2CC")
        if example:
            task, done, hours = LL[wk]
            total += hours
            cell_text(row.cells[2], task)
            cell_text(row.cells[3], done)
            cell_text(row.cells[4], f"{hours:.1f}" if hours else "–")
    if example:
        assert abs(total - 37.5) < 1e-9, total
        p = doc.add_paragraph()
        p.add_run(f"Total {total:.1f} h. ").bold = True
        p.add_run("Weeks 13 and 15–17 are over the 3.25 h a week we have; the extra 3.5 h comes from "
                  "home study booked now, and the spare hours in Weeks 9–12 go on finishing assets so "
                  "nothing carries into the animation weeks.")
        doc.add_paragraph(LL_SHOULD)
        doc.add_paragraph(LL_COULD)
    else:
        p = doc.add_paragraph()
        r = p.add_run("Each week: one task you can finish, how you’ll know it’s done, and its hours from your "
                      "Scope Calculator. Total must match the calculator. Underneath, list your Should and "
                      "Could items. Tick and date each row when it’s done: this is evidence too.")
        r.italic, r.font.color.rgb = True, GREY
    name = "LastLight_Production_Plan_v001.docx" if example else "DE2N35_Production_Plan_Template.docx"
    doc.save(OUT / name)
    return total


def signoff():
    doc = Document()
    font(doc)
    page(doc, landscape=False)
    heading(doc, "Greenlight: client sign-off")
    doc.add_paragraph("DE2N 35 · Week 4 · Outcome 1. Filled in by the client (lecturer) at the end of your pitch.")
    for label in ("Student", "Project title", "Date"):
        p = doc.add_paragraph()
        p.add_run(f"{label}: ").bold = True
        p.add_run("_" * 60)
    heading(doc, "1. The Outcome 1 pack", 12)
    t = doc.add_table(rows=5, cols=3)
    borders(t)
    rows = [("Evidence", "Seen", "Notes"),
            ("A4 treatment: Title, Duration, Target audience, Aims, Structure, Equipment, Budget", "☐", ""),
            ("Storyboard: 30 seconds, at least 8 key frames in sequence", "☐", ""),
            ("At least three A4 reference drawings of the key models", "☐", ""),
            ("A4 week-by-week production plan", "☐", "")]
    for r, vals in enumerate(rows):
        for c, v in enumerate(vals):
            cell_text(t.rows[r].cells[c], v, bold=(r == 0))
            if r == 0:
                shade(t.rows[r].cells[c], "D9D9D9")
        t.rows[r].cells[0].width, t.rows[r].cells[1].width, t.rows[r].cells[2].width = Cm(10), Cm(1.5), Cm(6.5)
    heading(doc, "2. Scope agreed", 12)
    for label in ("Hero character", "Hero prop", "Set-dressing props (2)", "Location and landmark",
                  "Number of shots", "Hours planned / hours available", "Budget (from the treatment)"):
        p = doc.add_paragraph()
        p.add_run(f"{label}: ").bold = True
        p.add_run("_" * 50)
    heading(doc, "3. Changes the client asks for", 12)
    for _ in range(4):
        doc.add_paragraph("_" * 95)
    heading(doc, "4. Decision", 12)
    doc.add_paragraph("☐ Greenlit     ☐ Greenlit with the changes above     ☐ Not yet: resubmit by ____________")
    doc.add_paragraph()
    for label in ("Client signature", "Student signature"):
        p = doc.add_paragraph()
        p.add_run(f"{label}: ").bold = True
        p.add_run("_" * 40 + "   Date: ____________")
    p = doc.add_paragraph()
    r = p.add_run("Keep a photo or scan of this form in 01_Planning and in your production log. It records what "
                  "you and the client agreed, so the rest of the project is measured against it.")
    r.italic, r.font.color.rgb = True, GREY
    doc.save(OUT / "DE2N35_Greenlight_Signoff.docx")


def folders():
    readme = {
        "01_Planning": "Treatment, storyboard, production plan, Scope Calculator, greenlight sign-off.",
        "02_Reference": "Mood board and reference sheets.",
        "03_Blender": "Every .blend file, named type_name_v###.blend.",
        "04_Textures": "Image textures (from Week 10), named T_name.png.",
        "05_Renders": "Turntables, storyboard frames, the frames folder for the final render.",
        "06_Final": "The finished teaser MP4 and anything you hand in.",
    }
    with zipfile.ZipFile(OUT / "DE2N35_Project_Folders.zip", "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("Surname_Teaser/README.txt",
                   "Rename this folder to your surname, for example Stewart_Teaser.\n"
                   "Back it up to your college drive at the end of every session.\n")
        for name, text in readme.items():
            z.writestr(f"Surname_Teaser/{name}/README.txt", text + "\n")
        z.writestr("Surname_Teaser/05_Renders/frames/README.txt",
                   "Final render frames go here (Output path //../05_Renders/frames/).\n")


total = plan(example=True)
plan(example=False)
signoff()
folders()
print("week04 docs written; Last Light plan total", total)

"""Build the Scope Calculator workbook students download in Week 2.

    python tools/templates/make_scope_calculator.py

Writes public/templates/DE2N35_Scope_Calculator.xlsx with three sheets:
  My project        : blank inputs (yellow) for the student
  Last Light example: the worked example from the Week 2 page
  Estimates         : the hours table every formula looks up

All results are formulas, so the sheet recalculates as students change inputs.
The hour estimates are the course team's teaching figures, not industry data.
"""

from pathlib import Path

from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

OUT = Path(__file__).resolve().parents[2] / "public" / "templates" / "DE2N35_Scope_Calculator.xlsx"

F = "Arial"
H1 = Font(name=F, size=14, bold=True)
H2 = Font(name=F, size=11, bold=True)
BODY = Font(name=F, size=10)
INPUT = Font(name=F, size=10, color="0000FF")
NOTE = Font(name=F, size=9, italic=True, color="555555")
YELLOW = PatternFill("solid", fgColor="FFFF00")
HEAD = PatternFill("solid", fgColor="D9E2E8")
THIN = Side(style="thin", color="999999")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
HOURS = '0.0" h";-0.0" h";"-"'
MONEY = '"£"#,##0.00;("£"#,##0.00);"-"'

# Estimates: item -> (Simple, Medium, Complex) hours of challenge work each.
ASSETS = [
    ("Hero character (model, UVs, surface, rig)", 7, 10, 14),
    ("Hero prop", 2, 3, 5),
    ("Set-dressing prop", 0.75, 1, 2),
    ("Modular kit piece", 0.5, 0.75, 1),
    ("Landmark", 1.5, 2.5, 4),
]
SHOTS = [
    ("Shot: camera moves, nothing else does", 1),
    ("Shot: character moves (walk, turn, reach)", 2),
    ("Shot: character acts and camera moves", 3.5),
]
FIXED = ("Edit, title card and final render", 3)


def estimates_sheet(wb):
    ws = wb.create_sheet("Estimates")
    ws["A1"], ws["A1"].font = "Hours estimates (challenge and home time, per item)", H1
    for c, h in zip("ABCD", ["Item", "Simple", "Medium", "Complex"]):
        ws[f"{c}3"], ws[f"{c}3"].font, ws[f"{c}3"].fill = h, H2, HEAD
    for i, (name, s, m, x) in enumerate(ASSETS, start=4):
        ws[f"A{i}"] = name
        for c, v in zip("BCD", (s, m, x)):
            ws[f"{c}{i}"] = v
            ws[f"{c}{i}"].number_format = HOURS
    ws["A10"], ws["B10"], ws["A10"].font = "Item", "Hours each", H2
    ws["A10"].fill = ws["B10"].fill = HEAD
    ws["B10"].font = H2
    for i, (name, h) in enumerate(SHOTS + [FIXED], start=11):
        ws[f"A{i}"], ws[f"B{i}"] = name, h
        ws[f"B{i}"].number_format = HOURS
    ws["A16"] = ("Source: DE2N 35 course team teaching estimates (2026), based on the tutorial "
                 "times in Weeks 5–17. They are a starting point, not a quote: change them "
                 "only if your lecturer agrees.")
    ws["A16"].font = NOTE
    ws["A17"] = "Simple = few parts, little detail. Medium = the course standard. Complex = many parts or tricky shapes."
    ws["A17"].font = NOTE
    for row in ws.iter_rows(min_row=3, max_row=14):
        for cell in row:
            if cell.font != H2:
                cell.font = BODY
    ws.column_dimensions["A"].width = 46
    for c in "BCD":
        ws.column_dimensions[c].width = 12
    return ws


def calculator_sheet(wb, title, example):
    ws = wb.create_sheet(title)
    ws.column_dimensions["A"].width = 46
    for c, w in zip("BCDE", (12, 14, 14, 14)):
        ws.column_dimensions[c].width = w

    def inp(ref, value=None, fmt=None):
        cell = ws[ref]
        cell.value = value
        cell.fill, cell.font, cell.border = YELLOW, INPUT, BOX
        if fmt:
            cell.number_format = fmt
        return cell

    def put(ref, value, font=BODY, fmt=None):
        ws[ref] = value
        ws[ref].font = font
        if fmt:
            ws[ref].number_format = fmt

    put("A1", "DE2N 35 Scope Calculator" + (": Last Light (worked example)" if example else ""), H1)
    put("A2", "Fill in the yellow cells only. Everything else is worked out for you.", NOTE)
    put("A3", "Name / date / version:", BODY)
    inp("B3", "Last Light team, Week 2, v002" if example else None)
    ws.merge_cells("B3:E3")

    # 1. Hours you have
    put("A5", "1. Hours you have", H2)
    put("A6", "Weeks of production left (Weeks 5 to 17)")
    inp("B6", 13, "0")
    put("A7", "Challenge hours per week in class")
    inp("B7", 1.75, HOURS)
    put("A8", "Independent study hours per week")
    inp("B8", 1.5, HOURS)
    put("A9", "Hours available")
    put("B9", "=B6*(B7+B8)", fmt=HOURS)
    put("A10", "Hours you can plan (keep 10% spare for problems)")
    put("B10", "=ROUND(B9*0.9,1)", H2, HOURS)
    ws["B10"].comment = Comment("Studios plan only about 90% of the time they have. "
                                "The 10% covers crashes, illness and re-dos.", "DE2N 35")

    # 2. Assets
    put("A12", "2. Assets", H2)
    for c, h in zip("ABCDE", ["Asset", "How many", "Complexity", "Hours each", "Hours"]):
        put(f"{c}13", h, H2)
        ws[f"{c}13"].fill = HEAD
    cx = DataValidation(type="list", formula1='"Simple,Medium,Complex"', allow_blank=True)
    ws.add_data_validation(cx)
    ex_assets = [(1, "Medium"), (1, "Medium"), (2, "Simple"), (4, "Medium"), (1, "Medium")]
    default_counts = [1, 1, 2, None, 1]
    for i, (name, *_), in zip(range(14, 19), ASSETS):
        k = i - 14
        put(f"A{i}", name)
        count, comp = ex_assets[k] if example else (default_counts[k], None)
        inp(f"B{i}", count, "0")
        inp(f"C{i}", comp)
        cx.add(f"C{i}")
        est = k + 4  # row on Estimates
        put(f"D{i}", f'=IFERROR(INDEX(Estimates!$B${est}:$D${est},MATCH(C{i},Estimates!$B$3:$D$3,0)),0)',
            fmt=HOURS)
        put(f"E{i}", f"=B{i}*D{i}", fmt=HOURS)
    put("A19", "The brief asks for at least: 1 character, 1 hero prop, 2 set-dressing props, "
               "a kit (floor, wall, doorway or arch) and 1 landmark.", NOTE)

    # 3. Shots
    put("A21", "3. Shots", H2)
    for c, h in zip("ABCDE", ["Shot type", "How many", "", "Hours each", "Hours"]):
        put(f"{c}22", h, H2)
        ws[f"{c}22"].fill = HEAD
    ex_shots = [3, 4, 1]
    for i, (name, _), n in zip(range(23, 26), SHOTS, ex_shots):
        put(f"A{i}", name)
        inp(f"B{i}", n if example else None, "0")
        put(f"D{i}", f"=Estimates!$B${i - 12}", fmt=HOURS)
        put(f"E{i}", f"=B{i}*D{i}", fmt=HOURS)
    put("A26", "Shots in total")
    put("B26", "=SUM(B23:B25)", fmt="0")
    put("A27", FIXED[0])
    put("D27", "=Estimates!$B$14", fmt=HOURS)
    put("E27", "=D27", fmt=HOURS)

    # 4. Verdict
    put("A29", "4. Does it fit?", H2)
    put("A30", "Hours planned")
    put("E30", "=SUM(E14:E18)+SUM(E23:E25)+E27", H2, HOURS)
    put("A31", "Hours you can plan")
    put("E31", "=B10", fmt=HOURS)
    put("A32", "Verdict")
    put("B32", '=IF(E30<=E31,"FITS: "&TEXT(E31-E30,"0.0")&" h spare",'
               '"OVER by "&TEXT(E30-E31,"0.0")&" h: cut shots or simplify assets")', H2)
    ws.merge_cells("B32:E32")
    green = PatternFill("solid", fgColor="C6EFCE")
    red = PatternFill("solid", fgColor="FFC7CE")
    ws.conditional_formatting.add("B32:E32", FormulaRule(formula=["$E$30<=$E$31"], fill=green))
    ws.conditional_formatting.add("B32:E32", FormulaRule(formula=["$E$30>$E$31"], fill=red))
    put("A33", "The verdict is written in words as well as coloured.", NOTE)

    # 5. Budget (for the treatment)
    put("A35", "5. Budget (copy the total into your treatment)", H2)
    put("A36", "Working days (hours planned ÷ hours per day)")
    inp("B36", 7, '0" h/day"')
    put("E36", "=ROUND(E30/B36,1)", fmt='0.0" days"')
    put("A37", "Day rate (class figure, set by your lecturer)")
    inp("B37", 150, MONEY)
    ws["B37"].comment = Comment("A teaching figure so everyone costs the same way. "
                                "It is not a real quote.", "DE2N 35")
    put("A38", "Labour")
    put("E38", "=E36*B37", fmt=MONEY)
    ex_lines = [("Lab workstation and Blender 5.3 (college, free)", 0),
                ("Drawing tablet (college loan)", 0),
                ("Music: royalty-free track (CC0 licence)", 0)]
    for i in range(39, 42):
        put(f"A{i}", "Equipment, software or licence:")
        name, cost = ex_lines[i - 39] if example else (None, None)
        inp(f"B{i}", name)
        ws.merge_cells(f"B{i}:D{i}")
        inp(f"E{i}", cost, MONEY)
    put("A42", "Contingency (10%)")
    put("E42", "=ROUND((E38+SUM(E39:E41))*0.1,2)", fmt=MONEY)
    put("A43", "Total budget")
    put("E43", "=E38+SUM(E39:E41)+E42", H2, MONEY)
    for row in ws.iter_rows():
        for cell in row:
            cell.alignment = Alignment(vertical="center", wrap_text=cell.column == 1)
    ws.freeze_panes = "A5"
    return ws


wb = Workbook()
wb.remove(wb.active)
calculator_sheet(wb, "My project", example=False)
calculator_sheet(wb, "Last Light example", example=True)
estimates_sheet(wb)
for ws in wb.worksheets:
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.fitToWidth = 1
    ws.sheet_properties.pageSetUpPr.fitToPage = True
OUT.parent.mkdir(parents=True, exist_ok=True)
wb.save(OUT)
print("wrote", OUT)

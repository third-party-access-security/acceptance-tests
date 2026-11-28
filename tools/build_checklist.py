"""Build the blank test checklist: site/checklist.xlsx and site/checklist.pdf.

The checklist lists the Top 10 core cases (base and OT overlay) with what to
try and when the case passes, taken from profiles/top10-core.yaml and
definitions/. It is blank: it holds no results.

    python tools/build_checklist.py           write both files
    python tools/build_checklist.py --check   fail if either file is out of date

The spreadsheet is compared by cell content and the PDF byte for byte (it is
built in ReportLab's invariant mode, uncompressed, so the bytes do not depend
on the zlib build). Needs openpyxl and reportlab, pinned in
requirements.txt.
"""
import io
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from render_top10 import load_cases  # noqa: E402

SITE = "https://thirdpartyaccess.org/"
RESULTS = ["PASS", "FAIL", "NOT_RUN", "N/A"]
HEADER_FIELDS = [
    "System and version",
    "Deployment boundary (identity, access service, networks, targets, evidence store)",
    "Profile (BASE-HUMAN or AGENT-HUMAN-GATED)",
    "OT overlay applies (yes or no)",
    "Parameter values used, each with its source (see BASIS.md)",
    "Tested by",
    "Test dates",
]
COLUMNS = ["Item", "Item title", "Case", "Applies to", "What to try", "Passes when", "Needs",
           "Result", "Evidence location", "Notes"]
WIDTHS = [8, 22, 12, 16, 60, 50, 18, 11, 24, 24]


def rows(data, cases):
    out = []
    effort = data.get("higher_effort_core_cases", {})
    for item in data["items"]:
        overlay = item.get("ot_overlay") or []
        for core in item["core"] + overlay:
            cid = core["case"]
            if core in overlay:
                applies = "OT overlay"
            elif item["profile"] != "BASE-HUMAN":
                applies = "AI agents only"
            else:
                applies = "All"
            out.append([item["id"], item["title"], cid, applies, cases[cid]["action"],
                        cases[cid]["expected"], effort.get(cid, ""), "", "", ""])
    return out


def title_lines(version):
    return ("Third-Party Access Security Top 10: core test checklist",
            "Suite %s. Blank checklist: fill in your own copy. Each case tries the failure on purpose "
            "and passes only if the failure is stopped or detected. Results: PASS, FAIL, NOT_RUN "
            "(state why) or N/A (state the profile or overlay rule)." % version,
            "Source: %s  |  Full case definitions: definitions/ in the repository  |  "
            "Licensed CC BY 4.0. Do not run a test against a system you do not own or operate "
            "without the owner's written agreement." % SITE)


def build_xlsx(data, table):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation

    title, note, source = title_lines(data["suite_version"])
    wb = Workbook()
    ws = wb.active
    ws.title = "Checklist"
    ws.append([title])
    ws["A1"].font = Font(bold=True, size=14)
    for text in (note, source):
        ws.append([text])
        ws.merge_cells(start_row=ws.max_row, start_column=1, end_row=ws.max_row, end_column=len(COLUMNS))
        ws.cell(ws.max_row, 1).alignment = Alignment(vertical="top", wrap_text=True)
        ws.row_dimensions[ws.max_row].height = 30
    ws.append([])
    for field in HEADER_FIELDS:
        ws.append([field, None, None, None, ""])
        r = ws.max_row
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
        ws.merge_cells(start_row=r, start_column=5, end_row=r, end_column=len(COLUMNS))
        ws.cell(r, 1).font = Font(bold=True)
        ws.cell(r, 1).alignment = Alignment(vertical="top", wrap_text=True)
        ws.cell(r, 5).fill = PatternFill("solid", fgColor="FFF4CC")
    ws.append([])
    ws.append(COLUMNS)
    head_row = ws.max_row
    navy = PatternFill("solid", fgColor="0F1C2B")
    for cell in ws[head_row]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = navy
        cell.alignment = Alignment(vertical="top", wrap_text=True)
    for row in table:
        ws.append(row)
        for cell in ws[ws.max_row]:
            cell.alignment = Alignment(vertical="top", wrap_text=True)
    first, last = head_row + 1, ws.max_row
    result_col = "H"
    dv = DataValidation(type="list", formula1='"%s"' % ",".join(RESULTS), allow_blank=True)
    dv.add("%s%d:%s%d" % (result_col, first, result_col, last))
    ws.add_data_validation(dv)
    yellow = PatternFill("solid", fgColor="FFF4CC")
    for r in range(first, last + 1):
        for col in "HIJ":
            ws["%s%d" % (col, r)].fill = yellow
    for i, width in enumerate(WIDTHS):
        ws.column_dimensions[chr(65 + i)].width = width
    ws.freeze_panes = "A%d" % first
    ws.print_title_rows = "%d:%d" % (head_row, head_row)
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()


def build_pdf(data, table):
    from reportlab import rl_config
    rl_config.invariant = 1
    # Uncompressed streams: zlib output differs between builds of zlib, so a
    # compressed PDF is not byte-identical on every machine.
    rl_config.pageCompression = 0
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4, landscape
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

    title, note, source = title_lines(data["suite_version"])
    small = ParagraphStyle("small", fontName="Helvetica", fontSize=7.2, leading=8.6)
    head = ParagraphStyle("head", parent=small, fontName="Helvetica-Bold", textColor=colors.white)
    story = [Paragraph(title, ParagraphStyle("t", fontName="Helvetica-Bold", fontSize=14, leading=17)),
             Spacer(0, 2 * mm), Paragraph(note, small), Paragraph(source, small), Spacer(0, 3 * mm)]
    fields = Table([[Paragraph("<b>%s</b>" % f, small), ""] for f in HEADER_FIELDS],
                   colWidths=[95 * mm, 172 * mm])
    fields.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#9babbb")),
                                ("VALIGN", (0, 0), (-1, -1), "TOP")]))
    story += [fields, Spacer(0, 4 * mm)]
    cols = ["Item", "Case", "Applies to", "What to try", "Passes when", "Needs", "Result", "Evidence / notes"]
    body = [[Paragraph(c, head) for c in cols]]
    for r in table:
        body.append([Paragraph("%s<br/>%s" % (r[0], r[1]), small), Paragraph(r[2], small),
                     Paragraph(r[3], small), Paragraph(r[4], small), Paragraph(r[5], small),
                     Paragraph(r[6], small), Paragraph("PASS / FAIL /<br/>NOT_RUN / N/A", small), ""])
    widths = [28, 18, 22, 70, 60, 20, 20, 29]
    grid = Table(body, colWidths=[w * mm for w in widths], repeatRows=1)
    grid.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0f1c2b")),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#9babbb")),
        ("BACKGROUND", (6, 1), (7, -1), colors.HexColor("#fff4cc")),
        ("VALIGN", (0, 0), (-1, -1), "TOP")]))
    story.append(grid)

    def footer(canvas, doc):
        canvas.setFont("Helvetica", 7)
        canvas.drawString(12 * mm, 7 * mm, "Third-Party Access Security Top 10, suite %s, CC BY 4.0, %s"
                          % (data["suite_version"], SITE))
        canvas.drawRightString(285 * mm, 7 * mm, "Page %d" % doc.page)

    buf = io.BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=landscape(A4), leftMargin=12 * mm, rightMargin=12 * mm,
                            topMargin=12 * mm, bottomMargin=14 * mm,
                            title="Third-Party Access Security Top 10: core test checklist",
                            author="Third-Party Access Security project", subject=data["suite_version"])
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    return buf.getvalue()


def xlsx_values(blob):
    from openpyxl import load_workbook
    ws = load_workbook(io.BytesIO(blob)).active
    return [[c for c in row] for row in ws.iter_rows(values_only=True)]


def main():
    data = yaml.safe_load((ROOT / "profiles/top10-core.yaml").read_text())
    table = rows(data, load_cases())
    xlsx, pdf = build_xlsx(data, table), build_pdf(data, table)
    site = ROOT / "site"
    if "--check" in sys.argv:
        stale = []
        x = site / "checklist.xlsx"
        if not x.is_file() or xlsx_values(x.read_bytes()) != xlsx_values(xlsx):
            stale.append("checklist.xlsx")
        p = site / "checklist.pdf"
        if not p.is_file() or p.read_bytes() != pdf:
            stale.append("checklist.pdf")
        if stale:
            raise SystemExit("Checklist out of date (%s); run tools/build_checklist.py" % ", ".join(stale))
        print("checklist is current (%d cases)" % len(table))
    else:
        (site / "checklist.xlsx").write_bytes(xlsx)
        (site / "checklist.pdf").write_bytes(pdf)
        print("wrote checklist.xlsx and checklist.pdf (%d cases)" % len(table))


if __name__ == "__main__":
    main()

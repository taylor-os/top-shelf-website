#!/usr/bin/env python3
"""Makes the blank PDF, Word and Excel files for every "sheet" in the template pages.  python scripts/pages/sheets.py [slug ...]
Needs openpyxl and playwright. The Word file is written by hand: it's a few tables."""
import html
import re
import runpy
import sys
import zipfile
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "assets/v2/sp/files"
OUT.mkdir(exist_ok=True)
plain = lambda s: re.sub(r"\\*\\*|\\[\\[[^|\\]]+\\||\\]\\]", "", s)


def found():
    for f in sorted((ROOT / "scripts/pages/content").rglob("*.py")):
        p = runpy.run_path(str(f))["P"]
        for c in [p["hero"].get("sheet")] + [b["sheet"] for k, b in p["body"] if k == "sheet"]:
            if c and (len(sys.argv) < 2 or c["file"] in sys.argv[1:] or f.stem in sys.argv[1:]):
                yield c | {"acc": p.get("acc", "201 168 106")}


def xlsx(c):
    wb = Workbook()
    w = wb.active
    w.title = c["doc"][:31]
    w.sheet_view.showGridLines = False
    for col, n in zip("ABCD", (46, 12, 14, 16)):
        w.column_dimensions[col].width = n
    ln, dark = Side(style="thin", color="B9B2A3"), PatternFill("solid", fgColor="16202A")
    w["A1"], w["C1"], w["C2"] = "Your business name", c["doc"], "No."
    w["A1"].font, w["C1"].font = Font(size=18, bold=True), Font(size=16, bold=True)
    w["A2"] = "Phone, email, address, license number"
    w["A2"].font = Font(color="777777")
    r = 4
    for lab, _ in c["fields"]:
        w.cell(r, 1, plain(lab)).font = Font(color="555555")
        w.merge_cells(start_row=r, start_column=2, end_row=r, end_column=4)
        for k in (2, 3, 4):
            w.cell(r, k).border = Border(bottom=ln)
        r += 1
    r += 1
    for g, xs in c.get("checks", []):
        w.cell(r, 1, plain(g)).font = Font(bold=True)
        w.cell(r, 2, "Done").font = w.cell(r, 3, "Reading or note").font = Font(color="555555")
        r += 1
        for x in xs:
            w.cell(r, 1, plain(x)).alignment = Alignment(wrap_text=True, vertical="top")
            for k in range(1, 5):
                w.cell(r, k).border = Border(bottom=ln)
            r += 1
        r += 1
    if c.get("rows"):
        for k, x in enumerate([*c["cols"], "Amount"], 1):
            q = w.cell(r, k, plain(x))
            q.font, q.fill = Font(bold=True, color="FFFFFF"), dark
        r0 = r + 1
        for r in range(r0, r0 + 12):
            w.cell(r, 4, f'=IF(C{r}="","",IF(B{r}="",1,B{r})*C{r})').number_format = w.cell(r, 3).number_format = '"$"#,##0.00'
            for k in range(1, 5):
                w.cell(r, k).border = Border(bottom=ln)
        w.cell(r + 1, 3, "Subtotal")
        w.cell(r + 1, 4, f"=SUM(D{r0}:D{r})")
        w.cell(r + 2, 3, "Tax rate")
        w.cell(r + 2, 4, 0).number_format = "0.00%"
        w.cell(r + 3, 3, "Tax")
        w.cell(r + 3, 4, f"=D{r + 1}*D{r + 2}")
        w.cell(r + 4, 3, "Total").font = Font(bold=True, size=13)
        w.cell(r + 4, 4, f"=D{r + 1}+D{r + 3}").font = Font(bold=True, size=13)
        for k in (1, 3, 4):
            w.cell(r + k, 4).number_format = '"$"#,##0.00'
        r += 6
    for lab, _ in c.get("notes", []):
        w.cell(r, 1, plain(lab)).font = Font(color="555555")
        w.merge_cells(start_row=r + 1, start_column=1, end_row=r + 3, end_column=4)
        w.cell(r + 1, 1).alignment = Alignment(wrap_text=True, vertical="top")
        r += 5
    for x in c.get("sign", []):
        w.cell(r, 1, f"{plain(x).replace(' and date', '')}  ______________________________   Date ____________")
        r += 2
    if c.get("foot"):
        w.cell(r, 1, plain(c["foot"])).alignment = Alignment(wrap_text=True, vertical="top")
        w.merge_cells(start_row=r, start_column=1, end_row=r + 3, end_column=4)
        r += 3
    w.print_area = f"A1:D{r}"
    w.page_setup.fitToWidth, w.page_setup.fitToHeight, w.sheet_properties.pageSetUpPr.fitToPage = 1, 1, True
    wb.save(OUT / f"{c['file']}.xlsx")


def docx(c):
    e = lambda s: html.escape(plain(s), quote=False)
    run = lambda s, b=0, z=21, col="16202A": f'<w:r><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>{"<w:b/>" if b else ""}<w:color w:val="{col}"/><w:sz w:val="{z}"/></w:rPr><w:t xml:space="preserve">{e(s)}</w:t></w:r>'
    par = lambda x, after=80, al="": f'<w:p><w:pPr><w:spacing w:after="{after}"/>{f"""<w:jc w:val="{al}"/>""" if al else ""}</w:pPr>{x}</w:p>'

    def tbl(ws, rows, head=False):
        g = "".join(f'<w:gridCol w:w="{x}"/>' for x in ws)
        tr = ""
        for i, r in enumerate(rows):
            tr += "<w:tr>" + "".join(f'<w:tc><w:tcPr><w:tcW w:w="{ws[k]}" w:type="dxa"/>{"""<w:shd w:val="clear" w:color="auto" w:fill="16202A"/>""" if head and i == 0 else ""}</w:tcPr>{par(run(x, head and i == 0, 21, "FFFFFF" if head and i == 0 else "16202A"), 40)}</w:tc>' for k, x in enumerate(r)) + "</w:tr>"
        b = "".join(f'<w:{k} w:val="single" w:sz="4" w:space="0" w:color="B9B2A3"/>' for k in ("top", "left", "bottom", "right", "insideH", "insideV"))
        return f'<w:tbl><w:tblPr><w:tblW w:w="{sum(ws)}" w:type="dxa"/><w:tblBorders>{b}</w:tblBorders><w:tblLayout w:type="fixed"/><w:tblCellMar><w:top w:w="50" w:type="dxa"/><w:left w:w="100" w:type="dxa"/><w:bottom w:w="30" w:type="dxa"/><w:right w:w="100" w:type="dxa"/></w:tblCellMar></w:tblPr><w:tblGrid>{g}</w:tblGrid>{tr}</w:tbl>' + par("", 60)
    body = par(run("Your business name", 1, 36), 20) + par(run("Phone, email, address, license number", 0, 20, "777777"), 160) + par(run(c["doc"], 1, 30) + run("     No. ________     Date ____________"), 160)
    labs = [x for x, _ in c["fields"]] + [""] * (len(c["fields"]) % 2)
    body += tbl([1700, 3340, 1700, 3340], [(labs[i], "", labs[i + 1], "") for i in range(0, len(labs), 2)])
    for g, xs in c.get("checks", []):
        body += tbl([6480, 900, 2700], [(g, "Done", "Reading or note")] + [(x, "☐", "") for x in xs], True)
    if c.get("rows"):
        body += tbl([5880, 1100, 1500, 1600], [(*c["cols"], "Amount")] + [("", "", "", "")] * 7, True)
        body += "".join(par(run(x + "   $______________", x == "Total"), 60, "right") for x in ("Subtotal", "Tax", "Total"))
    for lab, _ in c.get("notes", []):
        body += tbl([10080], [(lab,), ("",)])
    body += "".join(par(run(f"{x.replace(' and date', '')}  ______________________________     Date ______________"), 240) for x in c.get("sign", []))
    if c.get("foot"):
        body += par(run(c["foot"], 0, 18, "555555"))
    NS = "http://schemas.openxmlformats.org"
    doc = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document xmlns:w="{NS}/wordprocessingml/2006/main"><w:body>{body}<w:sectPr><w:pgSz w:w="12240" w:h="15840"/><w:pgMar w:top="1000" w:right="1080" w:bottom="900" w:left="1080" w:header="500" w:footer="500" w:gutter="0"/></w:sectPr></w:body></w:document>'
    with zipfile.ZipFile(OUT / f"{c['file']}.docx", "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="{NS}/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/></Types>')
        z.writestr("_rels/.rels", f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="{NS}/package/2006/relationships"><Relationship Id="r1" Type="{NS}/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>')
        z.writestr("word/document.xml", doc)


def pdf(cs):
    """The page's own print look, with every box empty."""
    sys.argv = sys.argv[:1]
    import build
    css = (ROOT / "assets/v2/sp/page.css").read_text(encoding="utf-8")
    js = (ROOT / "assets/v2/sp/page.js").read_text(encoding="utf-8")
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for c in cs:
            g = b.new_page()
            g.set_content(f'<!doctype html><meta charset="utf-8"><style>{css}</style><header class="hd"></header><main class="h-main s-main"><section data-bg="#fff" style="--ac:{c["acc"]}">{build.sheet(c)}</section></main><script>{js}</script>')
            g.click("[data-do=blank]")
            for scale in (1, .95, .9, .85):  # a long form shrinks a little before it spills onto a second page
                raw = g.pdf(path=str(OUT / f"{c['file']}.pdf"), format="Letter", scale=scale, print_background=True, margin=dict(top="0.4in", bottom="0.4in", left="0.55in", right="0.55in"))
                n = len(re.findall(rb"/Type\s*/Page\b", raw))
                if n == 1:
                    break
            assert n == 1, f"{c['file']}: the blank PDF runs to {n} pages"
        b.close()


if __name__ == "__main__":
    cs = list(found())
    for c in cs:
        xlsx(c)
        docx(c)
    pdf(cs)
    print(len(cs), "sheets:", [c["file"] for c in cs])

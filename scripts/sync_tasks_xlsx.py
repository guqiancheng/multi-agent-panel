#!/usr/bin/env python3
"""
将 docs/TASKS.csv 同步生成带颜色高亮、自动列宽、冻结首行与自动筛选的 docs/TASKS.xlsx。
纯 Python 标准库实现（零外部依赖），跨平台支持 Windows / macOS / Linux。

用法：
    python scripts/sync_tasks_xlsx.py
    python scripts/sync_tasks_xlsx.py --csv docs/TASKS.csv --xlsx docs/TASKS.xlsx
"""
from __future__ import annotations

import argparse
import csv
import unicodedata
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape


def display_width(text: str) -> int:
    width = 0
    for ch in text:
        width += 2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1
    return width


def col_letter(idx_1based: int) -> str:
    res: list[str] = []
    n = idx_1based
    while n > 0:
        n, rem = divmod(n - 1, 26)
        res.append(chr(ord("A") + rem))
    return "".join(reversed(res))


def pick_style(row_type: str, status: str) -> int:
    # Style indices defined in build_styles_xml():
    # 0 = default, 1 = header, 2 = gate (purple), 3 = pass (green),
    # 4 = fix (red), 5 = waiting review/gate (amber), 6 = in progress (blue),
    # 7 = pending (white), 8 = ready to merge (teal), 9 = cancelled (gray)
    if row_type == "人工闸门":
        return 3 if status == "已通过" else 2
    if status in ("检验通过", "已通过"):
        return 3
    if status == "待修复":
        return 4
    if status in ("待检验", "待人工验收"):
        return 5
    if status == "开发中":
        return 6
    if status == "待合入":
        return 8
    if status == "已取消":
        return 9
    return 7


def build_styles_xml() -> str:
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
  <fonts count="4">
    <font><sz val="10"/><name val="Microsoft YaHei"/></font>
    <font><b/><sz val="10"/><color rgb="FFFFFFFF"/><name val="Microsoft YaHei"/></font>
    <font><b/><sz val="10"/><color rgb="FF4A148C"/><name val="Microsoft YaHei"/></font>
    <font><sz val="10"/><color rgb="FF1F2937"/><name val="Microsoft YaHei"/></font>
  </fonts>
  <fills count="10">
    <fill><patternFill patternType="none"/></fill>
    <fill><patternFill patternType="gray125"/></fill>
    <fill><patternFill patternType="solid"><fgColor rgb="FF4A148C"/></patternFill></fill>
    <fill><patternFill patternType="solid"><fgColor rgb="FFF3E5F5"/></patternFill></fill>
    <fill><patternFill patternType="solid"><fgColor rgb="FFE8F5E9"/></patternFill></fill>
    <fill><patternFill patternType="solid"><fgColor rgb="FFFFEBEE"/></patternFill></fill>
    <fill><patternFill patternType="solid"><fgColor rgb="FFFFF8E1"/></patternFill></fill>
    <fill><patternFill patternType="solid"><fgColor rgb="FFE3F2FD"/></patternFill></fill>
    <fill><patternFill patternType="solid"><fgColor rgb="FFE0F2F1"/></patternFill></fill>
    <fill><patternFill patternType="solid"><fgColor rgb="FFF5F5F5"/></patternFill></fill>
  </fills>
  <borders count="2">
    <border><left/><right/><top/><bottom/><diagonal/></border>
    <border>
      <left style="thin"><color rgb="FFD1D5DB"/></left>
      <right style="thin"><color rgb="FFD1D5DB"/></right>
      <top style="thin"><color rgb="FFD1D5DB"/></top>
      <bottom style="thin"><color rgb="FFD1D5DB"/></bottom>
      <diagonal/>
    </border>
  </borders>
  <cellStyleXfs count="1">
    <xf numFmtId="0" fontId="0" fillId="0" borderId="0"/>
  </cellStyleXfs>
  <cellXfs count="10">
    <xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>
    <xf numFmtId="0" fontId="1" fillId="2" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1">
      <alignment horizontal="center" vertical="center" wrapText="1"/>
    </xf>
    <xf numFmtId="0" fontId="2" fillId="3" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1">
      <alignment horizontal="left" vertical="center" wrapText="1"/>
    </xf>
    <xf numFmtId="0" fontId="3" fillId="4" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1">
      <alignment horizontal="left" vertical="center" wrapText="1"/>
    </xf>
    <xf numFmtId="0" fontId="3" fillId="5" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1">
      <alignment horizontal="left" vertical="center" wrapText="1"/>
    </xf>
    <xf numFmtId="0" fontId="3" fillId="6" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1">
      <alignment horizontal="left" vertical="center" wrapText="1"/>
    </xf>
    <xf numFmtId="0" fontId="3" fillId="7" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1">
      <alignment horizontal="left" vertical="center" wrapText="1"/>
    </xf>
    <xf numFmtId="0" fontId="3" fillId="0" borderId="1" xfId="0" applyFont="1" applyBorder="1" applyAlignment="1">
      <alignment horizontal="left" vertical="center" wrapText="1"/>
    </xf>
    <xf numFmtId="0" fontId="3" fillId="8" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1">
      <alignment horizontal="left" vertical="center" wrapText="1"/>
    </xf>
    <xf numFmtId="0" fontId="3" fillId="9" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1">
      <alignment horizontal="left" vertical="center" wrapText="1"/>
    </xf>
  </cellXfs>
  <cellStyles count="1">
    <cellStyle name="Normal" xfId="0" builtinId="0"/>
  </cellStyles>
</styleSheet>
"""


def build_sheet_xml(rows: list[list[str]]) -> str:
    if not rows:
        return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData/></worksheet>"""

    num_cols = max(len(r) for r in rows)
    header = rows[0]
    type_idx = header.index("类型") if "类型" in header else 2
    status_idx = header.index("当前状态") if "当前状态" in header else 8

    col_widths: list[float] = []
    for c in range(num_cols):
        max_w = 10
        for r in rows:
            val = r[c] if c < len(r) else ""
            w = max((display_width(line) for line in val.splitlines()), default=0)
            if w > max_w:
                max_w = w
        col_widths.append(min(max_w + 4, 48))

    cols_xml = ["<cols>"]
    for c_idx, width in enumerate(col_widths, start=1):
        cols_xml.append(
            f'<col min="{c_idx}" max="{c_idx}" width="{width:.1f}" customWidth="1"/>'
        )
    cols_xml.append("</cols>")

    rows_xml: list[str] = ["<sheetData>"]
    for r_idx, row in enumerate(rows, start=1):
        if r_idx == 1:
            style_id = 1
            ht = ' ht="26" customHeight="1"'
        else:
            row_type = row[type_idx] if type_idx < len(row) else ""
            status = row[status_idx] if status_idx < len(row) else ""
            style_id = pick_style(row_type, status)
            ht = ""
        cells: list[str] = []
        for c_idx in range(num_cols):
            val = row[c_idx] if c_idx < len(row) else ""
            ref = f"{col_letter(c_idx + 1)}{r_idx}"
            safe_val = escape(val)
            cells.append(
                f'<c r="{ref}" t="inlineStr" s="{style_id}"><is><t xml:space="preserve">{safe_val}</t></is></c>'
            )
        rows_xml.append(f'<row r="{r_idx}"{ht}>{"".join(cells)}</row>')
    rows_xml.append("</sheetData>")

    last_ref = f"{col_letter(num_cols)}{len(rows)}"
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
  <sheetViews>
    <sheetView workbookViewId="0">
      <pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/>
    </sheetView>
  </sheetViews>
  <sheetFormatPr defaultRowHeight="20"/>
  {"".join(cols_xml)}
  {"".join(rows_xml)}
  <autoFilter ref="A1:{last_ref}"/>
</worksheet>
"""


def sync_tasks_xlsx(csv_path: Path, xlsx_path: Path) -> None:
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))

    xlsx_path.parent.mkdir(parents=True, exist_ok=True)
    content_types = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-officedocument.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>
  <Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>
  <Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>
</Types>
"""
    root_rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>
</Relationships>
"""
    workbook_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"
          xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
  <sheets>
    <sheet name="TASKS" sheetId="1" r:id="rId1"/>
  </sheets>
</workbook>
"""
    workbook_rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
</Relationships>
"""

    with zipfile.ZipFile(xlsx_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types)
        zf.writestr("_rels/.rels", root_rels)
        zf.writestr("xl/workbook.xml", workbook_xml)
        zf.writestr("xl/_rels/workbook.xml.rels", workbook_rels)
        zf.writestr("xl/styles.xml", build_styles_xml())
        zf.writestr("xl/worksheets/sheet1.xml", build_sheet_xml(rows))


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Sync TASKS.csv into a styled local TASKS.xlsx (zero external dependencies)."
    )
    default_root = Path(__file__).resolve().parent.parent
    parser.add_argument(
        "--csv",
        type=Path,
        default=default_root / "docs" / "TASKS.csv",
        help="Path to input TASKS.csv (default: <repo>/docs/TASKS.csv)",
    )
    parser.add_argument(
        "--xlsx",
        type=Path,
        default=default_root / "docs" / "TASKS.xlsx",
        help="Path to output TASKS.xlsx (default: <repo>/docs/TASKS.xlsx)",
    )
    args = parser.parse_args()
    sync_tasks_xlsx(args.csv, args.xlsx)
    print(f"Synced {args.csv} -> {args.xlsx}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""占位符模板批量填充：docx/xlsx/pptx 通用 {{variable}} 语法。
用法：
  python3 batch_fill.py template.docx data.json -o out_dir/
  python3 batch_fill.py tpl.xlsx data.json -o out/ --stem '{name}-{idx}'
data.json: {"rows": [{"name": "张三", ...}, ...]} 或直接是数组。
占位符被 Word/PPT 拆成多个 run 时也能正确替换（合并 run 后写回首个 run）。
"""
import argparse, json, os, re, sys
from pathlib import Path

PH = re.compile(r"\{\{\s*([^{}]+?)\s*\}\}")


def detect(text):
    return sorted(set(m.group(1) for m in PH.finditer(text or '')))


def sub(text, row):
    def repl(m):
        k = m.group(1).strip()
        v = row.get(k, m.group(0))
        return str(v)
    return PH.sub(repl, text or '')


def fill_paragraph(p, row):
    """合并 run → 替换 → 写回首个 run，兼容被拆分的占位符。"""
    if not p.runs:
        return False
    joined = ''.join(r.text for r in p.runs)
    if '{{' not in joined:
        return False
    new = sub(joined, row)
    if new == joined:
        return False
    p.runs[0].text = new
    for r in p.runs[1:]:
        r.text = ''
    return True


def fill_docx(tpl, row):
    from docx import Document
    d = Document(tpl)
    for p in d.paragraphs:
        fill_paragraph(p, row)
    for t in d.tables:
        for row_cells in t.rows:
            for c in row_cells.cells:
                for p in c.paragraphs:
                    fill_paragraph(p, row)
    for sec in d.sections:
        for p in sec.header.paragraphs:
            fill_paragraph(p, row)
        for p in sec.footer.paragraphs:
            fill_paragraph(p, row)
    return d


def fill_xlsx(tpl, row):
    from openpyxl import load_workbook
    wb = load_workbook(tpl)
    for ws in wb.worksheets:
        for cells in ws.iter_rows():
            for c in cells:
                if isinstance(c.value, str) and '{{' in c.value:
                    c.value = sub(c.value, row)
    return wb


def fill_pptx(tpl, row):
    from pptx import Presentation
    prs = Presentation(tpl)
    for slide in prs.slides:
        for shape in slide.shapes:
            if shape.has_text_frame:
                for p in shape.text_frame.paragraphs:
                    fill_paragraph(p, row)
            if getattr(shape, 'has_table', False):
                for r in shape.table.rows:
                    for c in r.cells:
                        for p in c.paragraphs:
                            fill_paragraph(p, row)
    return prs


def load_rows(path):
    raw = json.loads(Path(path).read_text(encoding='utf-8'))
    rows = raw['rows'] if isinstance(raw, dict) and 'rows' in raw else raw
    if not isinstance(rows, list) or not rows:
        raise ValueError('data.json 需为非空数组或 {"rows": [...]}')
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('template')
    ap.add_argument('data')
    ap.add_argument('-o', '--output', required=True, help='输出目录')
    ap.add_argument('--stem', default='{name}-{idx}', help='文件名模板，可用行内字段与 {idx}')
    ap.add_argument('--dry-run', action='store_true', help='只列出检测到的占位符')
    a = ap.parse_args()
    tpl = Path(a.template)
    rows = load_rows(a.data)
    ext = tpl.suffix.lower()
    if a.dry_run:
        from docx import Document
        from openpyxl import load_workbook
        from pptx import Presentation
        if ext == '.docx':
            d = Document(tpl)
            txt = '\n'.join(p.text for p in d.paragraphs)
        elif ext == '.xlsx':
            wb = load_workbook(tpl, read_only=True)
            txt = '\n'.join(str(c.value) for ws in wb for r in ws.iter_rows() for c in r if c.value)
        elif ext == '.pptx':
            prs = Presentation(tpl)
            txt = '\n'.join(sh.text_frame.text for s in prs.slides for sh in s.shapes if sh.has_text_frame)
        else:
            txt = tpl.read_text(encoding='utf-8')
        print('检测到的占位符:', ', '.join(detect(txt)) or '(无)')
        return
    if ext not in ('.docx', '.xlsx', '.pptx'):
        raise SystemExit('模板仅支持 docx/xlsx/pptx；md/txt 走 --dry-run 或直接文本替换')
    out = Path(a.output)
    out.mkdir(parents=True, exist_ok=True)
    funcs = {'.docx': (fill_docx, 'docx'), '.xlsx': (fill_xlsx, 'xlsx'), '.pptx': (fill_pptx, 'pptx')}
    fn, suffix = funcs[ext]
    made = []
    for i, row in enumerate(rows, 1):
        ctx = dict(row)
        ctx.setdefault('idx', i)
        stem = a.stem.format(**ctx)
        dest = out / (stem + '.' + suffix)
        obj = fn(tpl, row)
        obj.save(dest)
        made.append(str(dest))
    print('生成', len(made), '份：')
    for m in made:
        print(' ', m)


if __name__ == '__main__':
    main()

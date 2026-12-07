#!/usr/bin/env python3
"""跨源信息 → 结构化 xlsx：把已搜集的结构化条目（JSON/CSV）规范成表格。
信息来源由上层 Agent 用 web_search/web_fetch 获取并整理；本脚本只负责结构化与落表。
用法：
  python3 to_table.py items.json -o result.xlsx --columns 学校,时间,地点,费用,报名方式
items.json: [{"学校": "...", "时间": "...", ...}] 或 {"items": [...]}
"""
import argparse, csv, json, sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment


def load_items(path):
    raw = json.loads(Path(path).read_text(encoding='utf-8'))
    items = raw['items'] if isinstance(raw, dict) and 'items' in raw else raw
    if not isinstance(items, list) or not items:
        raise ValueError('需为非空数组或 {"items": [...]}')
    return items


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('input', help='JSON 路径，或 - 表示 stdin'),
    ap.add_argument('-o', '--output', default='result.xlsx')
    ap.add_argument('--columns', help='逗号分隔的列名；省略则取所有键的并集（按首次出现顺序）')
    ap.add_argument('--sheet', default='Sheet1')
    a = ap.parse_args()
    if a.input == '-':
        items = json.loads(sys.stdin.read())
    else:
        items = load_items(a.input)
    if a.columns:
        cols = [c.strip() for c in a.columns.split(',') if c.strip()]
    else:
        cols = []
        for it in items:
            for k in it:
                if k not in cols:
                    cols.append(k)
    wb = Workbook()
    ws = wb.active
    ws.title = a.sheet
    ws.append(cols)
    for c in ws[1]:
        c.font = Font(bold=True)
        c.alignment = Alignment(horizontal='center')
    for it in items:
        ws.append([it.get(k, '') for k in cols])
    ws.freeze_panes = 'A2'
    for i, col in enumerate(cols, 1):
        width = max(len(str(col)) * 2, *(len(str(it.get(col, ''))) for it in items)) + 2
        ws.column_dimensions[ws.cell(row=1, column=i).column_letter].width = min(width, 60)
    wb.save(a.output)
    print(f'已生成 {a.output}：{len(items)} 行 × {len(cols)} 列')


if __name__ == '__main__':
    main()

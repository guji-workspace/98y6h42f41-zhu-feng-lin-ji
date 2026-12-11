#!/usr/bin/env python3
"""朱楓林集 3b/3c 出段：从 book-text 的 char.json 切段（≤max 字，尽量在页尾切），段前后各 2 列只读上下文。
用法：build_segments.py 1.char.json OUTDIR [--max 1300]
产出 OUTDIR/Sxx.txt（给模型）、Sxx.idx.json（[[u, anchor, 字]…]，与 .txt 里非上下文汉字一一对应，□ 计一字）。
行首 ⟨pN⟩ 页号；每行一列（右→左）；行尾 ⏎ 表示该列比本页最长列短（常是一条目、一段的结尾）。"""
import json, sys, os, argparse
ap = argparse.ArgumentParser(); ap.add_argument('char'); ap.add_argument('out'); ap.add_argument('--max', type=int, default=1300); ap.add_argument('--breaks', default='')
a = ap.parse_args()
d = json.load(open(a.char))
lines = []
for pg in d['pages']:
    cols = pg['columns']
    mx = max([len(c['cells']) for c in cols] or [0])
    for c in cols:
        cs = [(x['u'], x['a'], x['c']) for x in c['cells']]
        lines.append(dict(page=pg['page'], col=c['col'], cells=cs, short=len(cs) < mx))
# 按页成组
pages = []
for L in lines:
    if not pages or pages[-1][0] != L['page']: pages.append((L['page'], []))
    pages[-1][1].append(L)
segs, cur, n = [], [], 0
for p, ls in pages:
    m = sum(len(L['cells']) for L in ls)
    brk = {int(x) for x in a.breaks.split(',') if x}
    if cur and (n + m > a.max or p in brk):
        segs.append(cur); cur, n = [], 0
    cur += ls; n += m
if cur: segs.append(cur)
os.makedirs(a.out, exist_ok=True)
plain = lambda L: ''.join(c[2] for c in L['cells'])
flat = lines
pos = {id(L): i for i, L in enumerate(flat)}
for si, ls in enumerate(segs, 1):
    name = f'S{si:02d}'; out = []; idx = []; last = None
    i0, i1 = pos[id(ls[0])], pos[id(ls[-1])]
    for t in range(max(0, i0 - 2), i0): out.append('◁' + plain(flat[t]))
    for L in ls:
        if L['page'] != last: out.append(f"⟨p{L['page']}⟩"); last = L['page']
        out.append(plain(L) + ('⏎' if L['short'] else ''))
        idx += [list(c) for c in L['cells']]
    for t in range(i1 + 1, min(len(flat), i1 + 3)): out.append('▷' + plain(flat[t]))
    open(f'{a.out}/{name}.txt', 'w').write('\n'.join(out) + '\n')
    json.dump(idx, open(f'{a.out}/{name}.idx.json', 'w'), ensure_ascii=False)
    print(name, len(idx), '字', ls[0]['page'], '-', ls[-1]['page'])

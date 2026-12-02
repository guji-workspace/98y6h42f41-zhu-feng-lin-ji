"""参校本二（SimpleLits）在产物包上的评测：把每格映到 S 字，量 S／OCR 与定字、人裁的一致率，并试「二参校本＋字库」规则。
用法：python3 ref2_pack_analysis.py <产物包目录(含 char_decide/ align_ref/ glyph_match/)> <ocr参校本.txt> <simplelits_s.txt(简体,build_simplelits_ref 输出)>
依赖：opencc-python-reimplemented。2026-12-01 在 cv0.10.2-…-newhuman-1130 包（13660 格）上跑。
"""
import sys, json, glob, re, collections, difflib, unicodedata
from opencc import OpenCC
pack, ocr_p, s_p = sys.argv[1:4]
t2s, s2t = OpenCC('t2s'), OpenCC('s2t')
han = lambda s: ''.join(c for c in s if unicodedata.category(c) == 'Lo' or 0x2E80 <= ord(c) <= 0x2FDF)
S = han(''.join(l for l in open(s_p, encoding='utf8') if not l.startswith('#')))
St = s2t.convert(S)
fold = lambda c: t2s.convert(c) if c else c
idx = {}
for i in range(len(S) - 7): idx.setdefault(S[i:i + 8], []).append(i)
cells = {}
for f in sorted(glob.glob(f'{pack}/char_decide/p*.json')):
    pg = int(re.findall(r'p(\d+)', f)[0])
    cd = json.load(open(f))['char_decide']
    al = json.load(open(f'{pack}/align_ref/p{pg:04d}.json'))['align_ref']
    am = {c['id']: c for c in al['chars']}
    seq = [(x, am.get(x['id'], {})) for col in cd['columns'] for x in col['chars']]
    q = ''; pos = []
    for x, a in seq:
        ch = a.get('align_char') if a.get('align_op') in ('equal', 'replace') else None
        pos.append(len(q) if ch else None)
        if ch: q += ch
    qs = t2s.convert(q); offs = collections.Counter()
    for k in range(max(0, len(qs) - 7)):
        h = idx.get(qs[k:k + 8])
        if h and len(h) == 1: offs[h[0] - k] += 1
    for x, a in seq:
        cells[x['id']] = dict(id=x['id'], page=pg, admit=x['admit'], ch=x.get('channel'), char=x.get('char'),
                              doubts=x['doubts'], ocr=a.get('align_char'), S=None, cands=[])
    if not offs: continue
    off = offs.most_common(1)[0][0]; lo = max(0, off - 40); win = S[lo:off + len(qs) + 40]
    m = {}
    for t, i1, i2, j1, j2 in difflib.SequenceMatcher(None, qs, win, autojunk=False).get_opcodes():
        if t == 'equal' or (t == 'replace' and i2 - i1 == j2 - j1):
            for k in range(i2 - i1): m[i1 + k] = lo + j1 + k
    for (x, a), cp in zip(seq, pos):
        if cp is not None and cp in m: cells[x['id']]['S'] = St[m[cp]]
for f in glob.glob(f'{pack}/glyph_match/p*.json'):
    for col in json.load(open(f))['glyph_match']['columns']:
        for c in col.get('chars', []):
            if c['id'] in cells: cells[c['id']]['cands'] = c.get('candidates') or []
TRI = set('已巳己')
def cmp(a, b):
    if a == b: return 'eq'
    if fold(a) == fold(b): return 'var'
    if a in TRI and b in TRI: return 'tri'
    return 'diff'
auto = [c for c in cells.values() if c['admit'] and c['ch'] != 'human' and c['S'] and c['char']]
hum = [c for c in cells.values() if c['ch'] == 'human' and c['S'] and c['char'] and c['cands']]
print('已定格(放行，非人裁) n=%d' % len(auto), 'S:', dict(collections.Counter(cmp(c['S'], c['char']) for c in auto)),
      'OCR:', dict(collections.Counter(cmp(c['ocr'], c['char']) for c in auto)))
print('人裁格 n=%d' % len(hum), 'S:', dict(collections.Counter(cmp(c['S'], c['char']) for c in hum)),
      'OCR:', dict(collections.Counter(cmp(c['ocr'], c['char']) for c in hum)))
top = lambda c: c['cands'][0][0]
rb = [c for c in hum if fold(c['S']) != fold(c['ocr'] or '') and fold(top(c)) == fold(c['S'])]
print('规则B  S≠OCR 且 S＝字库首位：', len(rb), '格，S＝人裁', sum(c['S'] == c['char'] for c in rb), '错', [(c['id'], c['char'], c['S']) for c in rb if c['S'] != c['char']])
ag = [c for c in hum if fold(c['S']) == fold(c['ocr'] or '') and fold(top(c)) != fold(c['S'])]
for t in (0.95, 0.97, 0.975, 0.98, 0.99):
    ok = sum((top(c) if c['cands'][0][1] >= t else c['S']) == c['char'] for c in ag)
    print('规则C  S＝OCR≠字库首位(n=%d)：首位 cov≥%s 取首位否则取参校字 → 对 %d' % (len(ag), t, ok))
pend = [c for c in cells.values() if not c['admit'] and 'excluded' not in c['doubts']]
r = collections.Counter(('S=首位' if c['S'] and c['cands'] and fold(c['S']) == fold(top(c)) else '其它') + '／' + ('S=OCR' if c['S'] and c['ocr'] and fold(c['S']) == fold(c['ocr']) else 'S≠OCR') for c in pend)
print('当前待审 n=%d' % len(pend), dict(r))

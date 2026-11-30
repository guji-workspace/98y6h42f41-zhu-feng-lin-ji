"""用 SimpleLits 的《朱枫林集》全文（简体、无标点，传硕公版书，底本美国国会图书馆藏万历本）
和现有 OCR 参校本对齐，合成新参校本。
用法：python3 build_simplelits_ref.py <OCR参校本.txt> <输出目录> [缓存目录]
依赖：pip install opencc-python-reimplemented
输出：
  simplelits_s.txt    简体原文（只留汉字，一段一行，章名独占一行以 # 开头）
  zfl_simplelits.txt  独立参校本：只做 S→繁转换，不掺 OCR（2026-11-30 Sheldon：多个参校本并列，保持独立才能分别算正确率）
  merged_ref.txt      （可选，对照用）合成稿（S 转繁体；与 OCR 简体折叠后一致处回填 OCR 字形以保异体；
                      1:1 真异字取 S；已巳己三字取 OCR）
  conflicts.tsv       被替换的 1:1 真异字：全局序号、章、OCR 字、S 字、上下文
  stats.json          对齐数字
"""
import sys, re, json, html, os, urllib.request, difflib, unicodedata
from opencc import OpenCC
ocr_path, outdir = sys.argv[1:3]
cache = sys.argv[3] if len(sys.argv) > 3 else os.path.join(outdir, '_cache')
os.makedirs(outdir, exist_ok=True); os.makedirs(cache, exist_ok=True)
BASE = 'https://simplelits.com/books/classical/classical-03807-%E6%9C%B1%E6%9E%AB%E6%9E%97%E9%9B%86/'
s2t, t2s = OpenCC('s2t'), OpenCC('t2s')
han = lambda s: ''.join(c for c in s if unicodedata.category(c) == 'Lo' or 0x2E80 <= ord(c) <= 0x2FDF)

def chapter(i):
    p = os.path.join(cache, f'c{i}.html')
    if not os.path.exists(p):
        open(p, 'wb').write(urllib.request.urlopen(BASE + str(i), timeout=60).read())
    t = open(p, encoding='utf8').read()
    t = re.sub(r'<script.*?</script>|<style.*?</style>', '', t, flags=re.S)
    t = html.unescape(re.sub(r'<[^>]+>', '\n', re.sub(r'</(p|div|h\d|li)>', '\n', t)))
    t = re.sub(r'\n\s*\n+', '\n', t)
    a = t.find('传硕公版书'); b = t.find('✦ Pro for')
    return [l.strip() for l in t[a:b].split('\n')[1:] if l.strip()]  # 第 1 行是“传硕公版书”

chapters = {i: chapter(i) for i in range(3, 15)}  # 3 序，4–13 卷一至卷十，14 跋（2 是简目，1 是封面）
lines = []   # (章, 行文本简体 han)
for i, ls in chapters.items():
    lines.append((i, '#'))
    for l in ls:
        h = han(l)
        if h: lines.append((i, h))
S = ''.join(h for _, h in lines if h != '#')
ocr = open(ocr_path, encoding='utf8').read().split('\n', 1)[1]
O = han(ocr)
assert len(t2s.convert(O)) == len(O) and len(s2t.convert(S)) == len(S)
sm = difflib.SequenceMatcher(None, t2s.convert(O), S, autojunk=False)
ops = sm.get_opcodes()
St = list(s2t.convert(S)); sub = {}
TRI = set('已巳己')
nreplace = nvariant = ntri = 0; conf = []
chap_of = []
for i, h in lines:
    if h != '#': chap_of += [i] * len(h)
for t, i1, i2, j1, j2 in ops:
    if t == 'equal':
        for k in range(j2 - j1):
            if O[i1 + k] != St[j1 + k]: St[j1 + k] = O[i1 + k]; nvariant += 1
    elif t == 'replace' and i2 - i1 == 1 and j2 - j1 == 1:
        o, s = O[i1], St[j1]
        if o in TRI and s in TRI: St[j1] = o; ntri += 1
        elif unicodedata.normalize('NFKC', o) == unicodedata.normalize('NFKC', s): St[j1] = o; nvariant += 1   # 兼容字形（羣/羣 等），留 OCR 的
        elif s == '着' and o == '著': St[j1] = o; nvariant += 1   # s2t 不转 着，实为著
        else:
            nreplace += 1
            conf.append((j1, chap_of[j1], o, s, ''.join(St[max(0, j1 - 6):j1]) + '【' + s + '】' + ''.join(St[j1 + 1:j1 + 7])))
eq = sum(j2 - j1 for t, _, _, j1, j2 in ops if t == 'equal')
stats = dict(ocr_chars=len(O), simplelits_chars=len(S), equal_folded=eq, equal_over_ocr=round(eq / len(O), 4),
             variant_restored_from_ocr=nvariant, tri_kept_ocr=ntri, one_to_one_conflicts=nreplace,
             ops={k: sum(1 for o in ops if o[0] == k) for k in ('replace', 'delete', 'insert')},
             placeholder_chars='?/□ in source dropped by han()')
# 输出
pos = 0; out = []; sl = []
for i, h in lines:
    if h == '#':
        title = chapters[i][0] if chapters[i] else str(i)
        out.append('# ' + s2t.convert(title)); sl.append('# ' + title); continue
    out.append(''.join(St[pos:pos + len(h)])); sl.append(h); pos += len(h)
open(os.path.join(outdir, 'merged_ref.txt'), 'w', encoding='utf8').write('\n'.join(out) + '\n')
open(os.path.join(outdir, 'simplelits_s.txt'), 'w', encoding='utf8').write('\n'.join(sl) + '\n')
with open(os.path.join(outdir, 'conflicts.tsv'), 'w', encoding='utf8') as f:
    f.write('idx\tchapter\tocr\tmerged(S)\tcontext\n')
    for r in conf: f.write('\t'.join(map(str, r)) + '\n')
ind = [s2t.convert(h) for i, h in lines if h != '#']
open(os.path.join(outdir, 'zfl_simplelits.txt'), 'w', encoding='utf8').write(
    '# 朱楓林集十卷 參校本二：SimpleLits（傳碩公版書，底本美國國會圖書館藏萬曆本）簡體全文，OpenCC s2t 轉繁，不與 OCR 參校本混合。不分行（line_is_column: false）；只留漢字，一段一行；原文 ? 占位處已丟。\n'
    + '\n'.join(ind) + '\n')
json.dump(stats, open(os.path.join(outdir, 'stats.json'), 'w'), ensure_ascii=False, indent=1)
print(json.dumps(stats, ensure_ascii=False, indent=1))

import json,glob,collections,sys
P='/home/user/98y6h42f41-zhu-feng-lin-ji/products/1'
R='/tmp/claude-0/bench/exp/zfl-nohuman-1/A/1'
def cells(d,step):
    out={}
    for f in glob.glob(f'{d}/{step}/p*.json'):
        j=json.load(open(f)); j=j.get(step) or j.get('char_index') or j
        for col in j['columns']:
            for c in col['chars']: out[c['id']]=c
    return out
prod=cells(P,'seed_admit'); run=cells(R,'seed_admit'); box=cells(P,'cell_shrink'); gm=cells(P,'glyph_match')
def iou(a,b):
    x0,y0=max(a[0],b[0]),max(a[1],b[1]);x1,y1=min(a[2],b[2]),min(a[3],b[3])
    i=max(0,x1-x0)*max(0,y1-y0); u=(a[2]-a[0])*(a[3]-a[1])+(b[2]-b[0])*(b[3]-b[1])-i
    return i/u if u>0 else 0
bypage=collections.defaultdict(list)
for k,c in box.items():
    bypage[int(k.split(':')[1])].append((k,c['bbox_page']))
gold={}
# a) 现行包里人裁已落格
for k,c in prod.items():
    if c.get('channel')=='human' and c.get('char'): gold[k]=('char',c['char'],'现行人裁')
# b) dataset 分片 active 条目按框对格
nm=0
for l in open('/home/user/open-guji-dataset/decide-bench/book-human/98y6h42f41/items.jsonl'):
    it=json.loads(l); a=it['anchor']
    if a['vol']!='1' or it['status']!='active' or not a.get('bbox'): continue
    cs=sorted(((iou(a['bbox'],b),k) for k,b in bypage[a['page']]),reverse=True)
    if not cs or cs[0][0]<0.5: nm+=1; continue
    k=cs[0][1]; e=it['expected']
    gold.setdefault(k,(e['status'],e.get('char'),it['stratum']))
V={}
try:
    import open_guji_cv.core.variants as vv
except Exception: vv=None
def same_variant(a,b):
    try:
        from open_guji_cv.config import hanzi
    except Exception: pass
    return False
res=collections.Counter(); bad=[]
for k,(st,ch,src) in gold.items():
    r=run.get(k)
    if r is None: res['缺格']+=1; continue
    if st!='char':
        res[('非字/切坏金标', '放行' if r.get('admit') else '拦住')]+=1
        if r.get('admit'): bad.append((k,st,r.get('char'),r.get('channel')))
        continue
    top=[x[0] for x in (gm.get(k,{}).get('candidates') or [])[:1]]
    if r.get('admit'):
        if r.get('char')==ch: res['放对']+=1
        else: res['放错（含异体）']+=1; bad.append((k,ch,r.get('char'),r.get('channel')))
    else:
        res['拦住·首选对' if r.get('char')==ch or (top and top[0]==ch) else '拦住·首选错']+=1
print('金标格',len(gold),'框对不上',nm); 
for k,v in res.most_common(): print(k,v)
print('--- 放错/非字被放行'); [print(b) for b in bad]
tot=collections.Counter(bool(c.get('admit')) for c in run.values())
print('关人裁全册：放行',tot[True],'待审',tot[False],'共',len(run))

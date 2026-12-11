#!/usr/bin/env python3
"""A/B 两路标点比对：按字位把每个字后的点号、前缀、专名取出，列出不一致处。用法：compare.py SEGDIR A B"""
import json,re,sys,glob,os,collections
seg,A,B=sys.argv[1:4]
POINT=set('，。、；：？！');OPEN=set('「『《');CLOSE=set('」』》')
TAG=re.compile(r'⟦(人|地|官|朝|号|號):([^⟦⟧\n]+)⟧')
def parse(text):
    """返回 (chars, after{i:str}, before{i:str}, heads{i:prefix}, ents[(type,s,e)])"""
    chars=[];after=collections.defaultdict(str);before=collections.defaultdict(str);heads={};ents=[]
    for li,line in enumerate([l for l in text.split('\n') if l.strip()]):
        m=re.match(r'【(卷|題|作者)】',line);first=len(chars)
        if m: heads[first]=m.group(1);line=line[m.end():]
        else: heads[first]=''  # 段首
        j=0
        while j<len(line):
            t=TAG.match(line,j)
            if t:
                s=len(chars)
                for ch in t.group(2):chars.append(ch)
                ents.append((t.group(1),s,len(chars)));j=t.end();continue
            ch=line[j];j+=1
            if ch in POINT or ch in CLOSE:
                if chars: after[len(chars)-1]+=ch
            elif ch in OPEN: before[len(chars)]+=ch
            else: chars.append(ch)
    return chars,after,before,heads,ents
tot=0;diffs=[]
for f in sorted(glob.glob(f'{seg}/S*.idx.json')):
    n=os.path.basename(f).split('.')[0]
    idx=json.load(open(f))
    a=parse(json.load(open(f'{A}/{n}.json'))['text']);b=parse(json.load(open(f'{B}/{n}.json'))['text'])
    assert a[0]==b[0]==[c[2] for c in idx],n
    N=len(idx)
    cnt_a=sum(len(v) for v in a[1].values());cnt_b=sum(len(v) for v in b[1].values())
    dd=[]
    for i in range(N):
        if a[1].get(i,'')!=b[1].get(i,'') or a[2].get(i,'')!=b[2].get(i,''):dd.append(('pt',i))
        if a[3].get(i)!=b[3].get(i):dd.append(('head',i))
    ea=set(a[4]);eb=set(b[4])
    for e in sorted(ea^eb):dd.append(('ent',e[1]))
    ctx=lambda i:''.join(a[0][max(0,i-8):i+1])+'|'+''.join(a[0][i+1:i+5])
    print(n,'points A',cnt_a,'B',cnt_b,'分歧',len(dd),'实体 A',len(ea),'B',len(eb),'同',len(ea&eb))
    for k,i in dd: diffs.append((n,k,i,ctx(i),a[1].get(i,''),b[1].get(i,''),a[3].get(i),b[3].get(i)))
json.dump(diffs,open('diffs.json','w'),ensure_ascii=False)
print(len(diffs),'total diffs')

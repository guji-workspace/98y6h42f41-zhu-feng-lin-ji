#!/usr/bin/env python3
"""把合稿（out/C/Sxx.json）转成 book-text 的 punct/entity v0.4 草稿（按 u）。
用法：to_punct_zfl.py SEGDIR OUTC OUTDIR BOOK VOL
段间是否另起一段：上一段末行是题/卷/作者行，或以。！？」』收尾，或下一段首行有前缀 → 断；否则视为跨页接续（不断）。"""
import json,re,sys,glob,os
seg,outc,od,book,vol=sys.argv[1:6]
OPEN=set('《「『');CLOSE=set('》」』');POINT=set('，。、；：？！')
TYPE={'人':'people','地':'place','官':'office','朝':'dynasty','号':'reign','號':'reign'}
TAG=re.compile(r'⟦(人|地|官|朝|号|號):([^⟦⟧\n]+)⟧')
puncts=[];ents=[];eid=0;prev=None;prev_kind=None;prev_endpunct=False
SRC='claude:zfl-dianjiao-0.1'
for f in sorted(glob.glob(f'{seg}/S*.idx.json')):
    n=os.path.basename(f).split('.')[0]
    idx=json.load(open(f));O=json.load(open(f'{outc}/{n}.json'))
    ptr=0
    lines=[l for l in O['text'].split('\n') if l.strip()]
    for li,line in enumerate(lines):
        m=re.match(r'【(卷|題|作者)】',line);head=m.group(1) if m else None
        if m: line=line[m.end():]
        toks=[];spans=[];j=0
        while j<len(line):
            t=TAG.match(line,j)
            if t:
                s=sum(1 for x in toks if x[0]=='c')
                for ch in t.group(2): toks.append(('c',ch))
                spans.append((TYPE[t.group(1)],s,s+len(t.group(2))));j=t.end();continue
            ch=line[j];j+=1
            toks.append(('p' if ch in POINT or ch in OPEN or ch in CLOSE else 'c',ch))
        cells=[]
        for k,ch in toks:
            if k=='c':
                u,anc,c0=idx[ptr];ptr+=1;assert c0==ch,(n,li,ch,c0);cells.append((u,anc,c0))
        if not cells: continue
        # 断段
        need_break=False
        if prev is not None:
            if li>0: need_break=True
            else: need_break=(head is not None) or prev_kind in('卷','題','作者') or prev_endpunct
        if need_break:
            pu,pa,pc=prev;puncts.append(dict(mark='\n\n',kind='break',pos='after',pre_char=pc,anchor=pa,u=pu,source=SRC))
        if head in('卷','題'):
            u,anc,_=cells[0];puncts.append(dict(mark='#' if head=='卷' else '##',kind='heading',pos='before',anchor=anc,u=u,source=SRC))
        ci=0;lastmark=''
        for k,ch in toks:
            if k=='c': ci+=1;continue
            if ch in OPEN:
                if ci<len(cells):
                    u,anc,c0=cells[ci];puncts.append(dict(mark=ch,kind='point',pos='before',pre_char=c0,anchor=anc,u=u,source=SRC))
            elif ci>0:
                u,anc,c0=cells[ci-1];puncts.append(dict(mark=ch,kind='point',pos='after',pre_char=c0,anchor=anc,u=u,source=SRC))
        lastmark=''.join(ch for k,ch in toks if k=='p')[-1:] if toks and toks[-1][0]=='p' else ''
        for ty,s,e in spans:
            eid+=1;u0,a0,_=cells[s];u1,a1,_=cells[e-1];txt=''.join(x[2] for x in cells[s:e])
            ents.append(dict(id=f'e{eid:05d}',type=ty,text=txt,anchor=dict(start=a0,end=a1),u_start=u0,u_end=u1,target=dict(status='new_candidate',canonical_name=txt),source=SRC))
        prev=cells[-1];prev_kind=head;prev_endpunct=lastmark in('。','！','？','」','』')
    assert ptr==len(idx),(n,ptr,len(idx))
base=dict(book_id=book,volume=int(vol))
json.dump(dict(**{'$schema':'https://open-guji.org/schema/punct/v0.4.json','version':'0.1.0'},**base,punctuations=puncts),open(f'{od}/{vol}.punct.draft.json','w'),ensure_ascii=False,indent=1)
json.dump(dict(**{'$schema':'https://open-guji.org/schema/entity/v0.4.json','version':'0.1.0'},**base,entities=ents),open(f'{od}/{vol}.entity.draft.json','w'),ensure_ascii=False,indent=1)
print('puncts',len(puncts),'ents',len(ents))

#!/usr/bin/env python3
"""校验：输出 text 去标点/前缀/标签后的汉字流须等于段 idx 的字流。用法：check_out.py SEGDIR OUTDIR"""
import json,re,sys,glob,os
seg,out=sys.argv[1:3]
PUNC=set('，。、；：？！「」『』《》·　⏎\n ')
TAG=re.compile(r'⟦(人|地|官|朝|号|號):([^⟦⟧\n]+)⟧')
bad=0
for f in sorted(glob.glob(f'{seg}/S*.idx.json')):
    n=os.path.basename(f).split('.')[0]
    exp=''.join(c[2] for c in json.load(open(f)))
    try:o=json.load(open(f'{out}/{n}.json'))
    except Exception as e: print(n,'无输出',e);bad+=1;continue
    t=TAG.sub(lambda m:m.group(2),o['text']);t=re.sub(r'【(卷|題|作者)】','',t)
    s=''.join(ch for ch in t if ch not in PUNC)
    if re.sub(r'[^⟦⟧]','',TAG.sub('',o['text'])): print(n,'标签不成对');bad+=1
    if s!=exp:
        j=next((j for j,(x,y) in enumerate(zip(s,exp)) if x!=y),min(len(s),len(exp)))
        print(n,'汉字流不一致',len(s),len(exp),j,s[max(0,j-6):j+6],'|',exp[max(0,j-6):j+6]);bad+=1
    else: print(n,'OK',len(exp),'suspects',len(o.get('suspects',[])))
sys.exit(bad)

#!/usr/bin/env python3
"""验收六项自检的前几项：引号书名号成对、相邻点号异常、重复记录。用法：selfcheck.py char.json punct.json"""
import json,sys,collections
ch=json.load(open(sys.argv[1]));pu=json.load(open(sys.argv[2]))
chars=[];byu={}
for p in ch['pages']:
    for c in p['columns']:
        for x in c['cells']: byu[x['u']]=len(chars);chars.append(x['c'])
ev=collections.defaultdict(lambda:{'b':[],'a':[],'brk':False})
for p in pu['punctuations']:
    i=byu[p['u']];assert chars[i]==p.get('pre_char',chars[i]),(p,chars[i])
    if p['kind']=='break': ev[i]['brk']=True
    elif p['kind']=='point': ev[i]['b' if p['pos']=='before' else 'a'].append(p['mark'])
pairs={'「':'」','『':'』','《':'》'};stack=[];bad=[];para_start=0;adj=[]
n=len(chars);out=''
def flush(end):
    global stack
    if stack: bad.append((para_start,end,stack[:]));stack=[]
for i in range(n):
    for m in ev[i]['b']:
        stack.append(m)
    for m in ev[i]['a']:
        if m in '」』》':
            if stack and pairs[stack[-1]]==m: stack.pop()
            else: bad.append((i,'多余闭',m,''.join(chars[max(0,i-10):i+1])))
    if ev[i]['brk']: flush(i);para_start=i+1
    a=ev[i]['a']
    if len(a)>=2:
        s=''.join(a)
        if any(x in '，。、；：？！' for x in a[:-1]) : adj.append((i,s,''.join(chars[max(0,i-8):i+1])))
flush(n)
print('引号书名号不成对',len(bad));[print(' ',b if len(str(b))<200 else str(b)[:200]) for b in bad[:20]]
print('相邻点号异常',len(adj));[print(' ',a) for a in adj[:15]]

#!/usr/bin/env python3
"""朱楓林集专名对库：调 manager tools/dianjiao/entity_match/match.py 的 match()，对 entity.json 逐条出匹配结果表（不改文件）。
用法：match_zfl.py char.json entity.json BOOK_INDEX_ROOT MATCH_DIR out.tsv"""
import json,sys,collections
sys.path.insert(0,sys.argv[4])
import match as M
ch=json.load(open(sys.argv[1]));ent=json.load(open(sys.argv[2]))
chars=[];byu={}
for p in ch['pages']:
    for c in p['columns']:
        for x in c['cells']: byu[x['u']]=len(chars);chars.append(x['c'])
idx=M.build_index(sys.argv[3]);alias=M.tsv(M.HERE+'/alias.tsv');annot=M.tsv(M.HERE+'/annotators.tsv')
TAG={'people':'人','place':'地','office':'官','dynasty':'邦','reign':'時'}
out=[];st=collections.Counter()
for e in ent['entities']:
    i=byu[e['u_start']];j=byu[e['u_end']]
    ctx=''.join(chars[max(0,i-30):j+31])
    r=M.match(dict(tag=TAG[e['type']],text=e['text'],ctx=ctx),idx,alias,annot)
    # 附候选的朝代与名字便于复核
    cands=r.get('cands') or []
    info=[]
    recs={x[0]:x for v in idx.get(M.K(alias[e['text']][0] if e['text'] in alias else e['text']),[]) for x in [v]}
    for c in cands[:5]:
        x=recs.get(c)
        if x: info.append(f'{x[3]}/{x[2]}/{x[4]}')
    st[(e['type'],r['status'])]+=1
    out.append((e['id'],e['type'],e['text'],r['status'],r.get('by',''),';'.join(cands),'|'.join(info),r.get('n',''),ctx[20:60]))
for k,v in sorted(st.items()):print(k,v)
open(sys.argv[5],'w').write('\n'.join('\t'.join(map(str,o)) for o in out)+'\n')

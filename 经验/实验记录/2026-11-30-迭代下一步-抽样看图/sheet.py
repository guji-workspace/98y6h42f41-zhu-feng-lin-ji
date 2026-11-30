import csv,random,os,sys
from PIL import Image,ImageDraw,ImageFont
reason,n,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]
F='/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'
font=ImageFont.truetype(F,22); sm=ImageFont.truetype(F,13)
rows=[r for r in csv.DictReader(open('/tmp/claude-0/ps2/o/cells.tsv'),delimiter='\t') if r['pending_reason']==reason]
random.seed(7); s=random.sample(rows,min(n,len(rows)))
cols=10; W=Image.new('RGB',(cols*130,((len(s)+cols-1)//cols)*170),'white'); d=ImageDraw.Draw(W)
miss=0
for i,r in enumerate(s):
    p,c,sl=r['cell'].split(':'); fn=f'cache/1/char_patch/p{int(p):04d}c{int(c):02d}s{int(sl):02d}.png'
    if not os.path.exists(fn): fn=f'cache/1/char_patch/p{int(p):04d}c{int(c):02d}s{sl}.png'
    x,y=(i%cols)*130,(i//cols)*170
    if os.path.exists(fn):
        im=Image.open(fn).convert('L'); im.thumbnail((110,110)); W.paste(im,(x+10,y+5))
    else: miss+=1
    d.text((x+3,y+118),f"{i}参{r['ref'] or '-'}机{r['top'] or '-'}",fill='blue',font=font)
    d.text((x+3,y+145),r['cell'],fill='gray',font=sm)
W.save(out); print('missing',miss)
for i,r in enumerate(s): print(i,r['cell'],r['ref'],r['top'],r['tok'],r['detail'][:40],sep='\t')

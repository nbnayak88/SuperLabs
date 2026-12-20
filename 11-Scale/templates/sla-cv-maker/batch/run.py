import sys,os,json,subprocess,glob,re
sys.path.insert(0,'/home/claude/gen/batch')
import gen,bld
from data import D
from PIL import Image
OUT='/home/claude/gen/batch/out'; os.makedirs(OUT,exist_ok=True)
ST='/home/claude/gen/batch/state.json'
state=json.load(open(ST)) if os.path.exists(ST) else {}
def fname(x):
    words=re.sub(r'[^A-Za-z0-9 ]','',x['name']).title().replace(' ','')
    return f"Niladri_Nayak_{x['dk'].upper()}_{x['id']}_{words}_CV" if not x['general'] else f"Niladri_Nayak_{x['dk'].upper()}_General_All12Streams_CV"
ALL=[]
for dk in D: ALL+=gen.items(dk)+[gen.general(dk)]
def ink(path):
    im=Image.open(path).convert('L'); w,h=im.size; px=im.load()
    rows=[y for y in range(h) if any(px[x,y]<190 for x in range(0,w,2))]
    return (rows[0],rows[-1],h) if rows else (0,0,h)
def measure(pdf):
    n=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',pdf],capture_output=True,text=True).stdout).group(1))
    if n<2: return n,0.0
    base=pdf[:-4]
    subprocess.run(['pdftoppm','-r','40','-f','1','-l','2','-gray','-png',pdf,base+'_m'],check=True)
    p1=sorted(glob.glob(base+'_m-*1.png'))[0]; p2=sorted(glob.glob(base+'_m-*2.png'))[0]
    a0,a1,h=ink(p1); b0,b1,_=ink(p2)
    for f in glob.glob(base+'_m-*.png'): os.remove(f)
    return n,(b1-b0)/(a1-a0)
def round_(only=None):
    todo=[x for x in ALL if (only is None or gen.slug(x) in only)]
    for x in todo:
        s=gen.slug(x); st=state.setdefault(s,{'k':2,'done':False})
        if st['done']: continue
        d=f"{OUT}/{s}"; os.makedirs(d,exist_ok=True)
        bld.build(gen.content(x,st['k']),gen.title2(x),f"{d}/{fname(x)}.docx")
    # convert batch
    pend=[f"{OUT}/{gen.slug(x)}/{fname(x)}.docx" for x in todo if not state[gen.slug(x)]['done']]
    for i in range(0,len(pend),12):
        subprocess.run(['python3','/mnt/skills/public/docx/scripts/office/soffice.py','--headless','--convert-to','pdf','--outdir','/tmp/pdfout']+pend[i:i+12],capture_output=True)
    for x in todo:
        s=gen.slug(x); st=state[s]
        if st['done']: continue
        pdf=f"/tmp/pdfout/{fname(x)}.pdf"; n,fill=measure(pdf); st['pages']=n; st['fill']=round(fill,2)
        if n==2 and 0.80<=fill<=0.98: st['done']=True
        elif n>2: st['k']-=1
        elif fill<0.80: st['k']+=1
        else: st['k']-=1
        if st['k']<-4 or st['k']>6: st['done']=True; st['warn']=True
    json.dump(state,open(ST,'w'),indent=1)
if __name__=='__main__':
    os.makedirs('/tmp/pdfout',exist_ok=True)
    for r in range(int(sys.argv[1]) if len(sys.argv)>1 else 1):
        round_()
        left=[s for s,v in state.items() if not v['done']]
        print('round',r,'left',len(left),flush=True)
        if not left: break

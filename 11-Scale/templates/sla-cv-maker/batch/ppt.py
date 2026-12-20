import re,sys
from pptx import Presentation
from pptx.util import Inches,Pt,Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
NAVY=RGBColor(0x0C,0x12,0x38); NAVY2=RGBColor(0x16,0x1D,0x52); LIME=RGBColor(0xA3,0xE6,0x35); GREEN=RGBColor(0x16,0xA3,0x4A); MINT=RGBColor(0x6C,0xC1,0x9A)
WHITE=RGBColor(255,255,255); INK=RGBColor(0x13,0x19,0x36); MUTED=RGBColor(0x4B,0x53,0x73); BG=RGBColor(0xF5,0xF7,0xFB)
PHOTO='/home/claude/work/a/word/media/image3.png'
def clean(t): return t.replace('**','')
def parse(content):
    S={};cur=None;role=None;roles=[]
    for l in content.splitlines():
        if not l.strip(): continue
        k,t=l.split('|',1)
        if k=='S': cur=t; S[cur]=[]; role=None
        elif k=='J': role={'title':t,'meta':'','b':[]}; roles.append(role)
        elif k=='L' and role is not None and not role['meta']: role['meta']=t
        elif k=='B':
            (role['b'] if cur=='Professional Experience' and role is not None else S[cur]).append(t)
    return S,roles
def rect(sl,x,y,w,h,fill,line=None,shape=MSO_SHAPE.RECTANGLE):
    s=sl.shapes.add_shape(shape,x,y,w,h); s.fill.solid(); s.fill.fore_color.rgb=fill
    if line is None: s.line.fill.background()
    else: s.line.color.rgb=line
    s.shadow.inherit=False; return s
def text(sl,x,y,w,h,paras,size=14,color=INK,bold=False,anchor=MSO_ANCHOR.TOP,align=PP_ALIGN.LEFT,bullet=False,space=4):
    tb=sl.shapes.add_textbox(x,y,w,h); tf=tb.text_frame; tf.word_wrap=True; tf.vertical_anchor=anchor
    tf.margin_left=tf.margin_right=Inches(0.05); tf.margin_top=tf.margin_bottom=Inches(0.03)
    first=True
    for p_ in paras:
        p=tf.paragraphs[0] if first else tf.add_paragraph(); first=False
        p.alignment=align; p.space_after=Pt(space)
        parts=re.split(r'\*\*',p_)
        if bullet:
            r=p.add_run(); r.text='•  '; r.font.size=Pt(size); r.font.color.rgb=GREEN; r.font.bold=True; r.font.name='Calibri'
        for i,part in enumerate(parts):
            if not part: continue
            r=p.add_run(); r.text=part; r.font.size=Pt(size); r.font.name='Calibri'; r.font.color.rgb=color; r.font.bold=bold or (i%2==1)
    return tb
def header(prs,sl,title,sub=None):
    rect(sl,0,0,prs.slide_width,Inches(1.0),NAVY)
    rect(sl,0,Inches(1.0),prs.slide_width,Inches(0.06),LIME)
    text(sl,Inches(0.5),Inches(0.18),Inches(10.5),Inches(0.7),[title],size=28,color=WHITE,bold=True,anchor=MSO_ANCHOR.MIDDLE)
    if sub: text(sl,Inches(7.5),Inches(0.3),Inches(5.4),Inches(0.5),[sub],size=12,color=LIME,align=PP_ALIGN.RIGHT,anchor=MSO_ANCHOR.MIDDLE)
def footer(prs,sl,n,label):
    text(sl,Inches(0.5),Inches(7.05),Inches(9),Inches(0.35),[f"Dr. Niladri Bihari Nayak  |  {label}"],size=10,color=MUTED)
    text(sl,Inches(11.8),Inches(7.05),Inches(1.0),Inches(0.35),[str(n)],size=10,color=MUTED,align=PP_ALIGN.RIGHT)
def fit(items,base=15,lo=11,cap=1500):
    tot=sum(len(clean(i)) for i in items); s=base
    while s>lo and tot*(s/12.0)**2>cap*1.0: s-=1
    return s
def short(items,n,maxlen=230):
    out=[i for i in items if len(clean(i))<=maxlen]
    return (out if len(out)>=n else items)[:n]
def build(content,title2,desig,out):
    S,roles=parse(content)
    prs=Presentation(); prs.slide_width=Inches(13.333); prs.slide_height=Inches(7.5)
    blank=prs.slide_layouts[6]
    # 1 title
    sl=prs.slides.add_slide(blank); rect(sl,0,0,prs.slide_width,prs.slide_height,NAVY)
    rect(sl,Inches(8.9),Inches(-1.2),Inches(6),Inches(6),MINT,shape=MSO_SHAPE.OVAL)
    rect(sl,Inches(10.0),Inches(4.3),Inches(5),Inches(5),LIME,shape=MSO_SHAPE.OVAL)
    pic=sl.shapes.add_picture(PHOTO,Inches(9.35),Inches(1.7),Inches(3.0),Inches(3.0))
    text(sl,Inches(0.7),Inches(1.5),Inches(8),Inches(0.9),["Dr. Niladri Bihari Nayak"],size=40,color=WHITE,bold=True)
    text(sl,Inches(0.7),Inches(2.55),Inches(8),Inches(1.6),[title2],size=24,color=LIME,bold=True)
    text(sl,Inches(0.7),Inches(4.2),Inches(8),Inches(0.6),["Lead Enterprise Solution Architect  |  18+ years  |  TOGAF certified  |  Doctorate in Strategic Management"],size=14,color=WHITE)
    text(sl,Inches(0.7),Inches(5.4),Inches(8),Inches(0.5),["Architecting Experiences for a Better World"],size=16,color=MINT,bold=True)
    text(sl,Inches(0.7),Inches(6.3),Inches(8),Inches(0.4),["connect@niladrinayak.in   |   connect@successlabsacademy.com"],size=13,color=WHITE)
    # 2 profile
    sl=prs.slides.add_slide(blank); header(prs,sl,"Profile","Professional summary")
    it=S['Professional Summary']; sz=fit(it,19,12,3000)
    text(sl,Inches(0.6),Inches(1.5),Inches(12.1),Inches(5.4),it,size=sz,bullet=True,space=14)
    footer(prs,sl,2,title2)
    # 3 competencies grid
    sl=prs.slides.add_slide(blank); header(prs,sl,"Core competencies","Focus and architecture lens")
    comps=S['Core Competencies'][:6]
    for i,c in enumerate(comps):
        m=re.match(r'\*\*(.+?):\*\*\s*(.*)',c); h,b=(m.group(1),m.group(2)) if m else ('',c)
        if len(b)>230: b=b[:b.rfind(' ',0,225)].rstrip(';,')+' …'
        col,row=i%2,i//2; x=Inches(0.5+col*6.2); y=Inches(1.35+row*1.85)
        rect(sl,x,y,Inches(6.0),Inches(1.7),WHITE,line=RGBColor(0xDF,0xE3,0xEE)); rect(sl,x,y,Inches(0.09),Inches(1.7),GREEN)
        text(sl,x+Inches(0.2),y+Inches(0.08),Inches(5.7),Inches(0.4),[h],size=14,color=NAVY,bold=True)
        text(sl,x+Inches(0.2),y+Inches(0.5),Inches(5.7),Inches(1.2),[b],size=12,color=MUTED)
    footer(prs,sl,3,title2)
    # 4 independent
    r0=roles[0]; sl=prs.slides.add_slide(blank); header(prs,sl,r0['title'],r0['meta'])
    it=short(r0['b'],7,250); sz=fit(it,17,12,2600)
    text(sl,Inches(0.6),Inches(1.4),Inches(12.1),Inches(5.5),it,size=sz,bullet=True,space=8)
    footer(prs,sl,4,title2)
    # 5 other roles
    sl=prs.slides.add_slide(blank); header(prs,sl,"Earlier experience","KPMG  |  Deloitte  |  PwC  |  Wipro")
    cols=[(roles[1],3),(roles[2],3),(roles[3],1),(roles[4],1)]
    # left column KPMG, Deloitte; right PwC, Wipro
    layout=[(roles[1],0.5,1.35,6.0,2.7,3),(roles[2],0.5,4.1,6.0,2.8,3),(roles[3],6.8,1.35,6.0,2.1,2),(roles[4],6.8,3.5,6.0,2.1,2)]
    for r,x,y,w,h,n in layout:
        rect(sl,Inches(x),Inches(y),Inches(w),Inches(h),WHITE,line=RGBColor(0xDF,0xE3,0xEE))
        text(sl,Inches(x+0.15),Inches(y+0.05),Inches(w-0.3),Inches(0.35),[r['title']],size=13,color=NAVY,bold=True)
        text(sl,Inches(x+0.15),Inches(y+0.38),Inches(w-0.3),Inches(0.3),[r['meta']],size=10,color=GREEN,bold=True)
        its=[b for b in r['b'] if not b.startswith('Key clients')]; its=short(its,n,170)
        text(sl,Inches(x+0.15),Inches(y+0.7),Inches(w-0.3),Inches(h-0.75),its,size=11.5,bullet=True,space=3)
    rect(sl,Inches(6.8),Inches(5.75),Inches(6.0),Inches(1.15),NAVY)
    text(sl,Inches(7.0),Inches(5.82),Inches(5.6),Inches(1.0),["Memberships: Association of Enterprise Architects, Business Architecture Guild, NHRDN India, IIBA"],size=11,color=WHITE,anchor=MSO_ANCHOR.MIDDLE)
    footer(prs,sl,5,title2)
    # 6 education & certs
    sl=prs.slides.add_slide(blank); header(prs,sl,"Education and certifications","")
    for x,t,key,w in ((0.5,"Education",'Education',4.0),(4.7,"Certifications",'Certifications',4.4),(9.3,"Professional memberships",'Professional Memberships',3.6)):
        rect(sl,Inches(x),Inches(1.35),Inches(w),Inches(5.4),WHITE,line=RGBColor(0xDF,0xE3,0xEE)); rect(sl,Inches(x),Inches(1.35),Inches(w),Inches(0.08),GREEN)
        text(sl,Inches(x+0.15),Inches(1.5),Inches(w-0.3),Inches(0.4),[t],size=15,color=NAVY,bold=True)
        text(sl,Inches(x+0.15),Inches(2.0),Inches(w-0.3),Inches(4.6),S[key],size=13,bullet=True,space=8)
    footer(prs,sl,6,title2)
    # 7 close
    sl=prs.slides.add_slide(blank); rect(sl,0,0,prs.slide_width,prs.slide_height,NAVY)
    rect(sl,Inches(9.6),Inches(3.8),Inches(6),Inches(6),MINT,shape=MSO_SHAPE.OVAL)
    text(sl,Inches(0.8),Inches(1.8),Inches(11),Inches(1),["Let's connect"],size=44,color=WHITE,bold=True)
    text(sl,Inches(0.8),Inches(3.0),Inches(11),Inches(1.0),[desig],size=20,color=LIME,bold=True)
    text(sl,Inches(0.8),Inches(4.1),Inches(11),Inches(1.2),["connect@niladrinayak.in","connect@successlabsacademy.com"],size=20,color=WHITE)
    text(sl,Inches(0.8),Inches(5.6),Inches(11),Inches(0.6),["SuccessLabs Academy  |  Architecting Experiences for a Better World"],size=14,color=MINT)
    prs.save(out)

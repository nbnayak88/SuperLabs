import re,os,shutil,zipfile,subprocess,sys
W='/home/claude/work/a'
RP='<w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Calibri"/>'
def esc(t): return t.replace('&','&amp;')
def runs(t,allbold=False):
    out=''
    for k,part in enumerate(re.split(r'\*\*',t)):
        if not part: continue
        b='<w:b/>' if (k%2==1 or allbold) else ''
        out+=f'<w:r><w:rPr>{RP}{b}<w:w w:val="110"/><w:sz w:val="16"/><w:szCs w:val="16"/></w:rPr><w:t xml:space="preserve">{esc(part)}</w:t></w:r>'
    return out
def sec(t): return f'<w:p><w:pPr><w:pStyle w:val="Heading1"/><w:keepNext/><w:spacing w:before="200" w:after="40"/><w:rPr>{RP}<w:sz w:val="16"/><w:szCs w:val="16"/></w:rPr></w:pPr>{runs(t)}</w:p>'
def job(t): return f'<w:p><w:pPr><w:pStyle w:val="Heading1"/><w:keepNext/><w:spacing w:before="140" w:after="40"/><w:rPr>{RP}<w:sz w:val="16"/><w:szCs w:val="16"/></w:rPr></w:pPr>{runs(t)}</w:p>'
def line(t,bold=False): return f'<w:p><w:pPr><w:pStyle w:val="BodyText"/><w:keepNext/><w:spacing w:before="0" w:after="0"/><w:ind w:left="129" w:firstLine="0"/><w:rPr>{RP}<w:sz w:val="16"/><w:szCs w:val="16"/></w:rPr></w:pPr>{runs(t,bold)}</w:p>'
def bl(t): return f'<w:p><w:pPr><w:pStyle w:val="ListParagraph"/><w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr><w:tabs><w:tab w:val="left" w:pos="609"/></w:tabs><w:spacing w:before="40"/><w:ind w:left="609" w:right="300" w:hanging="291"/><w:rPr>{RP}<w:sz w:val="16"/><w:szCs w:val="16"/></w:rPr></w:pPr>{runs(t)}</w:p>'
E1,E2='connect@niladrinayak.in','connect@successlabsacademy.com'
def build(content, title2, out_docx):
    d=open(W+'/word/document.xml',encoding='utf8').read()
    d=d.replace('Enterprise Solution Architect –','Lead Enterprise Solution Architect –')
    d=d.replace('SAP S/4 HANA HCM &amp; SuccessFactors (8X Certified)',esc(title2))
    i=d.rfind('Summary</w:t>'); s=d.rfind('<w:p ',0,i); e=d.rfind('<w:sectPr'); sect=d[e:]
    out=''
    for l in content.splitlines():
        if not l.strip(): continue
        k,t=l.split('|',1); out+={'S':sec,'J':job,'L':line,'B':bl}[k](t)
    out+=f'<w:p><w:pPr><w:pStyle w:val="BodyText"/><w:spacing w:before="160"/><w:ind w:left="129" w:firstLine="0"/><w:rPr>{RP}<w:b/><w:sz w:val="16"/><w:szCs w:val="16"/></w:rPr></w:pPr>{runs("References available upon request",True)}</w:p>'
    nd=d[:s]+out+sect
    # emails
    pat=re.compile(r'<w:hyperlink r:id="(rId\d+)">(<w:r><w:rPr>.*?</w:rPr>)<w:t>nirnayak@outlook\.com</w:t></w:r></w:hyperlink>',re.S)
    n=[0]
    def sub(m):
        rp=m.group(2); rid='rId901' if n[0]==0 else 'rId902'; n[0]+=1
        sep='</w:p><w:p><w:pPr><w:spacing w:before="42"/><w:ind w:left="396"/><w:rPr><w:sz w:val="17"/></w:rPr></w:pPr>'
        return ('<w:hyperlink r:id="%s">%s<w:t>%s</w:t></w:r></w:hyperlink>'%(m.group(1),rp,E1)+sep+'<w:hyperlink r:id="%s">%s<w:t>%s</w:t></w:r></w:hyperlink>'%(rid,rp,E2))
    nd=pat.sub(sub,nd)
    assert n[0]==2 and 'outlook' not in nd
    rl=open(W+'/word/_rels/document.xml.rels',encoding='utf8').read().replace('mailto:nirnayak@outlook.com','mailto:'+E1)
    rl=rl.replace('</Relationships>','<Relationship Id="rId901" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink" Target="mailto:%s" TargetMode="External"/><Relationship Id="rId902" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink" Target="mailto:%s" TargetMode="External"/></Relationships>'%(E2,E2))
    num=open(W+'/word/numbering.xml',encoding='utf8').read()
    num=num.replace('<w:lvlText w:val="&amp;"/><w:lvlPicBulletId w:val="0"/>','<w:lvlText w:val="•"/>',1)
    num=re.sub(r'(<w:lvl w:ilvl="0".*?</w:lvl>)',lambda m:m.group(1).replace('Times New Roman','Calibri').replace('w:val="14"','w:val="16"'),num,count=1,flags=re.S)
    over={'word/document.xml':nd,'word/_rels/document.xml.rels':rl,'word/numbering.xml':num}
    if os.path.exists(out_docx): os.remove(out_docx)
    with zipfile.ZipFile(out_docx,'w',zipfile.ZIP_DEFLATED) as z:
        names=['[Content_Types].xml']
        for root,_,fs in os.walk(W):
            for f in fs:
                rel=os.path.relpath(os.path.join(root,f),W).replace(os.sep,'/')
                if rel!='[Content_Types].xml': names.append(rel)
        for rel in names:
            if rel in over: z.writestr(rel,over[rel])
            else: z.write(os.path.join(W,rel),rel)

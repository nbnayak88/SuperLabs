import sys,os,json,re,shutil,subprocess
sys.path.insert(0,'/home/claude/gen/arch'); sys.path.insert(0,'/home/claude/gen/batch')
import agen as gen,ppt,arun as run
REPO='/home/claude/superlabs/11-Scale/cv/architecture'
MP='/home/claude/superlabs/11-Scale/templates/sla-cv-maker/make_page.py'
state=json.load(open('/home/claude/gen/arch/state.json'))
meta=[]
for x in run.ALL:
    s=gen.slug(x); k=state[s]['k']; fn=run.fname(x)
    d=f"{REPO}/{s}"; os.makedirs(d,exist_ok=True)
    shutil.copy(f"{run.OUT}/{s}/{fn}.docx",f"{d}/{fn}.docx")
    shutil.copy(f"/tmp/pdfout/{fn}.pdf",f"{d}/{fn}.pdf")
    content=gen.content(x,k)
    ppt.build(content,gen.title2(x),gen.desig(x),f"{d}/{fn}.pptx")
    prod=x['prod']; caps=x['scaps']; sd=x['sd']
    words=[re.escape(p.lower()) for p in prod]+[re.escape(' '.join(c.split()[:2]).lower()) for c in caps]
    foc='|'.join(dict.fromkeys(words))
    secw=[sd[1].lower(),sd[2].lower().replace('consumer disc.','consumer discretionary'),sd[4][0].split()[0],sd[4][1].split()[0],sd[5][0].split()[0],sd[8].split()[0]]
    secre='|'.join(dict.fromkeys(re.escape(w) for w in secw))+'|'+re.escape(x['sec'].lower())
    tags=[['foc',foc,x['sname']+' Architecture'],['sec',secre,x['sec']],
          ['int','integration|api|web services|idoc|odata|middleware|interface|integration suite','Integration'],
          ['ec','successfactors|employee central|payroll|\\bEC\\b|onboarding|recruiting|learning|succession','SuccessFactors & Payroll'],
          ['gov','governance|standards|design authority|assurance|decision records|review|decommission','Governance & Standards'],
          ['arch','architect|roadmap|leanix|aris|signavio|togaf|enterprise|target-state|s/4|reference','Enterprise Architecture']]
    stats=[['18+','years in enterprise solution delivery & architecture'],['8×','SAP SuccessFactors certifications'],['80+','integrated applications governed'],['20,000+','employees in payroll environments'],['2,000+','training hours delivered']]
    badges=[f"{x['sname']} architect",f"{x['sec']} sector",' · '.join(prod[:3]),'TOGAF certified','8× SAP SuccessFactors certified']
    env=dict(os.environ,CV_TAGS_JSON=json.dumps(tags),CV_STATS_JSON=json.dumps(stats),CV_BADGES_JSON=json.dumps(badges),
             CV_DL_DOCX=fn+'.docx',CV_DL_PDF=fn+'.pdf',CV_DL_PPTX=fn+'.pptx')
    r=subprocess.run(['python3',MP,f"{run.OUT}/{s}/{fn}.docx",f"{d}/index.html",gen.desig(x),'18+'],env=env,capture_output=True,text=True)
    if r.returncode: print('ERR',s,r.stderr[-400:]); sys.exit(1)
    meta.append(dict(slug=s,sid=x['sid'],sname=x['sname'],sec=x['sec'],secslug=x['secslug'],ban=x['ban'],fn=fn,fill=state[s]['fill']))
json.dump(meta,open('/home/claude/gen/arch/meta.json','w'),indent=1)
print('built',len(meta))

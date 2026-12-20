import sys,os,json,re,shutil,subprocess
sys.path.insert(0,'/home/claude/gen/batch')
import gen,ppt,run
from data import D
REPO='/home/claude/superlabs/11-Scale/cv/consulting'
MP='/home/claude/superlabs/11-Scale/templates/sla-cv-maker/make_page.py'
state=json.load(open('/home/claude/gen/batch/state.json'))
meta=[]
for x in run.ALL:
    s=gen.slug(x); k=state[s]['k']; fn=run.fname(x)
    d=f"{REPO}/{s}"; os.makedirs(d,exist_ok=True)
    shutil.copy(f"{run.OUT}/{s}/{fn}.docx",f"{d}/{fn}.docx")
    shutil.copy(f"/tmp/pdfout/{fn}.pdf",f"{d}/{fn}.pdf")
    content=gen.content(x,k)
    ppt.build(content,gen.title2(x),gen.desig(x),f"{d}/{fn}.pptx")
    prod=x['prod']; caps=x['caps']
    words=[re.escape(p.lower()) for p in prod]+[re.escape(' '.join(c.split()[:2]).lower()) for c in caps]
    foc='|'.join(dict.fromkeys(words))
    lab=x['name'] if not x['general'] else 'All 12 streams'
    tags=[['foc',foc,lab],['int','integration|api|web services|idoc|odata|middleware|interface|integration suite','Integration'],
          ['ec','successfactors|employee central|payroll|\\bEC\\b|onboarding|recruiting|learning|succession','SuccessFactors & Payroll'],
          ['gov','governance|standards|design authority|assurance|decision records|review|decommission','Governance & Standards'],
          ['dlv','training|testing|change|agile|migration|adoption|rollout|cutover','Delivery & Change'],
          ['arch','architect|roadmap|leanix|aris|signavio|togaf|enterprise|target-state|s/4|reference','Enterprise Architecture']]
    stats=[['18+','years in enterprise solution delivery & architecture'],['8×','SAP SuccessFactors certifications'],['80+','integrated applications governed'],['20,000+','employees in payroll environments'],['2,000+','training hours delivered']]
    dom=D[x['dk']]
    badges=[f"{dom['label']} architect",' · '.join(prod[:3]),'TOGAF certified','Doctorate in Strategic Management','8× SAP SuccessFactors certified']
    env=dict(os.environ,CV_TAGS_JSON=json.dumps(tags),CV_STATS_JSON=json.dumps(stats),CV_BADGES_JSON=json.dumps(badges),
             CV_DL_DOCX=fn+'.docx',CV_DL_PDF=fn+'.pdf',CV_DL_PPTX=fn+'.pptx')
    r=subprocess.run(['python3',MP,f"{run.OUT}/{s}/{fn}.docx",f"{d}/index.html",gen.desig(x),'18+'],env=env,capture_output=True,text=True)
    if r.returncode: print('ERR',s,r.stderr[-400:]); sys.exit(1)
    meta.append(dict(slug=s,dk=x['dk'],id=x['id'],name=x['name'],ban=x['ban'],general=x['general'],fn=fn,fill=state[s]['fill'],k=k))
json.dump(meta,open('/home/claude/gen/batch/meta.json','w'),indent=1)
print('built',len(meta))

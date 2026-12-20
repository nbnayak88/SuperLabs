import re,sys
sys.path.insert(0,'/home/claude/gen/batch')
from data import D
SRC=open(__import__('os').environ.get('CV_BASE_CONTENT','/home/claude/gen/content_dap.txt'),encoding='utf8').read().splitlines()
def L(n): return SRC[n-1].split('|',1)[1]
def kebab(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
def joinand(a):
    return ', '.join(a[:-1])+' and '+a[-1] if len(a)>1 else a[0]
OPT=[L(30),L(29),L(27),L(26)]   # droppable common lines (in drop order)

def items(dk):
    d=D[dk]; out=[]
    for i,s in enumerate(d['streams']):
        out.append(dict(dk=dk,i=i,id=s[0],name=s[1],ban=s[2],prod=s[3],caps=s[4],hook=s[5],general=False))
    return out
def general(dk):
    d=D[dk]; ss=d['streams']
    return dict(dk=dk,i=12,id='ALL',name=d['full'],ban=f"{d['label']}: All 12 Streams",prod=[ss[0][3][0],ss[4][3][0],ss[8][3][0]],
        caps=[s[1] for s in ss],hook=f"{d['full'].lower()} platforms, processes and data connected across SuccessFactors, payroll, S/4 HANA and the wider landscape",general=True)
def slug(x):
    return f"{x['dk']}-general-all-12-streams" if x['general'] else f"{x['dk']}-{x['id'].lower()}-{kebab(x['name'])}"
def title2(x): return f"{x['ban']} (8X Certified)"
def desig(x): return f"Lead Enterprise Architect, {x['ban']}"
def content(x,k):
    d=D[x['dk']]; real=d['real']; c=x['caps']; P=x['prod']; N=x['name']; i=x['i']; hook=x['hook']; full=d['full']
    v1='Delivered and architected' if real else 'Architected'
    out=[]
    A=out.append
    A('S|Professional Summary')
    A("B|**18+ years'** experience (including pre-career project and internship work) as an SAP SuccessFactors and Enterprise Solution Architect, designing and delivering global HR and payroll solutions for Fortune 500 clients.")
    if x['general']:
        g=[s[1] for s in d['streams']]
        A(f"B|**{full} architect:** covers all 12 streams of the domain: {joinand(g[:4])}; {joinand(g[4:8])}; and {joinand(g[8:])}, with **{P[0]}**, **{P[1]}** and **{P[2]}** as anchor platforms, integrated with SuccessFactors, payroll and S/4 HANA.")
    else:
        A(f"B|**{N} architect:** designs {c[0]}, {c[1]} and {c[2]} with **{P[0]}**, **{P[1]}** and **{P[2]}**, positioned within the {full} landscape and integrated with SuccessFactors, payroll and S/4 HANA.")
    A(f"B|**Enterprise architecture lens:** design authority, target-state roadmaps, integration architecture, standards and governance using **TOGAF** and EA tooling (SAP LeanIX, ARIS, Signavio) applied to {full} platforms; mentors delivery and citizen-developer teams.")
    A('B|'+L(5)); A('B|'+L(6))
    A('S|Core Competencies')
    if x['general']:
        g=d['streams']
        for a in range(0,12,3):
            A(f"B|**{g[a][1]} to {g[a+2][1]}:** "+'; '.join(f"{s[1]} ({s[3][0]})" for s in g[a:a+3])+'; '+'; '.join(g[a][4][:2]))
    else:
        A(f"B|**{N}:** {', '.join(P)}; {'; '.join(c)}")
        A(f"B|**Integration with HR and ERP:** {hook}, using Web Services, IDocs, REST/OData APIs and SAP Integration Suite")
    A(f"B|**Extension and Clean-Core Architecture:** SAP BTP extensions, side-by-side vs in-app decisions, reusable components, API-first design, governance of citizen development")
    A("B|**Enterprise and Solution Architecture:** TOGAF, design authority, target-state roadmaps, EA tooling (SAP LeanIX, ARIS, Signavio), technology assurance, standards and decommissioning of legacy HR systems")
    A("B|**Integration Architecture:** Web Services, IDocs, REST/OData APIs, P2P integration, delustering, ERP integration, ADP and EC Payroll integration, 80+ integrated applications")
    A("B|**SAP SuccessFactors:** Employee Central, EC Payroll (US, Canada, EMEA, APAC), Onboarding 2.0, Succession, Career Development Planning, Compensation, Recruiting, Learning; SAP HCM (PA, OM, Time, Payroll)")
    A("B|**Delivery and Change:** Agile, Lean, Design Thinking, unit/regression/integration testing, data migration, change management, stakeholder engagement and training")
    A('S|Professional Experience')
    A('J|Independent Solution Architect'); A('L|Sep 2023 – Present')
    if x['general']:
        g=d['streams']
        for a in range(0,12,4):
            names=[s[1] for s in g[a:a+4]]
            A(f"B|{v1} **{joinand(names)}** scope with {joinand([s[3][0] for s in g[a:a+4]])}: target-state roadmap, build-versus-buy decisions, integration to SuccessFactors, payroll and S/4 HANA, and governance.")
        A(f"B|Set **design authority and standards** across the {full} domain: reference architecture, decision records, review checkpoints, and mentoring of delivery teams.")
    else:
        vs=[f"{v1} **{N}** scope end to end: {c[0]}, {c[1]} and {c[2]}, with target-state roadmap, build-versus-buy decisions and governance.",
            f"Defined reference architecture on **{P[0]}** and **{P[1]}** covering {c[3]} and {c[4]}, with API-first integration to SuccessFactors, payroll and S/4 HANA.",
            f"Set **design authority and standards** for {c[5]}: decision records, review checkpoints and mentoring of delivery teams.",
            f"Advised on {hook}, including data ownership, interface contracts and reconciliation."]
        order=[0,1,2,3] if i%2==0 else [1,0,3,2]
        for o in order: A('B|'+vs[o])
    A('B|'+SRC[22].split('|',1)[1]); A('B|'+SRC[23].split('|',1)[1])
    fill=[]
    if not x['general']:
        fill=[f"Facilitated discovery and design workshops on {c[0]} and {c[3]}, documenting requirements, fit-gap and solution designs for sign-off.",
              f"Assessed {P[0]}, {P[1]} and {P[2]} options against requirements, integration fit, security and total cost of ownership to support platform selection.",
              f"Built the **rollout and adoption plan** for {N}: training, in-app guidance, cutover and hypercare, linked to user journeys and KPIs.",
              f"Defined **data and master-data ownership** for {c[2]} and {c[4]}, including quality rules, migration approach and reconciliation checks.",
              f"Specified **security, access and privacy** controls for {c[1]} and {c[5]}, aligned to enterprise identity and audit requirements.",
              f"Established **monitoring, support and release governance** for {c[0]}, covering incident handling, quarterly releases and benefit tracking."]
    else:
        g=d['streams']
        fill=[f"Facilitated discovery and design workshops across the {full} streams, documenting requirements, fit-gap and solution designs for sign-off.",
              f"Assessed platform options across {joinand([s[3][0] for s in g[:3]])} against requirements, integration fit, security and total cost of ownership.",
              f"Built the **rollout and adoption plan** for {full} programs: training, in-app guidance, cutover and hypercare, linked to user journeys and KPIs.",
              f"Defined **data and master-data ownership** across {full} domains, including quality rules, migration approach and reconciliation checks.",
              f"Specified **security, access and privacy** controls across {full} platforms, aligned to enterprise identity and audit requirements.",
              f"Established **monitoring, support and release governance** for {full} platforms, covering incident handling, quarterly releases and benefit tracking."]
    opt=list(OPT)
    if k<0:
        for _ in range(min(-k,len(opt))): opt.pop(0)
    # common tail lines of Independent: 26,27,28,29,30 (+clients 31)
    common=[L(26),L(27),L(28),L(29),L(30)]
    drop=0 if k>=0 else -k
    dropped=[L(30),L(29),L(27),L(26)][:drop]
    for t in common:
        if t in dropped: continue
        A('B|'+t)
    if k>0:
        for t in fill[:k]: A('B|'+t)
    A('B|'+L(31))
    A('J|Enterprise Architect – HR Platforms'); A('L|KPMG Global Services | May 2021 – Sep 2023')
    kp=[f"Aligned the **{N}** architecture with the HR platform roadmap: capability map, application portfolio and integration standards in SAP LeanIX and ARIS, with {P[0]} as a reference platform." if not x['general'] else f"Aligned the **{full}** architecture with the HR platform roadmap: capability map, application portfolio and integration standards in SAP LeanIX and ARIS.",
        f"Assessed {c[0]} and {c[1]} options (build, buy or extend) against Employee Central and S/4 HANA integration, security and total cost." if not x['general'] else f"Assessed build, buy and extend options across {full} streams against Employee Central and S/4 HANA integration, security and total cost."]
    for t in kp: A('B|'+t)
    for n in (36,37,38,39,41): A('B|'+L(n))
    A('J|Senior Consultant – SAP SuccessFactors'); A('L|Deloitte | 2014 – 2021')
    dl=[f"Mapped processes, data flows and requirements for {c[1]} and {c[2]} in design workshops, linking SuccessFactors, payroll and ERP touchpoints." if not x['general'] else f"Mapped processes, data flows and requirements across {full} streams in design workshops, linking SuccessFactors, payroll and ERP touchpoints.",
        f"Contributed to vendor and platform evaluation for {P[0]} and comparable products, scoring fit, integration effort and cost." if not x['general'] else f"Contributed to vendor and platform evaluation across {full} products, scoring fit, integration effort and cost."]
    for t in dl: A('B|'+t)
    for n in (44,45,46,47,50,51): A('B|'+L(n))
    A('J|Consultant – SAP HCM'); A('L|PwC | 2013 – 2014')
    for n in (54,55,56): A('B|'+L(n))
    A('J|Associate Consultant – SAP HCM'); A('L|Wipro | 2010 – 2012 (preceded by project and internship work)')
    for n in (59,60,61,62): A('B|'+L(n))
    for l in SRC[62:]: A(l)
    return '\n'.join(out)
if __name__=='__main__':
    x=items('hcm')[0]; print(content(x,2)[:3000]); print(slug(x),title2(x),desig(x),len(desig(x)))

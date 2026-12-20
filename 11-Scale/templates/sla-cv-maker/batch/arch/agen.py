import re,sys
sys.path.insert(0,'/home/claude/gen/arch')
from adata import STREAMS,SECTORS
SRC=open(__import__('os').environ.get('CV_BASE_CONTENT','/home/claude/gen/content_dap.txt'),encoding='utf8').read().splitlines()
def L(n): return SRC[n-1].split('|',1)[1]
def joinand(a): return ', '.join(a[:-1])+' and '+a[-1] if len(a)>1 else a[0]
def items():
    out=[]
    for si,s in enumerate(STREAMS):
        for ci,c in enumerate(SECTORS):
            caps=[f"{s[4][0]} for {c[4][0]}",f"{s[4][1]} aligned to {c[5][0]}",f"{s[4][2]} across {c[4][1]}",
                  f"{s[4][3]} for {c[6]}",f"{s[4][4]} covering {c[4][2]}",f"{s[4][5]} with {c[5][1]} controls"]
            out.append(dict(si=si,ci=ci,sid=s[0],sname=s[1],sshort=s[2],sec=c[1],secshort=c[2],secfull=c[3],secslug=c[0],
                prod=s[3],caps=caps,scaps=s[4],shook=s[5],sd=c,name=f"{s[1]} Architecture for {c[1]}",
                ban=f"{s[2]} Architecture: {c[2]}"))
    return out
def slug(x): return f"arch-{x['sid'].lower()}-{x['sname'].lower().replace('/','')}-{x['secslug']}"
def title2(x): return f"{x['ban']} (8X Certified)"
def desig(x): return f"Lead Enterprise Architect, {x['ban']}"
def content(x,k):
    c=x['caps']; P=x['prod']; N=x['name']; sd=x['sd']; sec=x['sec']; real=sd[7]; sn=x['sname']
    A=[]; a=A.append
    a('S|Professional Summary')
    a("B|**18+ years'** experience (including pre-career project and internship work) as an SAP SuccessFactors and Enterprise Solution Architect, designing and delivering global HR and payroll solutions for Fortune 500 clients.")
    a(f"B|**{sn} architect for {sec}:** designs {x['scaps'][0]}; {x['scaps'][1]}; and {x['scaps'][2]} for {sec} with **{P[0]}**, **{P[1]}** and **{P[2]}**, grounded in {sd[4][0]} and integrated with SuccessFactors, payroll and S/4 HANA.")
    if real: a(f"B|**{sec} experience:** SAP SuccessFactors, payroll and architecture work for {real}, so designs reflect the sector's workforce and compliance realities.")
    else: a(f"B|**{sec} focus:** applies the same architecture approach to {sec} environments, covering {sd[4][0]}, {sd[5][0]} and {sd[8]}; tailored to the sector rather than drawn from direct client history.")
    a(f"B|**Enterprise architecture lens:** design authority, target-state roadmaps, integration architecture, standards and governance using **TOGAF** and EA tooling (SAP LeanIX, ARIS, Signavio) applied to {sec} platforms; mentors delivery and citizen-developer teams.")
    a('B|'+L(5)); a('B|'+L(6))
    a('S|Core Competencies')
    a(f"B|**{sn} Architecture:** {', '.join(P)}; {'; '.join(c)}")
    a(f"B|**{sec} context:** {sd[4][0]}; {sd[4][1]}; {sd[4][2]}; compliance with {sd[5][0]} and {sd[5][1]}")
    a(f"B|**Integration with HR and ERP:** {x['shook']}, for {sd[8]}, using Web Services, IDocs, REST/OData APIs and SAP Integration Suite")
    a("B|**Extension and Clean-Core Architecture:** SAP BTP extensions, side-by-side vs in-app decisions, reusable components, API-first design, governance of citizen development")
    a("B|**Enterprise and Solution Architecture:** TOGAF, design authority, target-state roadmaps, EA tooling (SAP LeanIX, ARIS, Signavio), technology assurance, standards and decommissioning of legacy HR systems")
    a("B|**Integration Architecture:** Web Services, IDocs, REST/OData APIs, P2P integration, delustering, ERP integration, ADP and EC Payroll integration, 80+ integrated applications")
    a("B|**SAP SuccessFactors:** Employee Central, EC Payroll (US, Canada, EMEA, APAC), Onboarding 2.0, Succession, Career Development Planning, Compensation, Recruiting, Learning; SAP HCM (PA, OM, Time, Payroll)")
    a("B|**Delivery and Change:** Agile, Lean, Design Thinking, unit/regression/integration testing, data migration, change management, stakeholder engagement and training")
    a('S|Professional Experience')
    a('J|Independent Solution Architect'); a('L|Sep 2023 – Present')
    if real: a(f"B|Delivered SAP SuccessFactors and payroll solutions for {real}, and architected the surrounding landscape and integrations.")
    vs=[f"Architected **{N}**: {c[0]}, {c[1]} and {c[2]}, with target-state roadmap, build-versus-buy decisions and governance.",
        f"Defined reference architecture on **{P[0]}** and **{P[1]}** covering {c[3]} and {c[4]}, with API-first integration to SuccessFactors, payroll and S/4 HANA.",
        f"Set **design authority and standards** for {c[5]}: decision records, review checkpoints and mentoring of delivery teams.",
        f"Advised on {x['shook']}, including data ownership, interface contracts and reconciliation for {sd[8]}."]
    order=[0,1,2,3] if (x['si']+x['ci'])%2==0 else [1,0,3,2]
    for o in order: a('B|'+vs[o])
    a('B|'+SRC[22].split('|',1)[1]); a('B|'+SRC[23].split('|',1)[1])
    fill=[f"Facilitated discovery and design workshops on {c[0]} and {c[3]}, documenting requirements, fit-gap and solution designs for sign-off.",
          f"Assessed {P[0]}, {P[1]} and {P[2]} options against requirements, integration fit, security and total cost of ownership for {sec} landscapes.",
          f"Built the **rollout and adoption plan** for {N}: training, in-app guidance, cutover and hypercare, linked to user journeys and KPIs.",
          f"Defined **data and master-data ownership** for {c[2]} and {c[4]}, including quality rules, migration approach and reconciliation checks.",
          f"Specified **security, access and privacy** controls for {c[1]} and {c[5]}, aligned to enterprise identity and audit requirements.",
          f"Established **monitoring, support and release governance** for {c[0]}, covering incident handling, quarterly releases and benefit tracking."]
    common=[L(26),L(27),L(28),L(29),L(30)]
    drop=0 if k>=0 else -k
    dropped=[L(30),L(29),L(27),L(26)][:drop]
    for t in common:
        if t in dropped: continue
        a('B|'+t)
    if k>0:
        for t in fill[:k]: a('B|'+t)
    a('B|'+L(31))
    a('J|Enterprise Architect – HR Platforms'); a('L|KPMG Global Services | May 2021 – Sep 2023')
    a(f"B|Aligned the **{sn} Architecture** with the HR platform roadmap: capability map, application portfolio and integration standards in SAP LeanIX and ARIS, with {P[0]} as a reference element.")
    a(f"B|Assessed {c[0]} and {c[1]} options (build, buy or extend) against Employee Central and S/4 HANA integration, security and total cost.")
    for n in (36,37,38,39,41): a('B|'+L(n))
    a('J|Senior Consultant – SAP SuccessFactors'); a('L|Deloitte | 2014 – 2021')
    a(f"B|Mapped processes, data flows and requirements for {c[1]} and {c[2]} in design workshops, linking SuccessFactors, payroll and ERP touchpoints.")
    a(f"B|Contributed to vendor and platform evaluation for {P[0]} and comparable products, scoring fit, integration effort and cost.")
    for n in (44,45,46,47,50,51): a('B|'+L(n))
    a('J|Consultant – SAP HCM'); a('L|PwC | 2013 – 2014')
    for n in (54,55,56): a('B|'+L(n))
    a('J|Associate Consultant – SAP HCM'); a('L|Wipro | 2010 – 2012 (preceded by project and internship work)')
    for n in (59,60,61,62): a('B|'+L(n))
    for l in SRC[62:]: a(l)
    return '\n'.join(A)
if __name__=='__main__':
    I=items(); print(len(I)); x=I[6*11+5]; print(content(x,2)[:2200]); print(slug(x),title2(x),desig(x),len(desig(x)),max(len(desig(y)) for y in I),max(len(title2(y)) for y in I)); print(len(set(slug(y) for y in I)))

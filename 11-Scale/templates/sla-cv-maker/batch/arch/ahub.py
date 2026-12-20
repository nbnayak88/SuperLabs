import json,html,re,sys
sys.path.insert(0,'/home/claude/gen/arch')
from adata import STREAMS,SECTORS
meta=json.load(open('/home/claude/gen/arch/meta.json'))
secfull={c[0]:c[1] for c in SECTORS}
secs=''.join(f'<option value="{c[0]}">{html.escape(c[1])}</option>' for c in SECTORS)
tabs=''.join(f'<button class="tab" data-s="{s[0].lower()}">{s[0]} {html.escape(s[1])}</button>' for s in STREAMS)
cards=[]
for s in STREAMS:
    rows=[m for m in meta if m['sid']==s[0]]
    items=''
    for m in rows:
        sl=m['slug']; fn=m['fn']
        items+=(f'<tr class="row" data-sec="{m["secslug"]}" data-t="{html.escape((m["sid"]+" "+m["sname"]+" "+m["sec"]+" "+m["ban"]).lower())}">'
                f'<td class="code">{html.escape(m["sec"])}</td><td class="nm"><b>{html.escape(m["sname"])} Architecture for {html.escape(m["sec"])}</b><span>{html.escape(m["ban"])}</span></td>'
                f'<td class="lk"><a class="b pg" href="../{sl}/">Page</a><a class="b" href="../{sl}/{fn}.docx" download>Word</a><a class="b" href="../{sl}/{fn}.pdf" download>PDF</a><a class="b" href="../{sl}/{fn}.pptx" download>PPT</a></td></tr>')
    cards.append(f'<section class="dom" id="{s[0].lower()}" data-s="{s[0].lower()}"><h2><span>{s[0]} · {html.escape(s[1])} Architecture</span><small>{len(rows)} CVs</small></h2><table>{items}</table></section>')
src=open('/home/claude/gen/batch/hub.py').read()
css=re.search(r'<style>(.*?)</style>',src,re.S).group(1).replace('{{','{').replace('}}','}')
css=css.replace('.code{width:82px','.code{width:150px')
page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dr. Niladri Bihari Nayak — 132 architecture CVs</title>
<meta name="description" content="132 tailored CVs: 12 architecture streams across 11 GICS sectors, each with web page, Word, PDF and PowerPoint.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Comfortaa:wght@400;500;700&display=swap" rel="stylesheet">
<style>{css}
select{{font:inherit;font-size:14px;border:1px solid var(--line);background:var(--s);color:var(--ink);border-radius:10px;padding:8px 12px}}
</style></head><body>
<header><div class="w"><h1>Dr. Niladri Bihari Nayak</h1><div class="sub">Architecting Experiences for a Better World</div>
<p>132 tailored CVs: 12 architecture streams (Enterprise, Business, Data, Application, Technology, AI, Security, UI/UX, Infrastructure, Integration, Domain and Industry) across the 11 GICS sectors. Every CV has an interactive web page, a two-page Word CV, a PDF and a PowerPoint deck.</p>
<div class="stats"><div><b>132</b><span>CVs</span></div><div><b>12</b><span>architecture streams</span></div><div><b>11</b><span>GICS sectors</span></div><div><b>528</b><span>pages and files</span></div><div><b>18+</b><span>years</span></div></div>
<p><a style="color:#a3e635" href="../">See the 78 business-domain CVs</a></p></div></header>
<div class="bar"><div class="w"><button class="tab" data-s="all" aria-pressed="true">All 132</button>{tabs}<select id="sec"><option value="all">All 11 sectors</option>{secs}</select><input id="q" type="search" placeholder="Search streams, sectors, topics"></div></div>
<main><div class="w"><p class="note">The Word, PDF and PowerPoint files include professional contact details. The web pages show experience only.</p>
{''.join(cards)}</div></main>
<script>
const tabs=[...document.querySelectorAll('.tab')],doms=[...document.querySelectorAll('.dom')],q=document.getElementById('q'),sec=document.getElementById('sec');let cur='all';
function apply(){{const t=q.value.trim().toLowerCase(),sv=sec.value;doms.forEach(d=>{{let any=false;d.querySelectorAll('tr.row').forEach(r=>{{const ok=(cur==='all'||d.dataset.s===cur)&&(sv==='all'||r.dataset.sec===sv)&&(!t||r.dataset.t.includes(t));r.style.display=ok?'':'none';if(ok)any=true}});d.style.display=any?'':'none'}})}}
tabs.forEach(b=>b.onclick=()=>{{cur=b.dataset.s;tabs.forEach(x=>x.setAttribute('aria-pressed',x===b));apply()}});q.oninput=apply;sec.onchange=apply;
</script><script src="https://nbnayak88.github.io/learning-township/assets/success-ai.js" defer></script>
</body></html>'''
import os
os.makedirs('/home/claude/superlabs/11-Scale/cv/architecture',exist_ok=True)
open('/home/claude/superlabs/11-Scale/cv/architecture/index.html','w').write(page)
print(len(page))

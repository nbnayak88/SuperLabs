import json,html
from data import D
meta=json.load(open('/home/claude/gen/batch/meta.json'))
order=['hcm','cx','fin','proc','scm','btm']
cards=[]
for dk in order:
    d=D[dk]; rows=[m for m in meta if m['dk']==dk]
    rows.sort(key=lambda m:(not m['general'],m['id']))
    items=''
    for m in rows:
        s=m['slug']; fn=m['fn']
        label='General' if m['general'] else m['id']
        title=f"{d['full']}: all 12 streams" if m['general'] else m['name']
        items+=(f'<tr class="row{" gen" if m["general"] else ""}" data-t="{html.escape((label+" "+title+" "+m["ban"]).lower())}">'
                f'<td class="code">{html.escape(label)}</td><td class="nm"><b>{html.escape(title)}</b><span>{html.escape(m["ban"])}</span></td>'
                f'<td class="lk"><a class="b pg" href="{s}/">Page</a><a class="b" href="{s}/{fn}.docx" download>Word</a><a class="b" href="{s}/{fn}.pdf" download>PDF</a><a class="b" href="{s}/{fn}.pptx" download>PPT</a></td></tr>')
    cards.append(f'<section class="dom" id="{dk}" data-d="{dk}"><h2><span>{html.escape(d["label"])}</span><small>{len(rows)} CVs</small></h2><table>{items}</table></section>')
tabs=''.join(f'<button class="tab" data-d="{dk}">{html.escape(D[dk]["label"])}</button>' for dk in order)
page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dr. Niladri Bihari Nayak — 78 tailored CVs</title>
<meta name="description" content="78 tailored CVs across HCM, Customer Experience, Finance, Procurement, Supply Chain and Business Transformation: web page, Word, PDF and PowerPoint for each.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Comfortaa:wght@400;500;700&display=swap" rel="stylesheet">
<style>
:root{{--navy:#0c1238;--bg:#f5f7fb;--s:#fff;--ink:#131936;--mut:#4b5373;--line:#dfe3ee;--g:#16a34a;--grad:linear-gradient(90deg,#a3e635,#4ade80 45%,#16a34a)}}
@media(prefers-color-scheme:dark){{:root{{--bg:#0a0e29;--s:#121842;--ink:#eef1ff;--mut:#aab2d6;--line:#252c63}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 Comfortaa,system-ui,sans-serif}}
header{{background:var(--navy);color:#fff;padding:34px 20px 26px}}.w{{max-width:1080px;margin:0 auto}}
h1{{margin:0 0 6px;font-size:clamp(24px,4vw,38px)}}.sub{{background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent;font-weight:700;font-size:clamp(14px,2vw,18px)}}
header p{{margin:10px 0 0;color:#c9d0f0;max-width:760px;font-size:14px}}
.stats{{display:flex;gap:12px;flex-wrap:wrap;margin-top:16px}}.stats div{{background:rgba(255,255,255,.08);border-radius:12px;padding:8px 14px}}.stats b{{display:block;font-size:20px;color:#a3e635}}.stats span{{font-size:12px;color:#c9d0f0}}
.bar{{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line);padding:10px 20px}}
.bar .w{{display:flex;gap:8px;flex-wrap:wrap;align-items:center}}
.tab{{font:inherit;font-size:13px;border:1px solid var(--line);background:var(--s);color:var(--ink);border-radius:999px;padding:6px 13px;cursor:pointer}}
.tab[aria-pressed=true]{{background:#14532d;color:#fff;border-color:#14532d}}
input{{font:inherit;font-size:14px;flex:1;min-width:180px;border:1px solid var(--line);background:var(--s);color:var(--ink);border-radius:10px;padding:8px 12px}}
main{{padding:18px 20px 60px}}.dom{{margin:0 0 26px}}.dom h2{{display:flex;align-items:baseline;gap:10px;margin:0 0 8px;font-size:20px}}.dom h2 small{{font-size:12px;color:var(--mut);font-weight:500}}
table{{width:100%;border-collapse:collapse;background:var(--s);border:1px solid var(--line);border-radius:14px;overflow:hidden}}
td{{padding:10px 12px;border-bottom:1px solid var(--line);vertical-align:middle}}tr:last-child td{{border-bottom:0}}
.code{{width:82px;font-weight:700;color:var(--g);white-space:nowrap}}.nm b{{display:block;font-size:14px}}.nm span{{font-size:12px;color:var(--mut)}}
.gen{{background:linear-gradient(90deg,rgba(163,230,53,.14),transparent)}}
.lk{{white-space:nowrap;text-align:right}}.b{{display:inline-block;margin-left:6px;font-size:12px;font-weight:700;text-decoration:none;border:1px solid var(--line);color:var(--ink);border-radius:8px;padding:5px 10px;background:var(--s)}}
.b:hover{{border-color:var(--g)}}.pg{{background:linear-gradient(90deg,#9be52a,#1f9d55);color:#06210f;border:0}}
.note{{font-size:12.5px;color:var(--mut);margin:0 0 18px}}
@media(max-width:640px){{td{{display:block;border:0;padding:4px 12px}}tr.row{{display:block;border-bottom:1px solid var(--line);padding:6px 0}}.lk{{text-align:left}}.b{{margin:4px 6px 4px 0}}.code{{width:auto}}}}
</style></head><body>
<header><div class="w"><h1>Dr. Niladri Bihari Nayak</h1><div class="sub">Architecting Experiences for a Better World</div>
<p>78 tailored CVs: 72 stream-focused CVs (12 streams in each of six business domains) and 6 domain-wide CVs. Every CV has an interactive web page, a two-page Word CV, a PDF and a PowerPoint deck.</p>
<div class="stats"><div><b>78</b><span>CVs</span></div><div><b>6</b><span>business domains</span></div><div><b>312</b><span>pages and files</span></div><div><b>18+</b><span>years</span></div></div></div></header>
<div class="bar"><div class="w"><button class="tab" data-d="all" aria-pressed="true">All 78</button>{tabs}<input id="q" type="search" placeholder="Search streams, products, topics"></div></div>
<main><div class="w"><p class="note">The Word, PDF and PowerPoint files include professional contact details. The web pages show experience only. <a href="../architecture/">Also see 132 architecture-by-sector CVs</a>.</p>
{''.join(cards)}</div></main>
<script>
const tabs=[...document.querySelectorAll('.tab')],doms=[...document.querySelectorAll('.dom')],q=document.getElementById('q');let cur='all';
function apply(){{const t=q.value.trim().toLowerCase();doms.forEach(d=>{{let any=false;d.querySelectorAll('tr.row').forEach(r=>{{const ok=(cur==='all'||d.dataset.d===cur)&&(!t||r.dataset.t.includes(t));r.style.display=ok?'':'none';if(ok)any=true}});d.style.display=any?'':'none'}})}}
tabs.forEach(b=>b.onclick=()=>{{cur=b.dataset.d;tabs.forEach(x=>x.setAttribute('aria-pressed',x===b));apply()}});q.oninput=apply;
</script><script src="https://nbnayak88.github.io/learning-township/assets/success-ai.js" defer></script>
</body></html>'''
open('/home/claude/superlabs/11-Scale/cv/consulting/index.html','w').write(page)
print(len(page))

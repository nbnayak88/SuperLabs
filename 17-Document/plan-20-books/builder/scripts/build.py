#!/usr/bin/env python3
"""Build a SuccessLabs Academy handbook (PDF + HTML) from a JSON spec.
usage: build.py spec.json out_dir"""
import base64, json, re, sys
from html import escape as E
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from art import *

ROOT = Path(__file__).resolve().parent.parent
FORMATS = ['Hackathon', 'BootCamp', 'Workshop', 'Sprint', 'Rapids', 'Conclave']

from qs import QUOTES, SHLOKAS

def uri(p, mime):
    return f'data:{mime};base64,' + base64.b64encode(Path(p).read_bytes()).decode()

def fonts():
    dev = f"@font-face{{font-family:NotoDev;font-weight:400;src:url({uri(ROOT/'assets/fonts/noto-sans-devanagari-devanagari-400-normal.woff2','font/woff2')})}}"
    return dev + ''.join(f"@font-face{{font-family:Comfortaa;font-weight:{w};src:url({uri(ROOT/f'assets/fonts/comfortaa-{s}-{w}-normal.woff2','font/woff2')})}}"
                   for s in ('latin-ext', 'latin') for w in (400, 700))

def strings(o):
    if isinstance(o, str): yield o
    elif isinstance(o, dict):
        for k, v in o.items():
            if k != 'blocked': yield from strings(v)
    elif isinstance(o, list):
        for v in o: yield from strings(v)

def check(spec):
    if spec.get('program') not in FORMATS: sys.exit(f'program must be one of {FORMATS}')
    banned = spec.get('blocked', [])
    text = '\n'.join(strings(spec))
    hits = [w for w in banned if re.search(rf'(?<![A-Za-z]){re.escape(w)}(?![a-z])', text, 0 if w.isupper() else re.I)]
    if hits: sys.exit(f'Names listed in "blocked" found in content: {hits}')

def ul(items, tag='ul'):
    return f'<{tag}>' + ''.join(f'<li>{E(i)}</li>' for i in items) + f'</{tag}>'

def table(t, cls=''):
    cap = f'<caption>{E(t["caption"])}</caption>' if t.get('caption') else ''
    return (f'<table class="{cls}">{cap}<thead><tr>' + ''.join(f'<th>{E(str(h))}</th>' for h in t['head']) + '</tr></thead><tbody>' +
            ''.join('<tr>' + ''.join(f'<td>{E(str(c))}</td>' for c in r) + '</tr>' for r in t['rows']) + '</tbody></table>')

def note(title, text, cls=''):
    return f'<div class="note {cls}"><b>{E(title)}</b>{E(text)}</div>'

def figure(f, base):
    if 'bars' in f:
        d = f['bars']; top = max(v for _, v in d) or 1; w = 600 / len(d)
        art = '<svg viewBox="0 0 600 150">' + ''.join(
            f'<rect x="{i*w+8:.0f}" y="{115-v/top*95:.0f}" width="{w-16:.0f}" height="{v/top*95:.0f}" rx="6" fill="{G if v==top else L}"/>'
            f'<text x="{i*w+w/2:.0f}" y="{108-v/top*95:.0f}" text-anchor="middle">{v:g}</text>'
            f'<text x="{i*w+w/2:.0f}" y="134" text-anchor="middle">{E(n)}</text>' for i, (n, v) in enumerate(d)) + '</svg>'
    else:
        p = base / f['image']
        mime = 'image/jpeg' if p.suffix.lower() in ('.jpg', '.jpeg') else 'image/png'
        art = f'<img src="{uri(p, mime)}" alt="{E(f.get("caption", ""))}">'
    return f'<figure>{art}<figcaption>{E(f.get("caption", ""))}</figcaption></figure>'

def opener(unit, kind, n, lab):
    meta = ' &nbsp;|&nbsp; '.join(E(lab[k]) for k in ('time', 'level', 'team') if lab.get(k))
    return (f'<div class="op {kind.lower()} keepnext"><div class="tab">Unit {unit}<br>{kind} {n}</div><span class="meta">{meta}</span></div>'
            f'<h2 class="keepnext">{E(lab["title"])}</h2>')

def practice(pr, title='Daily practice'):
    rows = [('Affirmation', pr.get('aff')), ('Visualization', pr.get('vis')), ('Gratitude', pr.get('gra')), ('Intent', pr.get('int'))]
    return f'<div class="prc keepnext"><h3>{E(title)}</h3>' + ''.join(f'<p><b>{a}.</b> {E(t)}</p>' for a, t in rows if t) + '</div>'

def front(s):
    f = s.get('front') or {}
    out = []
    L = f.get('letter')
    if L:
        h = [f'<h2>{E(L["title"])}</h2>'] + [f'<p class="ltr">{E(x)}</p>' for x in L['paras']]
        sg = f'<p class="sig"><b>{E(L["name"])}</b><br>{E(L["role"])}</p>'
        if L.get('photo'): sg = f'<div class="sigw"><img src="{uri(Path(L["photo"]), "image/png")}" alt="{E(L["name"])}">{sg}</div>'
        h.append(sg)
        out.append((L['title'], 'roman', h))
    M = f.get('maximize')
    if M:
        h = [f'<h2>{E(M["title"])}</h2>', f'<p>{E(M["intro"])}</p>', '<ol class="mx">' + ''.join(f'<li><b>{E(a)}.</b> {E(b)}</li>' for a, b in M['items']) + '</ol>']
        out.append((M['title'], 'roman', h))
    P = f.get('personal')
    if P:
        h = [f'<h2>{E(P["title"])}</h2>', f'<p class="calm">{E(P["intro"])}</p>']
        for lab, hint, n in P['fields']:
            h.append(f'<div class="wf keepnext"><b>{E(lab)}</b><i>{E(hint)}</i>' + '<span class="wl"></span>' * n + '</div>')
        h.append(f'<p class="calm end">{E(P["close"])}</p>')
        out.append((P['title'], 'roman', h))
    return out

import re as _re2
def tc(t):
    """Capitalise the first letter of every word (entities and apostrophes left alone)."""
    return _re2.sub(r"(?<![&\w'\u2019])([a-z])", lambda m: m.group(1).upper(), t)

def tcb(html):
    """Title-case headings, contents rows and bold lead-ins inside one block of HTML."""
    f = lambda m: m.group(1) + _re2.sub(r'>([^<>]+)<', lambda k: '>' + tc(k.group(1)) + '<', '>' + m.group(2) + '<')[1:-1] + m.group(3)
    for pat in (r'(<h[23][^>]*>)(.*?)(</h[23]>)', r'(<span>)(.*?)(</span>)', r'(<div class="u keepnext"><i>.*?</i><b>)(.*?)(</b>)',
                r'(<li><b>)(.*?)(</b>)', r'(<div class="wf keepnext"><b>)(.*?)(</b>)'):
        html = _re2.sub(pat, f, html, flags=_re2.S)
    return html

def sections(s, base):
    """Each section starts on a new page: (running header, numbering style, [html blocks])."""
    out = []
    conv = [('D','Demonstration','Watch the coach first'),('1·2','Procedure','Follow the steps in order'),('!','Caution','Check before you continue'),
            ('H','Hint','A faster or safer way'),('+','More to explore','Optional reading'),('G','Group discussion','Share and compare'),('C','Checkpoint','Confirm your result')]
    terms = s.get('terms', 'This material is for registered participants of SuccessLabs Academy programs. Please do not copy or redistribute it without written permission. Practice scenarios and data are for learning only and are invented unless a source is given. Product and company names belong to their owners; their use here does not imply endorsement.')
    out.extend(front(s))
    out.append(('How to use this handbook', 'roman', ['<h2>How to use this handbook</h2>',
        '<table class="conv"><tbody>' + ''.join(f'<tr><td><b class="ic">{a}</b></td><td><b>{b}</b></td><td>{c}</td></tr>' for a, b, c in conv) + '</tbody></table>',
        '<h3 class="keepnext">Terms of use</h3>', f'<p class="small">{E(terms)}</p>']))
    g = ['<h2>Program at a glance</h2>']
    if s.get('summary'): g.append(f'<p>{E(s["summary"])}</p>')
    for key, title in [('outcomes','Learning outcomes'),('agenda','Agenda'),('prerequisites','Prerequisites'),('bring','What to bring')]:
        if s.get(key):
            g.append(f'<h3 class="keepnext">{title}</h3>')
            g.append(table({'head':['Unit','Focus','Time'],'rows':[[r[0], tc(str(r[1]))] + list(r[2:]) for r in s[key]]}) if key == 'agenda' else ul(s[key]))
    out.append(('Program at a glance', 'roman', g))
    if s.get('practice'):
        out.append(('Daily practice', 'roman', ['<h2>Your daily practice</h2>', '<p>Begin every session with four short lines: an affirmation, a visualization, a gratitude and an intent. Say them aloud, then start the work. This is a principle we follow in every SuccessLabs Academy book.</p>', practice(s['practice'], 'For this book')]))

    body, toc, n = [], ['<h2>Contents</h2>'], 0
    row = lambda ref, label: f'<a class="tocrow" href="#{ref}"><span>{E(label)}</span><em data-ref="{ref}">00</em></a>'
    for u, unit in enumerate(s['units'], 1):
        toc.append(f'<div class="u keepnext"><i>Unit {u}</i><b>{E(unit["title"])}</b></div>')
        if not unit.get('labs'): toc.append('<div class="tocrow">No labs</div>')
        for lab in unit.get('labs', []):
            n += 1
            if len(lab['steps']) > 7: print(f'WARNING: Lab {n} has {len(lab["steps"])} steps (aim for 7 or fewer)')
            toc += [row(f'lab{n}', f'Lab {n}: {lab["title"]}')]
            b = [f'<span id="lab{n}"></span>' + opener(u, 'Lab', n, lab)]
            if lab.get('scenario'): b.append(f'<p>{E(lab["scenario"])}</p>')
            if lab.get('goal'): b.append(f'<div class="goal"><b>You will be able to</b> {E(lab["goal"])}</div>')
            H3=lambda t: f'<h3 class="keepnext">{E(t)}</h3>'
            if lab.get('admin'): b += [H3(lab.get('admin_h','Admin side: set it up first')), ul(lab['admin'])]
            if lab.get('ops'): b += [H3(lab.get('ops_h','Operations side: run it day to day')), ul(lab['ops'])]
            if lab.get('admin') or lab.get('ops'): b.append(H3(lab.get('exec_h','Process execution: end to end')))
            b.append(ul(lab['steps'], 'ol'))                       # steps run unbroken
            b += [table(t) for t in lab.get('tables', [])]         # tables follow the steps
            if lab.get('sim'): b += [H3('Simulation: click through it on paper'), table({'caption':'Walk each screen in order. Cover the last column, act, then check.','head':['Screen','What you see','What you do','What should happen'],'rows':[[str(i)]+list(r) for i,r in enumerate(lab['sim'],1)]})]
            if lab.get('worked'): b += [H3('Worked example (invented data)'), table(lab['worked'])]
            if lab.get('mistakes'): b += [H3('Common mistakes'), ul(lab['mistakes'])]
            if lab.get('exercises'): b += [H3('Practice exercises'), ul([q for q,a in lab['exercises']],'ol'), f'<p class="small"><i>Answers: Solution {n}.</i></p>']
            if lab.get('quiz'): b += [H3('Quick check'), ul([q for q,a in lab['quiz']],'ol')]
            if lab.get('practice_ex'): b += [H3('Practice exercise'), f'<p>{E(lab["practice_ex"])} <i>(Answer: Solution {n}.)</i></p>']
            if lab.get('training'): b += [H3('Training plan by role'), table({'head':['Role','What they practise','Time'],'rows':lab['training']})]
            if lab.get('sheet'):
                sh=lab['sheet']; b += [H3('Your entry sheet'), '<table class="sheet"><caption>'+E(sh['caption'])+'</caption><thead><tr>'+''.join(f'<th>{E(h)}</th>' for h in sh['head'])+'</tr></thead><tbody>'+''.join('<tr>'+'<td>&nbsp;</td>'*len(sh['head'])+'</tr>' for _ in range(sh.get('rows',10)))+'</tbody></table>']
                b += [H3('Your second entry sheet: repeat on a different case'), '<table class="sheet"><caption>'+E(sh['caption'].rstrip('.')+', second case.')+'</caption><thead><tr>'+''.join(f'<th>{E(h)}</th>' for h in sh['head'])+'</tr></thead><tbody>'+''.join('<tr>'+'<td>&nbsp;</td>'*len(sh['head'])+'</tr>' for _ in range(sh.get('rows',10)))+'</tbody></table>']
                lh=['Date','What I changed','Why','Tested by','Signed']
                b += [H3('Your review log'), '<table class="sheet"><caption>Record each review of this lab: what you changed and who checked it.</caption><thead><tr>'+''.join(f'<th>{E(h)}</th>' for h in lh)+'</tr></thead><tbody>'+''.join('<tr>'+'<td>&nbsp;</td>'*len(lh)+'</tr>' for _ in range(sh.get('rows',10)))+'</tbody></table>']
                ck=['Done','Step','Date','Initials']
                b += [H3('Your step checklist and sign-off'), '<table class="sheet"><caption>Tick each step as you finish it, and sign when the lab is complete.</caption><thead><tr>'+''.join(f'<th>{E(h)}</th>' for h in ck)+'</tr></thead><tbody>'+''.join('<tr><td>&#9744;</td><td>'+E(str(x))+'</td><td>&nbsp;</td><td>&nbsp;</td></tr>' for x in lab.get('steps',[]))+'<tr><td>&#9744;</td><td>Checkpoint passed</td><td>&nbsp;</td><td>&nbsp;</td></tr><tr><td>&#9744;</td><td>Reviewed by a colleague</td><td>&nbsp;</td><td>&nbsp;</td></tr></tbody></table>']
                b += [H3('Your notes: what I learned, what to do next'), '<table class="sheet notes"><tbody>'+''.join('<tr><td>&nbsp;</td></tr>' for _ in range(16))+'</tbody></table>']
            b += [figure(f, base) for f in lab.get('figures', [])]
            if lab.get('hint'): b.append(note('Hint', lab['hint']))
            if lab.get('caution'): b.append(note('Caution', lab['caution'], 'warn'))
            if lab.get('checkpoint'):
                b.append('<div class="check"><b>Checkpoint</b>' + ''.join(f'<label><input type="checkbox"> {E(c)}</label>' for c in lab['checkpoint']) + '</div>')
            if lab is unit['labs'][0] and unit.get('practice'): b.append(practice(unit['practice'], f'Unit {u} practice'))
            if lab.get('reflection', True): b.append('<div class="optional"><h3>Reflection</h3><div class="lines"></div></div>')
            body.append((f'Unit {u}: {unit["title"]}', 'arabic', b, f'Lab {n}: {lab["title"]}'))
            sol = lab.get('solution')
            if not sol and (lab.get('exercises') or lab.get('quiz')):
                sol = {'intro':'Model answers. Your wording will differ; check the shape, not the words.','steps':[f'Exercise {i}: {a}' for i,(q,a) in enumerate(lab.get('exercises',[]),1)]+[f'Quick check {i}: {a}' for i,(q,a) in enumerate(lab.get('quiz',[]),1)]}
                if lab.get('why'): sol['why']=lab['why']
            if sol:
                toc += [row(f'sol{n}', f'Solution {n}: {lab["title"]}')]
                b = [f'<span id="sol{n}"></span>' + opener(u, 'Solution', n, lab)]
                if sol.get('intro'): b.append(f'<p>{E(sol["intro"])}</p>')
                if sol.get('steps'): b.append(ul(sol['steps'], 'ol'))
                b += [table(t) for t in sol.get('tables', [])]
                b += [figure(f, base) for f in sol.get('figures', [])]
                if sol.get('why'): b.append(note('Why this works', sol['why']))
                if sol.get('discussion'): b.append(note('Group discussion', sol['discussion']))
                body.append((f'Unit {u}: {unit["title"]}', 'arabic', b, f'Solution {n}: {lab["title"]}'))
    toc.append('<div class="u keepnext"><i>Close</i><b>Reference and follow-up</b></div>')
    if s.get('glossary'):
        toc.append(row('gloss', 'Glossary'))
        body.append(('Glossary', 'arabic', ['<span id="gloss"></span><h2>Glossary</h2>', table({'head':['Term','Meaning'],'rows':s['glossary']})]))
    toc.append(row('next', 'Next steps'))
    b = ['<span id="next"></span><h2>Next steps</h2>']
    for key, title in [('next7','In the next 7 days'),('next30','In the next 30 days')]:
        if s.get(key): b += [f'<h3 class="keepnext">{title}</h3>', ul(s[key])]
    b += ['<h3 class="keepnext">My action plan</h3>', '<table class="plan"><thead><tr><th>Action</th><th>Owner</th><th>Due date</th></tr></thead><tbody>' + '<tr><td></td><td></td><td></td></tr>'*4 + '</tbody></table>',
          '<div><h3>My biggest takeaway</h3><div class="lines"></div></div>']
    body.append(('Next steps', 'arabic', b))
    out.append(('Contents', 'roman', toc))
    out = [(tc(x[0]), x[1], [tcb(b) for b in x[2]]) + tuple(x[3:]) for x in out]
    nb = []
    for x in body:
        if x[0] in ('Glossary', 'Next steps'): nb.append((tc(x[0]), x[1], [tcb(b) for b in x[2]]) + tuple(x[3:]))
        else: nb.append((tc(x[0]), x[1], x[2]) + tuple(tc(y) for y in x[3:]))
    return out + nb


QS_JS = r'''
const QS=__Q__, SH=__S__;
function applyQS(p){
  const d=new Date().getDate(), n=+p.dataset.pg;
  const q=QS[(n+d)%QS.length], s=SH[(n*5+d)%SH.length];
  const qt=p.querySelector('.qt'); if(qt) qt.textContent=q;
  const sl=p.querySelector('.sl'); if(sl) sl.innerHTML='<b class="dv">'+s[0]+'</b><i>'+s[1]+'</i><span>'+s[2]+' \u2014 '+s[3]+'</span>';
}
document.addEventListener('DOMContentLoaded',()=>setTimeout(()=>document.querySelectorAll('.page[data-pg]').forEach(applyQS),0));
'''

PAGINATE = r'''
async function paginate(){
  await document.fonts.ready;
  await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})));
  const book=document.getElementById('book'), tpl=document.getElementById('pagetpl'), warn=[];
  let count=1, roman=1, arabic=0;
  const R=['i','ii','iii','iv','v','vi','vii','viii','ix','x','xi','xii','xiii','xiv','xv','xvi'];
  function newPage(head,style){
    const p=tpl.content.firstElementChild.cloneNode(true);
    count++; p.id='p'+count;
    const k=(count-2)%4;
    p.insertAdjacentHTML('afterbegin',document.getElementById('h'+k).innerHTML);
    p.querySelector('.ftr').insertAdjacentHTML('afterbegin',document.getElementById('f'+k).innerHTML);
    p.querySelector('.run span').textContent=head;
    p.dataset.pg=count;
    p.querySelector('.run').insertAdjacentHTML('afterend','<div class="qt"></div>');
    p.querySelector('.ftr').insertAdjacentHTML('beforeend','<div class="sl"></div>');
    applyQS(p);
    p.querySelector('.n').textContent= style==='roman' ? (R[roman++]||roman) : ++arabic;
    book.appendChild(p); return p.querySelector('main');
  }
  const limit=m=>m.parentElement.querySelector('.ftr').getBoundingClientRect().top-8;
  const fits=m=>!m.lastElementChild || m.lastElementChild.getBoundingClientRect().bottom<=limit(m);
  for(const sec of document.querySelectorAll('template.sec')){
    let head=sec.dataset.head, cont=sec.dataset.cont||head;
    let main=newPage(head,sec.dataset.style);
    const queue=[...sec.content.cloneNode(true).children];
    while(queue.length){
      const el=queue.shift(); main.appendChild(el);
      if(fits(main)) continue;
      if(el.matches('.optional')){            // shrink the writing space rather than start a near-empty page
        const lines=el.querySelector('.lines');
        for(const h of ['18mm','9mm']){ lines.style.height=h; if(fits(main)) break; }
        if(!fits(main)){ el.remove(); warn.push('Reflection space left out (no room): '+cont); }
        continue;
      }
      let rest=null;
      const isList=/^(OL|UL)$/.test(el.tagName), isTable=el.tagName==='TABLE';
      if(isList||isTable){
        const box=isTable?el.tBodies[0]:el, moved=[];
        while(box.children.length && !fits(main)){ moved.unshift(box.lastElementChild); box.lastElementChild.remove(); }
        if(box.children.length>=2 && fits(main)){
          rest=el.cloneNode(true);
          const rb=isTable?rest.tBodies[0]:rest; rb.replaceChildren(...moved);
          if(el.tagName==='OL') rest.start=el.start+box.children.length;
        } else { moved.forEach(x=>box.appendChild(x)); }
      }
      if(rest){ queue.unshift(rest); }
      else {
        el.remove();
        const carry=[el];
        while(main.lastElementChild && main.lastElementChild.matches('.keepnext')){ const h=main.lastElementChild; h.remove(); carry.unshift(h); }
        if(!main.children.length){ carry.forEach(x=>main.appendChild(x)); warn.push('Block too tall for one page in: '+cont); }
        else queue.unshift(...carry);
        if(!queue.length) break;
      }
      main=newPage(cont,sec.dataset.style);
    }
  }
  document.querySelectorAll('[data-ref]').forEach(e=>{
    const t=document.getElementById(e.dataset.ref);
    e.textContent=t.closest('.page').querySelector('.n').textContent;
    e.closest('a').href='#'+e.dataset.ref;
  });
  const bt=document.getElementById('backtpl'); if(bt){ const b=bt.content.firstElementChild.cloneNode(true); b.id='p'+(count+1); book.appendChild(b); }
  document.querySelectorAll('template,script:not(.keep)').forEach(e=>e.remove());
  window.result=warn;
}
paginate();
'''

def main():
    spec_path, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
    s = json.loads(spec_path.read_text())
    _ph = ((s.get('front') or {}).get('letter') or {}).get('photo')
    if _ph and not Path(_ph).is_absolute(): s['front']['letter']['photo'] = str(spec_path.parent / _ph)
    check(s); out.mkdir(parents=True, exist_ok=True)
    logo = uri(ROOT/'assets/logo.png', 'image/png')
    import re as _re; year = E((_re.search(r'20\d\d', str(s['version'])) or [str(s['version'])[:4]])[0] if not _re.search(r'20\d\d', str(s['version'])) else _re.search(r'20\d\d', str(s['version'])).group(0))
    meta = ''.join(f'<div><dt>{a}</dt><dd>{E(str(s[k]))}</dd></div>' for k, a in [('code','Program code'),('version','Version'),('duration','Lab duration')])
    cover = (f'<section class="page cover" id="p1"><div class="brand"><img src="{logo}" alt="SuccessLabs Academy"></div><div class="ct">'
             f'<div class="tag">{E(s["program"].upper())} · PARTICIPANT HANDBOOK</div><h1>{E(tc(s["title"]))}</h1><p>{E(tc(s.get("subtitle","Labs and solutions")))}</p>{('<div class="tl">'+E(s['tagline'])+'</div>') if s.get('tagline') else ''}<dl>{meta}</dl></div>'
             f'<div class="art">{hero}</div><div class="strip">LEARN • ARCHITECT • TRANSFORM • LEAD</div></section>')
    bk = s.get('back') or {}
    mis = bk.get('mission') or []
    back = (f'<template id="backtpl"><section class="page cover back"><div class="brand"><img src="{logo}" alt="SuccessLabs Academy"></div><div class="ct">'
            f'<div class="tag">{E(bk.get("tag", "ARCHITECTING EXPERIENCES FOR A BETTER WORLD"))}</div><h1>{E(tc(s["title"]))}</h1>'
            + (f'<div class="tl">{E(s["tagline"])}</div>' if s.get('tagline') else '')
            + (f'<div class="mr"><b>Mission Ready</b> {" &middot; ".join(E(w) for w in mis)}</div>' if mis else '')
            + (f'<p class="bq">&ldquo;{E(bk["quote"])}&rdquo;<span>{E(bk.get("quote_by", ""))}</span></p>' if bk.get('quote') else '')
            + '<div class="bel"><b>This Book Belongs To</b>' + ''.join(f'<div class="bl"><i>{E(x)}</i><span></span></div>' for x in bk.get('fields', [])) + '</div>'
            + f'<p class="bc">Edition {E(str(s["version"]))} &middot; {E(str(s["code"]))} &middot; Revised every six months &middot; {E(bk.get("site", ""))}<br>&copy; {year} SuccessLabs Academy. All rights reserved.</p></div>'
            f'<div class="art flip">{hero}</div><div class="strip">LEARN &bull; ARCHITECT &bull; TRANSFORM &bull; LEAD</div></section></template>')
    tpls = back + ''.join(f'<template id="h{i}">{band(i,"head")}</template><template id="f{i}">{band(i,"foot")}</template>' for i in range(4))
    tpls += (f'<template id="pagetpl"><section class="page"><div class="run"><img src="{logo}" alt="SuccessLabs Academy"><span></span></div><main></main>'
             f'<div class="ftr"><span class="c">© {year} SuccessLabs Academy. All rights reserved.</span><span class="n"></span></div></section></template>')
    for sec in sections(s, spec_path.parent):
        head, style, blocks = sec[:3]
        cont = sec[3] if len(sec) > 3 else head
        tpls += f'<template class="sec" data-head="{E(head)}" data-style="{style}" data-cont="{E(cont)}">{"".join(blocks)}</template>'
    extra = ('.cover.back .ct p{margin:0}.cover.back .mr{margin:3mm 0 0;font-size:11pt;color:#fff;letter-spacing:.3mm}.cover.back .mr b{color:#9be22d;margin-right:3mm}.cover.back .ct p.bq{margin:4mm 0 0;font-style:italic;font-size:9.5pt;max-width:150mm;line-height:1.4}.cover.back .bq span{display:block;font-style:normal;font-size:7.5pt;color:#9be22d;margin-top:1mm}.cover.back .bel{margin-top:5mm;max-width:150mm}.cover.back .bel b{color:#9be22d;font-size:10pt}.cover.back .bl{display:flex;align-items:flex-end;gap:3mm;margin-top:3.6mm}.cover.back .bl i{font-style:normal;font-size:8.5pt;width:20mm}.cover.back .bl span{flex:1;border-bottom:0.3mm solid #9be22d;height:4mm}.cover.back .bc{font-size:7.5pt;opacity:.8;margin-top:5mm;line-height:1.5}.cover.back .art.flip .hero{transform:scaleX(-1)}.sigw{display:flex;align-items:center;gap:6mm;margin-top:6mm}.sigw img{width:30mm;height:30mm;border-radius:50%;border:0.9mm solid #9be22d;object-fit:cover}.sigw .sig{margin:0}.ltr{font-size:10.3pt;line-height:1.55;margin:0 0 3.2mm}.sig{margin-top:6mm;font-size:10.3pt;line-height:1.5}.sig b{color:#3f9b1f;font-size:11.5pt}.mx{padding-left:5mm;margin:3mm 0}.mx li{font-size:9.8pt;line-height:1.45;margin:0 0 2.6mm}.mx b{color:#3f9b1f}.calm{font-size:9.8pt;font-style:italic;color:#2c3e50;line-height:1.5}.calm.end{text-align:center;margin-top:3mm;color:#3f9b1f}.wf{margin:0 0 3.2mm}.wf b{color:#3f9b1f;font-size:10pt}.wf i{display:block;font-style:normal;font-size:7.8pt;color:#5a6b78;margin-bottom:0.5mm}.wl{display:block;height:6.6mm;border-bottom:0.3mm solid #9be22d}.cover .tl{margin:5mm 0 2mm;font-size:13pt;font-weight:700;letter-spacing:.3mm;color:#9be22d}.qt{padding:2mm 18mm 0;font-size:8.6pt;color:#3f9b1f;font-weight:700;min-height:8mm;line-height:1.25}.ftr{padding-top:11mm}.sl{position:absolute;left:18mm;right:18mm;bottom:16mm;text-align:center;color:#0b1d33;line-height:1.2}.sl b{display:block;font-family:NotoDev,Comfortaa,sans-serif;font-size:8.5pt}.sl i{display:block;font-style:normal;font-size:6.6pt;color:#3f9b1f}.ftr .sl span{position:static;display:block;font-size:6.8pt;font-weight:400;color:#4d5c68;bottom:auto}.prc{margin:3mm 0;border:1px solid #9be22d;border-radius:3mm;background:#f4faec;padding:2.5mm 4mm}.prc h3{margin:0 0 1.5mm}.prc p{font-size:9pt;margin:1mm 0}.prc b{color:#3f9b1f}'
             '.lines{background:repeating-linear-gradient(#fff 0 8.2mm,#b9cbb0 8.2mm 8.6mm,#fff 8.6mm 9mm)}main>.u{display:flex;gap:4mm;margin-top:5mm;border-bottom:2px solid #9be22d;padding-bottom:1.5mm}.u i{font-style:normal;color:#3f9b1f;font-weight:700;min-width:20mm}'
             '.run img{width:17mm;height:17mm}main>*{display:flow-root}main>table{display:table}main>ol,main>ul{display:block}'
             'caption{text-align:left;font-size:8.5pt;color:#4d5c68}.tocrow{display:flex;justify-content:space-between;padding:2mm 3mm 2mm 24mm;color:inherit;text-decoration:none;background:#f4faec;margin-top:1px}'
             '.tocrow em{font-style:normal}figure img{display:block;max-width:100%;max-height:110mm;margin:auto}h2,h3{break-after:avoid}td{overflow-wrap:anywhere}table.notes td{height:12mm;border-width:0 0 1px 0}table.sheet td{height:13mm;border:1px solid #b9c9a6}table.sheet th{border:1px solid #b9c9a6}')
    QSJS = QS_JS.replace('__Q__', json.dumps(s.get('quotes') or QUOTES, ensure_ascii=False)).replace('__S__', json.dumps(s.get('shlokas') or SHLOKAS, ensure_ascii=False))
    doc = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
           f'<title>{E(s["title"])} | SuccessLabs Academy</title><style>{fonts()}{CSS}{extra}</style></head><body><div id="book">{cover}</div>{tpls}<script class="keep">{QSJS}</script><script>{PAGINATE}</script></body></html>')
    name = re.sub(r'[^A-Za-z0-9]+', '_', f'SLA {s["program"]} {s["title"]}').strip('_')
    html, pdf = out/f'{name}.html', out/f'{name}.pdf'
    html.write_text(doc, encoding='utf-8')
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1200, 'height': 900})
        pg.goto(html.resolve().as_uri()); pg.wait_for_function('window.result !== undefined')
        for w in pg.evaluate('window.result'): print('WARNING:', w)
        html.write_text(pg.content(), encoding='utf-8')
        pg.pdf(path=str(pdf), prefer_css_page_size=True, print_background=True)
        print(f'{pg.locator(".page").count()} pages\n{pdf}\n{html}'); b.close()

if __name__ == '__main__': main()

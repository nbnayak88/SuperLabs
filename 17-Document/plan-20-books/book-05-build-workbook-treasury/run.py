import sys,os
B='/home/claude/nbnayak88/superlabs/17-Document/plan-20-books/builder/scripts'
sys.path.insert(0,B); os.chdir('/home/user/w/full')
src=open(B+'/build.py').read()
def r(a,b):
    global src
    assert a in src,a; src=src.replace(a,b)
r("p.chromium.launch()","p.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox'])")
r("    return f'<figure>{art}<figcaption>{E(f.get(\"caption\", \"\"))}</figcaption></figure>'",
  "    if f.get('link'): return f'<figure class=\"qr\"><a href=\"{E(f[\"link\"])}\">{art}</a><figcaption>{E(f.get(\"caption\", \"\"))}</figcaption></figure>'\n    return f'<figure>{art}<figcaption>{E(f.get(\"caption\", \"\"))}</figcaption></figure>'")
r('This material is for registered participants of SuccessLabs Academy programs. Please do not copy or redistribute it without written permission.','You may read this book free online and share its link. Please do not copy, sell or republish it without written permission.')  # public edition: terms chosen for a free online book
r("figure img{display:block;",".cover.back .ct p.bc{margin-top:6mm!important}.cover.back h1{font-size:23pt!important;margin:2mm 0!important}th{background-repeat:no-repeat!important;background-origin:border-box!important}figure.qr{display:flex!important;align-items:center;gap:6mm;border:1px solid #9be22d;border-radius:3mm;padding:2mm 4mm;margin:3mm 0;break-inside:avoid}figure.qr img{width:30mm;height:30mm;margin:0!important}figure.qr figcaption{text-align:left;font-size:9.5pt}figure img{display:block;")
r("def uri(p, mime):\n    return f'data:{mime};base64,' + base64.b64encode(Path(p).read_bytes()).decode()",
"def uri(p, mime):\n    import hashlib,shutil\n    b=Path(p).read_bytes(); n=hashlib.sha1(b).hexdigest()[:10]+Path(p).suffix\n    d=Path('out/assets'); d.mkdir(parents=True,exist_ok=True); (d/n).write_bytes(b); return 'assets/'+n")
r("for _ in range(16))","for _ in range(14))")
r('td{overflow-wrap:anywhere}','td{overflow-wrap:break-word}')
r("if(rest){ queue.unshift(rest); }","if(rest && el.matches('.notes') && el.tBodies[0].children.length>=6) rest=null, el.dataset.cut=1;\n      if(el.dataset.cut){ if(!queue.length) break; }\n      else if(rest){ queue.unshift(rest); }")

import blocks as BK
assert "'" not in BK.CSS and "\\" not in BK.CSS
r("figure img{display:block;",BK.CSS.replace("\n","")+"figure img{display:block;")
r("            if lab.get('goal'): b.append(f'<div class=\"goal\"><b>You will be able to</b> {E(lab[\"goal\"])}</div>')",
"""            if lab.get('goal'): b.append(f'<div class="goal"><b>You will be able to</b> {E(lab["goal"])}</div>')
            _sc=b.pop(1) if lab.get('scenario') else ''
            b+=BK.begin(n); body.append((f'Unit {u}: {unit["title"]}', 'arabic', b, f'Lab {n}: {lab["title"]}'))
            body.append((f'Lab {n}: arrive before you begin', 'arabic', BK.ritual(n)))
            b=['<h3 class="keepnext">The situation</h3>',_sc]""")
r("            if lab.get('checkpoint'):\n","            b+=BK.deep(n)\n            if lab.get('checkpoint'):\n")
r("            if lab.get('reflection', True): b","            b+=BK.close(n,uri)\n            if lab.get('reflection', True): b")
r("                if sol.get('discussion'): b.append(note('Group discussion', sol['discussion']))\n","                if sol.get('discussion'): b.append(note('Group discussion', sol['discussion']))\n                b+=BK.answers(n)\n")
r("                body.append((f'Unit {u}: {unit[\"title\"]}', 'arabic', b, f'Solution {n}: {lab[\"title\"]}'))","                body.append((f'Unit {u}: {unit[\"title\"]}', 'arabic', b, f'Solution {n}: {lab[\"title\"]}'))\n                body.append((f'After Lab {n}: your next step', 'arabic', BK.pitch(n,lab['title'],uri)))")
r("    if s.get('glossary'):\n        toc.append(row('gloss', 'Glossary'))","    for _i,_t,_b in BK.back(uri):\n        toc.append(row(_i,_t)); body.append((_t,'arabic',_b))\n    if s.get('glossary'):\n        toc.append(row('gloss', 'Glossary'))")
sys.argv=['build.py','spec.json','out']
exec(compile(src,B+'/build.py','exec'),{'BK':BK,'__name__':'__main__','__file__':B+'/build.py'})

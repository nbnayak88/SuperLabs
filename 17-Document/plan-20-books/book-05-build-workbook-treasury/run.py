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
r("figure img{display:block;",".cover.back .ct p.bc{margin-top:6mm!important}.cover.back h1{font-size:23pt!important;margin:2mm 0!important}th{background-repeat:no-repeat!important;background-origin:border-box!important}figure.qr{display:flex!important;align-items:center;gap:6mm;border:1px solid #9be22d;border-radius:3mm;padding:2mm 4mm;margin:3mm 0;break-inside:avoid}figure.qr img{width:30mm;height:30mm;margin:0!important}figure.qr figcaption{text-align:left;font-size:9.5pt}figure img{display:block;")
r("def uri(p, mime):\n    return f'data:{mime};base64,' + base64.b64encode(Path(p).read_bytes()).decode()",
"def uri(p, mime):\n    import hashlib,shutil\n    b=Path(p).read_bytes(); n=hashlib.sha1(b).hexdigest()[:10]+Path(p).suffix\n    d=Path('out/assets'); d.mkdir(parents=True,exist_ok=True); (d/n).write_bytes(b); return 'assets/'+n")
r("for _ in range(16))","for _ in range(14))")
r('td{overflow-wrap:anywhere}','td{overflow-wrap:break-word}')
r("if(rest){ queue.unshift(rest); }","if(rest && el.matches('.notes') && el.tBodies[0].children.length>=6) rest=null, el.dataset.cut=1;\n      if(el.dataset.cut){ if(!queue.length) break; }\n      else if(rest){ queue.unshift(rest); }")
sys.argv=['build.py','spec.json','out']
exec(compile(src,B+'/build.py','exec'),{'__name__':'__main__','__file__':B+'/build.py'})

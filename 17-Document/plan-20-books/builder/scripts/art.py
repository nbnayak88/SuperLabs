import random
NAVY='#071a2b';L='#9be22d';G='#3f9b1f'
def flask(x,y,s=1): return f'<g transform="translate({x},{y}) scale({s})"><path d="M-3-17H3M-2-17V-6L-11 10Q-12 14-8 14H8Q12 14 11 10L2-6V-17" fill="none" stroke="#fff" stroke-width="1.8"/><path d="M-6 3H6L10 11Q10 13 8 13H-8Q-10 13-10 11Z" fill="{L}"/><circle cx="1" cy="-3" r="1.5" fill="{L}"/></g>'
def globe(x,y): return f'<g transform="translate({x},{y})" fill="none" stroke="{L}" stroke-width="1.2"><circle r="14"/><ellipse rx="6" ry="14"/><path d="M-14 0H14M-12-7H12M-12 7H12"/></g><path d="M{x-17} {y-14}l17-7 17 7-17 7z" fill="#fff"/>'
def city(x,y): return ''.join(f'<rect x="{x+i*9}" y="{y-a}" width="7" height="{a}" fill="{L}" opacity="{.45+i*.1}"/>' for i,a in enumerate([14,24,32,20,28]))
def people(x,y): return ''.join(f'<g fill="{c}"><circle cx="{x+d}" cy="{y-r}" r="{r*.75}"/><path d="M{x+d-r*1.4} {y+r*1.8}q{r*1.4} {-r*3} {r*2.8} 0z"/></g>' for d,r,c in((-17,5,'#fff'),(0,7,L),(17,5,'#fff')))
def network(seed,wd,ht,n=26):
    r=random.Random(seed);p=[(r.uniform(0,wd),r.uniform(3,ht-3)) for _ in range(n)];o=''
    for i,a in enumerate(p):
        for c in sorted(p,key=lambda q:(q[0]-a[0])**2+(q[1]-a[1])**2)[1:3]:
            o+=f'<path d="M{a[0]:.0f} {a[1]:.0f}L{c[0]:.0f} {c[1]:.0f}" stroke="{L}" stroke-width=".6" opacity=".35"/>'
        o+=f'<circle cx="{a[0]:.0f}" cy="{a[1]:.0f}" r="{r.uniform(1,2.6):.1f}" fill="{L}" opacity=".8"/>'
    return o
MOT=[flask,lambda x,y:globe(x,y),lambda x,y:city(x-22,y+16),lambda x,y:people(x,y)]
def band(i,kind):
    # 210 x 14.85 mm = 5% of A4 height ; viewBox units 840 x 59.4
    if kind=='head':
        art=network(i,840,59)+f'<path d="M560 0H840V59H520Z" fill="url(#g{kind}{i})"/>'+MOT[i%4](780,31)+MOT[(i+1)%4](690,31)
        bg=NAVY
    else:
        art=f'<path d="M0 34Q210 4 420 32T840 24V59H0Z" fill="url(#g{kind}{i})"/>'+''.join(f'<circle cx="{c}" cy="{y}" r="{s}" fill="{L}" opacity=".7"/>' for c,y,s in((300+i*17%90,14,5),(330+i*17%90,24,3),(520,12,4)))
        bg='transparent'
    return f'<svg class="{kind}" viewBox="0 0 840 59.4" preserveAspectRatio="none" style="background:{bg}"><defs><linearGradient id="g{kind}{i}"><stop stop-color="{G}"/><stop offset="1" stop-color="{L}"/></linearGradient></defs>{art}</svg>'


hero=f'<svg class="hero" viewBox="0 0 840 300" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="cg" x2="1" y2="1"><stop stop-color="{G}"/><stop offset="1" stop-color="{L}"/></linearGradient></defs><rect width="840" height="300" fill="url(#cg)"/><path d="M0 40Q250 -10 480 50T840 20V262Q620 310 380 255T0 275Z" fill="{NAVY}"/>{network(7,840,300,70)}<g transform="translate(170,165) scale(2.2)">{people(0,0)}</g><g transform="translate(340,185) scale(2.2)">{city(-22,16)}</g><g transform="translate(510,160) scale(2.2)">{globe(0,0)}</g><g transform="translate(670,165) scale(3)">{flask(0,0)}</g></svg>'
CSS=f'''*{{box-sizing:border-box;margin:0;padding:0}}@page{{size:A4;margin:0}}
body{{font-family:Comfortaa;background:#dfe5da;color:#14222e;font-size:10.5pt;line-height:1.65;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.page{{width:210mm;height:297mm;background:#fff;margin:8mm auto;position:relative;overflow:hidden}}
svg.head,svg.foot{{display:block;width:210mm;height:14.85mm}}
.run{{display:flex;align-items:center;gap:3mm;padding:1.5mm 18mm;font-size:8pt;color:#4d5c68;justify-content:space-between}}.run img{{width:17mm;height:17mm}}
main{{padding:3mm 18mm}}.ftr{{position:absolute;bottom:0;left:0;width:210mm}}.ftr span{{position:absolute;bottom:2mm;font-size:7.5pt;color:{NAVY};font-weight:700}}.c{{left:18mm;white-space:nowrap}}.ftr .n{{right:18mm;bottom:5mm;font-size:10pt;line-height:1.2}}
h2{{font-size:19pt;color:{NAVY};line-height:1.3;margin:2mm 0 5mm}}h3{{margin:6mm 0 2mm;color:{G}}}p{{margin-bottom:4mm}}.small{{font-size:8.5pt;color:#4d5c68}}
ol,ul{{margin:0 0 3mm 6mm}}.keep{{break-inside:avoid}}.cap{{font-size:8.5pt;margin:0;color:#4d5c68}}.plan td{{height:10mm}}li{{margin-bottom:2mm;padding-left:2mm}}li::marker{{color:{G};font-weight:700}}
table{{width:100%;border-collapse:collapse;margin:2mm 0 5mm;font-size:9.5pt}}th{{background:linear-gradient(90deg,{G},{L});color:{NAVY};text-align:left}}td,th{{padding:2mm 3mm;border-bottom:1px solid #d5e3cb}}tr:nth-child(odd) td{{background:#f4faec}}
.conv td{{padding:3mm}}.ic{{display:inline-block;width:10mm;height:10mm;line-height:10mm;text-align:center;border-radius:50%;background:{NAVY};color:{L}}}
.toc .u{{display:flex;gap:4mm;margin-top:5mm;border-bottom:2px solid {L};padding-bottom:1.5mm}}.u i{{font-style:normal;color:{G};font-weight:700;width:20mm}}.toc a{{display:flex;justify-content:space-between;padding:2mm 3mm 2mm 24mm;color:inherit;text-decoration:none;background:#f4faec;margin-top:1px}}.toc em{{font-style:normal}}
.op{{display:flex;align-items:center;gap:5mm;margin-bottom:3mm}}.tab{{background:linear-gradient(135deg,{G},{L});color:{NAVY};font-weight:700;font-size:15pt;line-height:1.35;padding:4mm 8mm;border-radius:0 12mm 0 12mm}}.op.solution .tab{{background:{NAVY};color:{L}}}.meta{{font-size:8.5pt;margin-left:auto}}
.goal,.note,.check{{border-radius:3mm;padding:3mm 4mm;margin:3mm 0 4mm;background:#f4faec}}.goal{{border:1.5px dashed {G}}}.note{{border-left:2mm solid {L}}}.note b,.check b{{display:block;color:{G}}}.warn{{border-color:#e59b13;background:#fff7e8}}.warn b{{color:#9a6200}}.check label{{display:block}}
figure{{margin:4mm 0}}figure svg{{width:100%;font:12px Comfortaa}}figcaption{{font-size:8pt;text-align:center}}.lines{{height:27mm;background:repeating-linear-gradient(#fff 0 8.6mm,#b9cbb0 8.6mm 9mm)}}
.cover{{background:{NAVY};color:#fff}}.brand{{height:84mm;padding:14mm 18mm 0}}.brand img{{width:59.4mm;display:block}}.art{{height:78mm;position:absolute;left:0;bottom:14.85mm;width:100%}}.hero{{width:100%;height:100%;display:block}}
.ct{{padding:0 18mm}}.tag{{color:{L};font-size:9pt;font-weight:700;letter-spacing:1px}}h1{{font-size:34pt;line-height:1.25;margin:5mm 0}}dl{{display:flex;gap:14mm;margin-top:9mm}}dt{{font-size:8pt;color:{L}}}
.strip{{position:absolute;bottom:0;width:100%;height:14.85mm;line-height:14.85mm;text-align:center;background:linear-gradient(90deg,{G},{L});color:{NAVY};font-weight:700}}
@media print{{body{{background:#fff}}.page{{margin:0;break-after:page}}}}
@media screen and (max-width:820px){{.page{{zoom:.46;margin:4mm auto}}}}'''

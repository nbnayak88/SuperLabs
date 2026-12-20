from playwright.sync_api import sync_playwright
import os
base='file:///home/claude/superlabs/11-Scale/cv/'
with sync_playwright() as p:
    b=p.chromium.launch(); 
    for w,h,name in ((1280,900,'d'),(390,844,'m')):
        pg=b.new_page(viewport={'width':w,'height':h}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(base+'index.html'); pg.wait_for_timeout(500)
        n=pg.locator('tr.row').count(); vis=pg.locator('tr.row:visible').count()
        pg.click('button.tab[data-d=scm]'); sv=pg.locator('tr.row:visible').count()
        pg.fill('#q','ariba'); pg.click('button.tab[data-d=proc]'); pv=pg.locator('tr.row:visible').count()
        ov=pg.evaluate('document.documentElement.scrollWidth>innerWidth')
        print(name,n,vis,sv,pv,'overflow',ov,errs)
        if name=='d': pg.fill('#q',''); pg.click('button.tab[data-d=all]'); pg.screenshot(path='/tmp/hub.png')
        pg2=b.new_page(viewport={'width':w,'height':h}); e2=[]
        pg2.on('pageerror',lambda e:e2.append(str(e)))
        pg2.goto(base+'fin-fi12-connected-financial-enterprises/index.html'); pg2.wait_for_timeout(500)
        chips=pg2.locator('button.chip'); c0=pg2.locator('li.item:visible').count()
        chips.nth(1).click(); c1=pg2.locator('li.item:visible').count()
        print(' page chips',chips.count(),c0,c1,'overflow',pg2.evaluate('document.documentElement.scrollWidth>innerWidth'),e2)
        if name=='d': pg2.screenshot(path='/tmp/page.png')
    b.close()

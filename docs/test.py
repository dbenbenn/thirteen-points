import asyncio, pathlib
URL = pathlib.Path(__file__).with_name('index.html').resolve().as_uri()
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        pg=await b.new_page(viewport={'width':1100,'height':900}); pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
        await pg.goto(URL); await pg.wait_for_timeout(500); say=lambda: pg.inner_text('#say')
        print('1 start:',await say()); await pg.screenshot(path='/tmp/w1.png')
        A=await pg.locator('#a').bounding_box(); B=await pg.locator('#b').bounding_box(); u=A['width']/3.44; at=lambda x,y,K=A:(K['x']+K['width']/2+u*x,K['y']+K['height']/2-u*y)
        P=await pg.evaluate('P'); await pg.mouse.click(*at(*P[0])); await pg.wait_for_timeout(200); print('2 click point 0, sel =',await pg.evaluate('sel'))
        z0=await pg.evaluate('z'); await pg.mouse.move(*at(1.5,-1.5)); await pg.mouse.down(); await pg.mouse.move(*at(1.2,-1.3),steps=5); await pg.mouse.up(); z1=await pg.evaluate('z'); print('3 drag packing by (-.3,.2):',[round(b-a,3) for a,b in zip(z0,z1)])
        await pg.mouse.click(*at(.3,.4,B)); await pg.wait_for_timeout(100); print('4 click dual (.3,.4): dist of selected =',await pg.evaluate('dist(P[sel],z)'))
        await pg.click('#best'); await pg.wait_for_timeout(900); print('5 best:',await say(), await pg.evaluate('info.best'))
        await pg.click('[data-set=bn]'); await pg.click('#best'); await pg.wait_for_timeout(900); print('6 18 pts:',await say(), await pg.evaluate('info.best'))
        await pg.evaluate("()=>{const r=document.getElementById('rot');r.value=20;r.dispatchEvent(new Event('input'))}"); await pg.wait_for_timeout(300); print('7 rotated 20:',await say(), await pg.evaluate('info.best')); await pg.screenshot(path='/tmp/w2.png')
        w=await pg.evaluate("()=>{const r=document.getElementById('rot'),o=new Set();for(let v=0;v<=60;v+=.5){r.value=v;r.dispatchEvent(new Event('input'));const b=r.getBoundingClientRect(),c=document.getElementById('unit').getBoundingClientRect();o.add([b.x,b.width,c.x,c.y].map(x=>x.toFixed(2)).join())}return [...o]}"); print('slider layouts over the whole range (want 1):',len(w)); assert len(w)==1
        t=await pg.evaluate("()=>{const s=performance.now();for(let i=0;i<5;i++)compute();return (performance.now()-s)/5}"); print('ms full',t,'ms coarse',await pg.evaluate("()=>{const s=performance.now();for(let i=0;i<5;i++)compute(200);return (performance.now()-s)/5}"))
        m=await b.new_page(viewport={'width':390,'height':844},color_scheme='dark',device_scale_factor=2); m.on('pageerror',lambda e:errs.append(str(e))); await m.goto(URL); await m.wait_for_timeout(500); await m.screenshot(path='/tmp/w3.png',full_page=True); print('overflow',await m.evaluate('document.documentElement.scrollWidth'))
        print('errors',errs); await b.close()
asyncio.run(main())

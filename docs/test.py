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
        pos=set()
        for k in ('hard','bn','rnd'):
            await pg.click(f'[data-set={k}]'); await pg.click('#best'); await pg.wait_for_timeout(700); pos.add(await pg.evaluate("document.getElementById('more').getBoundingClientRect().y+scrollY"))
        assert len(pos)==1,pos; print('buttons stay put')
        N=lambda: pg.evaluate('P.length'); await pg.click('[data-set=hard]'); await pg.click('#more'); await pg.click('#more'); assert await N()==15
        await pg.click('[data-set=rnd]'); assert await N()==15; await pg.click('#less'); assert await N()==14; print('stepper ok; shown',await pg.inner_text('#n'))
        await pg.click('[data-set=hard]'); assert await N()==13; await pg.wait_for_timeout(500); await pg.locator('#a').scroll_into_view_if_needed(); A=await pg.locator('#a').bounding_box(); await pg.mouse.dblclick(*at(-1.4,1.4,A)); q=await pg.evaluate('P[P.length-1]'); assert await N()==14 and abs(q[0]+1.4)<.02 and abs(q[1]-1.4)<.02,q
        await pg.keyboard.press('Delete'); assert await N()==13; print('double-click and Delete ok')
        for _ in range(14): await pg.evaluate("document.getElementById('less').click()")
        await pg.wait_for_timeout(200); assert await N()==1; print('one point:',await say())
        await pg.evaluate("for(let i=0;i<60;i++)document.getElementById('more').click()"); await pg.wait_for_timeout(300); assert await N()==40; print('forty:',await say()); await pg.click('[data-set=hard]')
        t=await pg.evaluate("()=>{const s=performance.now();for(let i=0;i<5;i++)compute();return (performance.now()-s)/5}"); print('ms full',t,'ms coarse',await pg.evaluate("()=>{const s=performance.now();for(let i=0;i<5;i++)compute(200);return (performance.now()-s)/5}"))
        m=await b.new_page(viewport={'width':390,'height':844},color_scheme='dark',device_scale_factor=2); m.on('pageerror',lambda e:errs.append(str(e))); await m.goto(URL); await m.wait_for_timeout(500); await m.screenshot(path='/tmp/w3.png',full_page=True); print('overflow',await m.evaluate('document.documentElement.scrollWidth'))
        print('errors',errs); await b.close()
asyncio.run(main())

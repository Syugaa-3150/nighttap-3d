import os as _o,pathlib as _pl
W=_o.environ.get('IKOI_WORK') or ('/home/claude' if _o.path.isdir('/home/claude') else _o.path.dirname(_o.path.abspath(__file__)))
URL_V2=_pl.Path(W,'v2','index.html').as_uri()
URL_SITE=_pl.Path(W,'site','index.html').as_uri()
import asyncio
from playwright.async_api import async_playwright
exec(open('t7.py').read().split('async def main')[0])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        pg=await b.new_page(viewport={'width':1280,'height':720})
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.route('**/*',route)
        await pg.goto(URL_SITE); await pg.wait_for_timeout(3000)
        await pg.click('#tNew'); await pg.click('[data-sn="1"]'); await pg.click('[data-diff="easy"]'); await pg.click('#tN'); await pg.wait_for_timeout(4000)
        print('errs',errs[:3]); await b.close()
asyncio.run(main())

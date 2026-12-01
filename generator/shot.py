import asyncio,sys
from playwright.async_api import async_playwright
TAG=sys.argv[1]; PAGES=sys.argv[2].split(','); BASEURL=sys.argv[3] if len(sys.argv)>3 else 'http://127.0.0.1:8941/'
WID=[int(x) for x in (sys.argv[4] if len(sys.argv)>4 else '1440,390').split(',')]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w in WID:
            ctx=await b.new_context(viewport={'width':w,'height':900 if w>500 else 844},device_scale_factor=1)
            await ctx.add_init_script("try{sessionStorage.setItem('ce-intro','1')}catch(e){}")
            pg=await ctx.new_page()
            for n in PAGES:
                await pg.goto(BASEURL+n+'.html',wait_until='domcontentloaded',timeout=60000); await pg.wait_for_timeout(1200)
                await pg.screenshot(path=f'/workspace/celebrity/shots/{TAG}_{n}_{w}_top.png')
                y=0
                while y < await pg.evaluate('document.body.scrollHeight'):
                    await pg.evaluate(f'scrollTo({{top:{y},behavior:"instant"}})'); await pg.wait_for_timeout(90); y+=400
                await pg.wait_for_timeout(2200); await pg.evaluate('scrollTo({top:0,behavior:"instant"})'); await pg.wait_for_timeout(600)
                await pg.screenshot(path=f'/workspace/celebrity/shots/{TAG}_{n}_{w}.png',full_page=True)
            await ctx.close()
        await b.close()
asyncio.run(main())

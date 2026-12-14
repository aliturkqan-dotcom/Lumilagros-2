import asyncio
from playwright.async_api import async_playwright
DB="http://localhost:8787"; G=f"{DB}/index.html?db={DB}&test=1&fast=1&q=low"
async def until(pg, js, t=180000): await pg.wait_for_function(js, timeout=t, polling=500)
async def join(b, name, ch):
    ctx = await b.new_context(viewport={"width":1280,"height":720}); pg = await ctx.new_page()
    await pg.goto(G); await until(pg,"!document.getElementById('startbtn').disabled"); await pg.click("#startbtn"); await pg.wait_for_timeout(300); await pg.click("#skip"); await pg.wait_for_timeout(500)
    for _ in range(ch): await pg.click("#chNext")
    await pg.fill("#nm", name); await pg.click(".team[data-code='8b']"); await pg.click("#go"); await until(pg,"window.__L2 && __L2.W.go"); return pg
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
        A = await join(b,"Aysel",1); B = await join(b,"Murad",3); C = await join(b,"Nigar",2)
        await B.evaluate("__L2.W.hero.position.set(-1.5,0,4); __L2.W.hero.rotation.y=0"); await C.evaluate("__L2.W.hero.position.set(1.8,0,3.5); __L2.W.hero.rotation.y=.4")
        await A.evaluate("__L2.W.hero.position.set(0,0,9); __L2.W.hero.rotation.y=Math.PI; __L2.W.yaw=0")
        await A.wait_for_timeout(6000)
        print(await A.evaluate("JSON.stringify(Object.values(__L2.GH).map(q=>({nm:q.nm, vis:q.ch.root.visible, tag:!!q.ch.tag, tagvis:q.ch.tag&&q.ch.tag.visible, pos:[q.ch.root.position.x.toFixed(1),q.ch.root.position.z.toFixed(1)]})))"))
        await B.evaluate("document.getElementById('wv').click()"); await A.wait_for_timeout(2500)
        await A.screenshot(path="/tmp/tag_A.png")
        await b.close()
asyncio.run(main())

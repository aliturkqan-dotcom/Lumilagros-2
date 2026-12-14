import asyncio
from playwright.async_api import async_playwright
G="http://localhost:8787/index.html?db=http://localhost:8787&test=1&fast=1&q=high"
async def until(pg, js, t=180000): await pg.wait_for_function(js, timeout=t, polling=500)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
        pg = await (await b.new_context(viewport={"width":1280,"height":720})).new_page()
        await pg.goto(G); await until(pg,"!document.getElementById('startbtn').disabled"); await pg.click("#startbtn"); await pg.wait_for_timeout(300); await pg.click("#skip"); await pg.wait_for_timeout(500)
        await pg.fill("#nm","Işıq"); await pg.click("#go"); await until(pg,"window.__L2 && __L2.W.go"); await pg.wait_for_timeout(2500)
        await pg.screenshot(path="/tmp/L_plaza.png")
        # near a crystal cluster
        await pg.evaluate("(()=>{const c=__L2.W.crys.find(c=>Math.hypot(c[0],c[2])<60&&Math.hypot(c[0],c[2])>20); __L2.W.hero.position.set(c[0]+1.6,0,c[2]+1.6); __L2.W.hero.rotation.y=Math.atan2(-1.6,-1.6); __L2.W.yaw=Math.atan2(1.6,1.6);})()")
        await pg.wait_for_timeout(3500); await pg.screenshot(path="/tmp/L_crys.png")
        # stage 1 crystal close
        await pg.evaluate("(()=>{const s=__L2.STG[0]; __L2.W.hero.position.set(s.cx+2.2,0,s.cz+2.2); __L2.W.yaw=.8;})()"); await pg.wait_for_timeout(3500); await pg.screenshot(path="/tmp/L_stage1.png")
        # 5 parts, face from front
        await pg.evaluate("(()=>{const S=__L2.G.S; S.parts=[1,1,1,1,1]; __L2.W.hero.position.set(0,0,4); __L2.W.hero.rotation.y=0; __L2.W.yaw=0; __L2.W.pulse=0;})()")
        await pg.wait_for_timeout(3000); await pg.evaluate("(()=>{const c=__L2.cam();})()"); await pg.screenshot(path="/tmp/L_face5.png")
        await pg.evaluate("__L2.W.hero.rotation.y=Math.PI"); await pg.wait_for_timeout(2500); await pg.screenshot(path="/tmp/L_back5.png")
        await b.close()
asyncio.run(main())

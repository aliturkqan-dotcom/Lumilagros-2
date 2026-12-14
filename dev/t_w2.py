import asyncio
from playwright.async_api import async_playwright
G="http://localhost:8787/index.html?db=http://localhost:8787&test=1&fast=1&q=high"
async def until(pg, js, t=180000): await pg.wait_for_function(js, timeout=t, polling=500)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
        pg = await (await b.new_context(viewport={"width":1280,"height":720})).new_page(); logs=[]
        pg.on("pageerror", lambda e: logs.append(str(e))); pg.on("console", lambda m: logs.append(m.text) if m.type=="error" else None)
        await pg.goto(G); await until(pg,"!document.getElementById('startbtn').disabled")
        await pg.click("#startbtn"); await pg.wait_for_timeout(300); await pg.click("#skip"); await pg.wait_for_timeout(3500); await pg.screenshot(path="/tmp/W_select.png")
        await pg.click("#chNext"); await pg.click("#chNext"); await pg.fill("#nm","Aysel"); await pg.click("#go"); await until(pg,"window.__L2 && __L2.W.go"); await pg.wait_for_timeout(1500)
        async def view(px,pz,yaw,pitch,name,wait=3500):
            await pg.evaluate(f"__L2.W.hero.position.set({px},0,{pz}); __L2.W.yaw={yaw}; __L2.W.hero.rotation.y={yaw}+Math.PI; __L2.W.pitch={pitch}"); await pg.wait_for_timeout(wait); await pg.screenshot(path=f"/tmp/W_{name}.png")
        await view(0,4,3.14159,.15,"portal")
        await view(0,0,0,.55,"clock")
        await view(-14,6,-1.1,.2,"arcade")
        await view(18,5,-1.4,.2,"east")
        await pg.evaluate("__L2.W.hero.position.set(0,0,6); __L2.W.hero.rotation.y=0; __L2.W.yaw=0; __L2.W.pitch=0"); await pg.wait_for_timeout(500)
        await pg.evaluate("(()=>{const c=__L2.cam(); __L2.W.lk.set(0,1.6,6);})()"); await pg.wait_for_timeout(2500); await pg.screenshot(path="/tmp/W_hero.png")
        print("\n".join(logs[:10])); await b.close()
asyncio.run(main())

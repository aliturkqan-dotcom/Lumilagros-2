import asyncio
from playwright.async_api import async_playwright
G="http://localhost:8787/index.html?db=http://localhost:8787&test=1&fast=1&q=high"
async def until(pg, js, t=180000): await pg.wait_for_function(js, timeout=t, polling=500)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
        pg = await (await b.new_context(viewport={"width":1280,"height":720})).new_page(); logs=[]
        pg.on("pageerror", lambda e: logs.append(str(e))); pg.on("console", lambda m: logs.append(m.text) if m.type=="error" else None)
        await pg.goto(G); await until(pg,"!document.getElementById('startbtn').disabled"); await pg.screenshot(path="/tmp/N_splash.png")
        await pg.click("#startbtn"); await pg.wait_for_timeout(300); await pg.click("#skip"); await pg.wait_for_timeout(3000); await pg.screenshot(path="/tmp/N_select.png")
        await pg.fill("#nm","Aysel"); await pg.click("#go"); await until(pg,"window.__L2 && __L2.W.go"); await pg.wait_for_timeout(1500)
        async def view(px,pz,yaw,name,wait=3500):
            await pg.evaluate(f"__L2.W.hero.position.set({px},0,{pz}); __L2.W.yaw={yaw}; __L2.W.hero.rotation.y={yaw}+Math.PI; __L2.W.pitch=.25"); await pg.wait_for_timeout(wait); await pg.screenshot(path=f"/tmp/N_{name}.png")
        await view(0,5,3.14159,"portal")
        await view(20,-2,-2.3,"maus")
        await view(-30,-3,1.25,"trail")
        await view(-46,-6,1.3,"garden")
        await pg.evaluate("(()=>{const S=__L2.G.S; S.parts=[1,1,1,1,1]; S.sub=[1,2,1,1,1];})()"); await pg.evaluate("__L2.W.hero.position.set(0,0,-8)")
        await pg.evaluate("__L2.finalDone()"); await pg.wait_for_timeout(9000); await pg.screenshot(path="/tmp/N_fin1.png"); await pg.wait_for_timeout(5000); await pg.screenshot(path="/tmp/N_fin2.png")
        print("\n".join(logs[:10])); await b.close()
asyncio.run(main())

import asyncio, sys, time
from playwright.async_api import async_playwright
BASE="http://localhost:8787/index.html?db=http://localhost:8787&test=1"
async def main(w=1280,h=720,tag="d"):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist","--autoplay-policy=no-user-gesture-required"])
        pg = await b.new_page(viewport={"width":w,"height":h}, device_scale_factor=1, is_mobile=(w<600), has_touch=(w<600))
        logs=[]
        pg.on("console", lambda m: logs.append(f"[{m.type}] {m.text}") if m.type in ("error","warning") and "GPU stall" not in m.text else None)
        pg.on("pageerror", lambda e: logs.append(f"[pageerror] {e}"))
        t0=time.time()
        await pg.goto(BASE)
        await pg.wait_for_function("!document.getElementById('startbtn').disabled", timeout=180000)
        print("loaded in", round(time.time()-t0,1),"s")
        await pg.wait_for_timeout(800); await pg.screenshot(path=f"/tmp/{tag}_1splash.png")
        await pg.click("#startbtn"); await pg.wait_for_timeout(3500); await pg.screenshot(path=f"/tmp/{tag}_2intro.png")
        await pg.wait_for_timeout(5000); await pg.screenshot(path=f"/tmp/{tag}_3intro.png")
        await pg.wait_for_timeout(8000); await pg.screenshot(path=f"/tmp/{tag}_4intro.png")
        await pg.click("#skip"); await pg.wait_for_timeout(2500); await pg.screenshot(path=f"/tmp/{tag}_5select.png")
        await pg.fill("#nm","Aysel"); await pg.click(".team[data-code='8b']"); await pg.click("#chNext"); await pg.wait_for_timeout(1200); await pg.screenshot(path=f"/tmp/{tag}_6select2.png")
        await pg.click("#go"); await pg.wait_for_timeout(5000); await pg.screenshot(path=f"/tmp/{tag}_7play.png")
        fps = await pg.evaluate("new Promise(r=>{let n=0,t=performance.now();function f(){n++; if(performance.now()-t<3000) requestAnimationFrame(f); else r(n/3)} requestAnimationFrame(f)})")
        print("fps (swiftshader)", round(fps,1))
        print("\n".join(logs[:40]))
        await b.close()
a=sys.argv; asyncio.run(main(int(a[1]) if len(a)>1 else 1280, int(a[2]) if len(a)>2 else 720, a[3] if len(a)>3 else "d"))

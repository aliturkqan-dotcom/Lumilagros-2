import sys, asyncio
from playwright.async_api import async_playwright
async def main(url,out,w,h):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
        pg=await b.new_page(viewport={"width":w,"height":h}); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(url); await pg.wait_for_function("window.__ready",timeout=120000); await pg.screenshot(path=out); print("\n".join(errs)); await b.close()
asyncio.run(main(sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])))

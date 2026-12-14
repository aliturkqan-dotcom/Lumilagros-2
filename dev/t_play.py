import asyncio, sys, time, json
from playwright.async_api import async_playwright
BASE="http://localhost:8787/index.html?db=http://localhost:8787&test=1&fast=1"
async def until(pg, js, t=240000):
    await pg.wait_for_function(js, timeout=t, polling=500)
async def main(w=1280,h=720,tag="p",frm=0):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist","--autoplay-policy=no-user-gesture-required"])
        ctx = await b.new_context(viewport={"width":w,"height":h})
        pg = await ctx.new_page()
        logs=[]
        pg.on("console", lambda m: logs.append(f"[{m.type}] {m.text}") if m.type in ("error","warning") and "GPU stall" not in m.text else None)
        pg.on("pageerror", lambda e: logs.append(f"[pageerror] {e}"))
        await pg.goto(BASE)
        if frm:
            parts=[1 if i<frm else 0 for i in range(5)]; sub=[(2 if i==1 else 1) if i<frm else 0 for i in range(5)]
            await pg.evaluate(f"localStorage.setItem('lumilagros_20_sinaq', JSON.stringify({{Tester:{{ch:3,parts:{parts},sub:{sub},pts:{frm*10},wrong:0,fin:0,finT:0,rt:Date.now(),g1:1,d3:0,log:[]}}}}))"); await pg.reload()
        await until(pg,"!document.getElementById('startbtn').disabled")
        await pg.click("#startbtn"); await pg.wait_for_timeout(500); await pg.click("#skip"); await pg.wait_for_timeout(800)
        await pg.fill("#nm","Tester"); await pg.click(".team[data-code='8a']"); await pg.click("#go")
        await until(pg,"window.__L2 && __L2.G.S && __L2.W.go")
        await pg.wait_for_timeout(1500)
        async def goto_stage(i):
            await pg.evaluate(f"(()=>{{const s=__L2.STG[{i}]; const off=[[0,1.5],[11.8,0],[0,1.6],[-1,.4],[-11.5,0]][{i}]; __L2.W.hero.position.set(s.cx+off[0],0,s.cz+off[1]);}})()"); await pg.wait_for_timeout(600)
        # walk forward a bit to see walk/run animation
        await pg.keyboard.down("w"); await pg.wait_for_timeout(2500); await pg.screenshot(path=f"/tmp/{tag}_walk.png"); await pg.keyboard.up("w")
        if frm>0: pass
        # ---- stage 1
        if frm<=0:
            await goto_stage(0); await pg.evaluate("__L2.openStage(0)"); await pg.wait_for_timeout(1500); await pg.screenshot(path=f"/tmp/{tag}_s1q.png")
            await pg.evaluate("""(()=>{const q=__L2.G.Qs.q; const k=q.o.findIndex(v=>v!==q.a); document.querySelector(`.key[data-k="${k}"]`).click();})()""")
            await pg.wait_for_timeout(600); print("s1 wrong msg:", await pg.inner_text("#qm"))
            await pg.evaluate("""(()=>{const q=__L2.G.Qs.q; const k=q.o.indexOf(q.a); document.querySelector(`.key[data-k="${k}"]`).click();})()""")
            await pg.wait_for_timeout(1200); await pg.screenshot(path=f"/tmp/{tag}_s1ok.png")
            await until(pg,"__L2.G.S.parts[0]===1"); print("part 1 ok, pts", await pg.evaluate("__L2.G.S.pts"))
            await pg.wait_for_timeout(1500); await pg.screenshot(path=f"/tmp/{tag}_s1done.png")
        # ---- stage 2
        if frm<=1:
            await goto_stage(1); await pg.evaluate("__L2.openStage(1)"); await pg.wait_for_timeout(1500); await pg.screenshot(path=f"/tmp/{tag}_s2q.png")
            await pg.evaluate("""(()=>{const Q=__L2.G.Qs; const k=Q.lens.indexOf(Q.q.x); document.querySelector(`.opt[data-k="${k}"]`).click();})()""")
            await pg.wait_for_timeout(2500); await pg.screenshot(path=f"/tmp/{tag}_s2anim.png")
            await until(pg,"__L2.G.S.sub[1]>=1 && !__L2.G.Qs && !__L2.W.auto"); 
            await pg.evaluate("__L2.dig2()"); await until(pg,"__L2.G.S.parts[1]===1"); print("part 2 ok, pts", await pg.evaluate("__L2.G.S.pts"))
            await pg.wait_for_timeout(1000); await pg.screenshot(path=f"/tmp/{tag}_s2done.png")
        # ---- stage 3
        if frm<=2:
            await goto_stage(2); await pg.evaluate("__L2.openStage(2)"); await pg.wait_for_timeout(1500)
            await pg.evaluate("""(()=>{const Q=__L2.G.Qs; const n=(Q.D/2-Q.phi)/5; for(let i=0;i<Math.abs(n);i++) document.getElementById(n>0?'m+':'m-').click(); document.getElementById('msend').click();})()""")
            await pg.wait_for_timeout(3000); await pg.screenshot(path=f"/tmp/{tag}_s3anim.png")
            await until(pg,"__L2.G.S.parts[2]===1"); print("part 3 ok, pts", await pg.evaluate("__L2.G.S.pts"))
        # ---- stage 4
        if frm<=3:
            await goto_stage(3); await pg.evaluate("__L2.openStage(3)"); await pg.wait_for_timeout(1500)
            await pg.evaluate("""(()=>{const q=__L2.G.Qs.q; const k=q.o.indexOf(q.T2); document.querySelector(`.opt[data-k="${k}"]`).click();})()""")
            await pg.wait_for_timeout(1500); await pg.screenshot(path=f"/tmp/{tag}_s4anim.png")
            await until(pg,"__L2.G.S.parts[3]===1"); print("part 4 ok, pts", await pg.evaluate("__L2.G.S.pts"))
        # ---- stage 5
        if frm<=4:
            await goto_stage(4); await pg.evaluate("__L2.openStage(4)"); await pg.wait_for_timeout(1500); await pg.screenshot(path=f"/tmp/{tag}_s5q.png")
            await pg.evaluate("""(()=>{const s=__L2.STG[4],q=s.q; s.gd=[0,1,2,3,4,5].map(()=>[0,0,0,0,0,0]); const v1=q.r1>q.r0?2:1; s.gd[q.r0][q.c1]=v1; s.gd[q.r1][q.c1]=v1; document.getElementById('gfire').click();})()""")
            await pg.wait_for_timeout(2500); await pg.screenshot(path=f"/tmp/{tag}_s5anim.png")
            await until(pg,"__L2.G.S.parts[4]===1"); print("part 5 ok, pts", await pg.evaluate("__L2.G.S.pts"))
        # ---- final in the tower
        await pg.wait_for_timeout(1500)
        await pg.evaluate("__L2.enterTower()"); await pg.wait_for_timeout(1500)
        for i in range(3): await pg.click("#fs"); await pg.wait_for_timeout(400)
        await pg.screenshot(path=f"/tmp/{tag}_tower.png")
        await pg.click('[data-d="60"]'); await pg.click('[data-d="-10"]'); print("clock:", await pg.inner_text("#disp")); await pg.click("#turn")
        await pg.wait_for_timeout(6000); await pg.screenshot(path=f"/tmp/{tag}_finale1.png")
        await pg.wait_for_timeout(5000); await pg.screenshot(path=f"/tmp/{tag}_finale2.png")
        await until(pg,"__L2.G.S.fin===1 && __L2.W.go"); print("FINAL ok, pts", await pg.evaluate("__L2.G.S.pts"))
        await pg.wait_for_timeout(2500); await pg.screenshot(path=f"/tmp/{tag}_after.png")
        print("saved:", await pg.evaluate("JSON.stringify(JSON.parse(localStorage.getItem('lumilagros_20_sinaq')).Tester.parts)"))
        print("\n".join(logs[:40]))
        await b.close()
a=sys.argv; asyncio.run(main(int(a[1]) if len(a)>1 else 1280, int(a[2]) if len(a)>2 else 720, a[3] if len(a)>3 else "p", int(a[4]) if len(a)>4 else 0))

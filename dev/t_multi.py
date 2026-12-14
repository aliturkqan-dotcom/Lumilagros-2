import asyncio, sys, json, urllib.request
from playwright.async_api import async_playwright
DB="http://localhost:8787"; G=f"{DB}/index.html?db={DB}&test=1&fast=1&q=low"
def patch(path, obj):
    r=urllib.request.Request(f"{DB}{path}.json", data=json.dumps(obj).encode(), method="PATCH"); urllib.request.urlopen(r).read()
async def until(pg, js, t=180000): await pg.wait_for_function(js, timeout=t, polling=500)
async def join(b, name, team, w=390, h=844, teacher=False):
    ctx = await b.new_context(viewport={"width":w,"height":h}, is_mobile=w<600, has_touch=w<600)
    pg = await ctx.new_page(); logs=[]
    pg.on("console", lambda m: logs.append(f"[{name}][{m.type}] {m.text}") if m.type=="error" else None); pg.on("pageerror", lambda e: logs.append(f"[{name}][pageerror] {e}"))
    await pg.goto(G + ("#muellim" if teacher else "")); await until(pg,"!document.getElementById('startbtn').disabled")
    await pg.click("#startbtn"); await pg.wait_for_timeout(400); await pg.click("#skip"); await pg.wait_for_timeout(600)
    if teacher:
        await pg.fill("#rc", team); await pg.click("#tgo"); await pg.fill("#tpin","WRONG"); await pg.click("#tgo"); await pg.wait_for_timeout(500); print("wrong pin msg:", await pg.inner_text("#tpinmsg")); await pg.wait_for_timeout(3200); await pg.fill("#tpin","52xs-fdzq-2n8l"); await pg.click("#tgo")
    else:
        await pg.fill("#nm", name); await pg.click(f".team[data-code='{team}']"); await pg.click("#go")
    await until(pg,"window.__L2 && __L2.W.go"); return pg, logs
async def main():
    # fake 8C players straight into the DB (as other devices would do)
    import time
    for i,(n,p,s,f) in enumerate([("Nərmin",3,28,0),("Elvin",5,48,1),("Səbinə",1,10,0)]):
        patch(f"/rooms/sinaq-8c/fake{i}", {"n":n,"c":i%4,"p":p,"s":s,"t":int(time.time()*1000),"f":f,"ft":0,"k":0,"x":5+i,"z":3,"a":0,"y":0,"ts":{".sv":"timestamp"}})
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
        ek_ctx = await b.new_context(viewport={"width":1920,"height":1080}); ek = await ek_ctx.new_page(); ek_logs=[]
        ek.on("console", lambda m: ek_logs.append(f"[ekran][{m.type}] {m.text}") if m.type=="error" else None); ek.on("pageerror", lambda e: ek_logs.append(f"[ekran][pageerror] {e}"))
        await ek.goto(f"{DB}/ekran.html?db={DB}&test=1"); await ek.wait_for_timeout(1500); await ek.screenshot(path="/tmp/m_ekran0.png")
        A, la = await join(b, "Aysel", "8a"); print("A joined")
        Bp, lb = await join(b, "Murad", "8a", 1280, 720); print("B joined")
        C, lc = await join(b, "Leyla", "8b"); print("C joined")
        T, lt = await join(b, "", "8a", 1280, 720, teacher=True); print("T joined")
        await A.wait_for_timeout(5000)
        print("rooms in DB:", list(json.loads(urllib.request.urlopen(f"{DB}/rooms.json").read()).keys())); print("A peers:", await A.evaluate("__L2.peers().length"), " B peers:", await Bp.evaluate("__L2.peers().length"), " T peers:", await T.evaluate("__L2.peers().length"))
        # Murad walks near Aysel so ghosts are visible
        await Bp.evaluate("__L2.W.hero.position.set(2,0,9)"); await A.evaluate("__L2.W.hero.position.set(0,0,12)"); await A.wait_for_timeout(4000)
        await A.screenshot(path="/tmp/m_A_ghost.png"); await Bp.screenshot(path="/tmp/m_B_ghost.png")
        # Aysel solves stage 1
        await A.evaluate("(()=>{const s=__L2.STG[0]; __L2.W.hero.position.set(s.cx,0,s.cz+1.5);})()"); await A.wait_for_timeout(500)
        await A.evaluate("__L2.openStage(0)"); await A.wait_for_timeout(1500); await A.screenshot(path="/tmp/m_A_q.png")
        await A.evaluate("""(()=>{const q=__L2.G.Qs.q; const k=q.o.indexOf(q.a); document.querySelector(`.key[data-k="${k}"]`).click();})()""")
        await until(A,"__L2.G.S.parts[0]===1"); print("A part1, pts", await A.evaluate("__L2.G.S.pts"))
        # Leyla (8B) solves stage 4
        await C.evaluate("(()=>{const s=__L2.STG[3]; __L2.W.hero.position.set(s.cx-1,0,s.cz+.4);})()"); await C.evaluate("__L2.openStage(3)"); await C.wait_for_timeout(800)
        await C.evaluate("""(()=>{const q=__L2.G.Qs.q; const k=q.o.indexOf(q.T2); document.querySelector(`.opt[data-k="${k}"]`).click();})()""")
        await until(C,"__L2.G.S.parts[3]===1"); print("C part4, pts", await C.evaluate("__L2.G.S.pts"))
        await T.wait_for_timeout(3500); await T.screenshot(path="/tmp/m_T_panel.png")
        print("teacher table rows:", await T.evaluate("document.querySelectorAll('#tb tbody tr').length"))
        await ek.wait_for_timeout(2500); await ek.screenshot(path="/tmp/m_ekran1.png")
        print("ekran 8a pts:", await ek.evaluate("Object.values(__EK.MEM.teams['8a'].players).map(p=>p.n+':'+p.s+':'+p.p).join(',')"), "| 8b:", await ek.evaluate("Object.values(__EK.MEM.teams['8b'].players).map(p=>p.n+':'+p.s).join(',')"), "| 8c:", await ek.evaluate("Object.values(__EK.MEM.teams['8c'].players).length"))
        # teacher: everybody waves
        await T.click("#tws"); await A.wait_for_timeout(3000); print("A waving:", await A.evaluate("(__L2.W.wv||0)>0"))
        # teacher: joint final
        await T.click("#tjf"); await A.wait_for_timeout(6000)
        print("A JF auto/jfb:", await A.evaluate("!!__L2.W.auto"), await A.evaluate("!document.getElementById('jfb').classList.contains('hide')"))
        await until(A,"!document.getElementById('jfb').classList.contains('hide')", 120000); await until(Bp,"!document.getElementById('jfb').classList.contains('hide')", 120000)
        await A.click("#jfb"); await Bp.click("#jfb"); print("lights sent")
        await ek.wait_for_timeout(2000); await ek.screenshot(path="/tmp/m_ekran2.png")
        await until(A,"!document.getElementById('cl').classList.contains('hide')", 180000); await A.screenshot(path="/tmp/m_A_result.png"); print("A results:", await A.inner_text("#clw"))
        # teacher kicks Murad
        await T.evaluate("document.getElementById('tb').querySelector('.kx') && 0"); 
        await T.click("#tka"); await T.click("#tka"); await until(Bp,"!document.getElementById('kick').classList.contains('hide')", 60000); print("B kicked: ok"); await Bp.screenshot(path="/tmp/m_B_kick.png")
        for L in (la,lb,lc,lt,ek_logs): print("\n".join(L[:10]))
        await b.close()
asyncio.run(main())

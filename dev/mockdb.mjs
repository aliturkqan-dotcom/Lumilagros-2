// Sınaq üçün saxta Firebase Realtime Database (REST + SSE) + statik fayl serveri.
// İstifadə: node dev/mockdb.mjs [port]  →  http://localhost:8787/index.html?db=http://localhost:8787
import http from "node:http"; import fs from "node:fs"; import path from "node:path"; import url from "node:url";
const ROOT = path.resolve(path.dirname(url.fileURLToPath(import.meta.url)), ".."); const PORT = +process.argv[2] || 8787;
let DATA = {}; const subs = new Set(); let keyN = 0;
const seg = p => p.split("/").filter(Boolean);
const get = p => seg(p).reduce((o, k) => (o && typeof o === "object" ? o[k] : undefined), DATA);
function set(p, v) { const s = seg(p); if (!s.length) { DATA = v || {}; return; } let o = DATA; for (let i = 0; i < s.length - 1; i++) { if (!o[s[i]] || typeof o[s[i]] !== "object") o[s[i]] = {}; o = o[s[i]]; } if (v === null || v === undefined) delete o[s[s.length - 1]]; else o[s[s.length - 1]] = v; }
const sv = v => { if (v && typeof v === "object") { if (v[".sv"] === "timestamp") return Date.now(); const o = Array.isArray(v) ? [] : {}; for (const k in v) o[k] = sv(v[k]); return o; } return v; };
function emit(changed, type, data) {
  for (const s of subs) {
    if (changed === s.p || changed.startsWith(s.p === "/" ? "/" : s.p + "/")) { const rel = "/" + seg(changed).slice(seg(s.p).length).join("/"); s.res.write(`event: ${type}\ndata: ${JSON.stringify({ path: rel, data })}\n\n`); }
    else if (s.p.startsWith(changed + "/") || changed === "/") { s.res.write(`event: put\ndata: ${JSON.stringify({ path: "/", data: get(s.p) ?? null })}\n\n`); }
  }
}
const MIME = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".mjs": "text/javascript", ".css": "text/css", ".woff": "font/woff", ".png": "image/png", ".json": "application/json", ".txt": "text/plain", ".glb": "model/gltf-binary", ".svg": "image/svg+xml" };
http.createServer((req, res) => {
  res.setHeader("Access-Control-Allow-Origin", "*"); res.setHeader("Access-Control-Allow-Methods", "GET,PUT,PATCH,POST,DELETE,OPTIONS"); res.setHeader("Access-Control-Allow-Headers", "*");
  if (req.method === "OPTIONS") { res.writeHead(204); return res.end(); }
  const u = new URL(req.url, "http://x"); let p = decodeURIComponent(u.pathname);
  if (p.endsWith(".json") && (p.startsWith("/rooms") || p.startsWith("/issues") || p === "/.json")) {
    p = p.slice(0, -5) || "/";
    if (req.method === "GET") { if ((req.headers.accept || "").includes("text/event-stream")) { res.writeHead(200, { "Content-Type": "text/event-stream", "Cache-Control": "no-cache", Connection: "keep-alive" }); const s = { p, res }; subs.add(s); res.write(`event: put\ndata: ${JSON.stringify({ path: "/", data: get(p) ?? null })}\n\n`); const ka = setInterval(() => res.write("event: keep-alive\ndata: null\n\n"), 15000); req.on("close", () => { subs.delete(s); clearInterval(ka); }); return; }
      res.writeHead(200, { "Content-Type": "application/json" }); return res.end(JSON.stringify(get(p) ?? null)); }
    let body = ""; req.on("data", c => body += c); req.on("end", () => { let v = null; try { v = body ? JSON.parse(body) : null; } catch (e) { res.writeHead(400); return res.end("bad json"); } v = sv(v);
      if (req.method === "PATCH") { for (const k in v) set(p + "/" + k, v[k]); emit(p, "patch", v); }
      else if (req.method === "PUT") { set(p, v); emit(p, "put", v); }
      else if (req.method === "DELETE") { set(p, null); emit(p, "put", null); v = null; }
      else if (req.method === "POST") { const k = "-M" + Date.now().toString(36) + (keyN++); set(p + "/" + k, v); emit(p + "/" + k, "put", v); res.writeHead(200, { "Content-Type": "application/json" }); return res.end(JSON.stringify({ name: k })); }
      res.writeHead(200, { "Content-Type": "application/json" }); res.end(JSON.stringify(v)); });
    return;
  }
  if (p === "/") p = "/index.html"; const f = path.join(ROOT, p); if (!f.startsWith(ROOT)) { res.writeHead(403); return res.end(); }
  fs.readFile(f, (e, d) => { if (e) { res.writeHead(404); return res.end("404"); } res.writeHead(200, { "Content-Type": MIME[path.extname(f)] || "application/octet-stream", "Cache-Control": "no-store" }); res.end(d); });
}).listen(PORT, () => console.log("mockdb on", PORT));

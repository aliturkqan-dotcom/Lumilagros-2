/* LUMİLAGROS 2.0 — final musiqisi: «Koroğlu» ruhunda qəhrəmanlıq marşı (6/8, şur ladı).
   Melodiya bu oyun üçün yazılıb; səslər Web Audio ilə sintez olunur, fayl lazım deyil.
   heroic(ctx, dest, t0) — t0 anından başlayıb təxminən 30 saniyə çalır, sonda səngiyir. */
const N2F = m => 440 * Math.pow(2, (m - 69) / 12);

export function heroic(ctx, dest, t0 = ctx.currentTime + .05, vol = 1) {
  const bus = ctx.createGain(); bus.gain.value = .9 * vol;
  const comp = ctx.createDynamicsCompressor(); comp.threshold.value = -14; comp.ratio.value = 3; comp.attack.value = .01; comp.release.value = .25;
  bus.connect(comp); comp.connect(dest);
  // zal reverbi
  const len = Math.floor(ctx.sampleRate * 2.6), ir = ctx.createBuffer(2, len, ctx.sampleRate);
  for (let c = 0; c < 2; c++) { const d = ir.getChannelData(c); let lp = 0; for (let i = 0; i < len; i++) { lp = lp * .55 + (Math.random() * 2 - 1) * .45; d[i] = lp * Math.pow(1 - i / len, 2.8); } }
  const conv = ctx.createConvolver(); conv.buffer = ir; const rv = ctx.createGain(); rv.gain.value = .32; conv.connect(rv); rv.connect(bus);
  const send = (node, wet) => { node.connect(bus); const s = ctx.createGain(); s.gain.value = wet; node.connect(s); s.connect(conv); };
  const noise = ctx.createBuffer(1, ctx.sampleRate, ctx.sampleRate); { const d = noise.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; }

  // mis nəfəs (truba/zurna arası): iki detuned mişar + açılan filtr
  function brass(m, t, dur, v = .16, bright = 1) {
    const f = N2F(m), g = ctx.createGain(), lp = ctx.createBiquadFilter(); lp.type = "lowpass"; lp.Q.value = 2;
    lp.frequency.setValueAtTime(f * 1.5, t); lp.frequency.linearRampToValueAtTime(f * (3.5 + 2.5 * bright), t + .07); lp.frequency.setTargetAtTime(f * 3, t + .12, .25);
    g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(v, t + .035); g.gain.setTargetAtTime(v * .7, t + .06, .12); g.gain.setTargetAtTime(.0001, t + dur * .92, .05);
    [-7, 6].forEach(dt => { const o = ctx.createOscillator(); o.type = "sawtooth"; o.frequency.value = f; o.detune.value = dt;
      if (dur > .5) { const lfo = ctx.createOscillator(), lg = ctx.createGain(); lfo.frequency.value = 5.2; lg.gain.setValueAtTime(0, t); lg.gain.linearRampToValueAtTime(f * .006, t + dur * .6); lfo.connect(lg); lg.connect(o.frequency); lfo.start(t); lfo.stop(t + dur + .3); }
      o.connect(lp); o.start(t); o.stop(t + dur + .3); });
    lp.connect(g); send(g, .3);
  }
  // simli (tar kimi) çəkmə
  function pluck(m, t, v = .1, dec = .5) {
    const f = N2F(m), g = ctx.createGain(), bp = ctx.createBiquadFilter(); bp.type = "bandpass"; bp.frequency.value = f * 2.2; bp.Q.value = .8;
    const o = ctx.createOscillator(); o.type = "sawtooth"; o.frequency.value = f; const o2 = ctx.createOscillator(); o2.type = "square"; o2.frequency.value = f * 2.003;
    const g2 = ctx.createGain(); g2.gain.value = .35; o2.connect(g2); g2.connect(bp); o.connect(bp); bp.connect(g);
    g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(v, t + .004); g.gain.exponentialRampToValueAtTime(.0001, t + dec);
    send(g, .25); o.start(t); o2.start(t); o.stop(t + dec + .05); o2.stop(t + dec + .05);
  }
  // simli fon (kamança/orkestr akkordu)
  function pad(ms, t, dur, v = .05) {
    const g = ctx.createGain(), lp = ctx.createBiquadFilter(); lp.type = "lowpass"; lp.frequency.value = 1800; lp.connect(g);
    g.gain.setValueAtTime(.0001, t); g.gain.linearRampToValueAtTime(v, t + .35); g.gain.setValueAtTime(v, t + dur - .3); g.gain.linearRampToValueAtTime(.0001, t + dur + .4);
    ms.forEach(m => [-9, 0, 9].forEach(dt => { const o = ctx.createOscillator(); o.type = "sawtooth"; o.frequency.value = N2F(m); o.detune.value = dt; o.connect(lp); o.start(t); o.stop(t + dur + .5); }));
    send(g, .45);
  }
  // nağara / təbil
  function drum(t, v = .5, low = 1) {
    const o = ctx.createOscillator(), g = ctx.createGain(); o.type = "sine"; o.frequency.setValueAtTime(low ? 120 : 210, t); o.frequency.exponentialRampToValueAtTime(low ? 52 : 110, t + .14);
    g.gain.setValueAtTime(v, t); g.gain.exponentialRampToValueAtTime(.0001, t + (low ? .4 : .18)); o.connect(g); send(g, .15); o.start(t); o.stop(t + .45);
    const n = ctx.createBufferSource(); n.buffer = noise; const nf = ctx.createBiquadFilter(); nf.type = "bandpass"; nf.frequency.value = low ? 900 : 2400; nf.Q.value = 1.2; const ng = ctx.createGain();
    ng.gain.setValueAtTime(v * (low ? .35 : .5), t); ng.gain.exponentialRampToValueAtTime(.0001, t + .07); n.connect(nf); nf.connect(ng); send(ng, .12); n.start(t); n.stop(t + .1);
  }
  function cymbal(t, v = .18, dec = 2.2) {
    const n = ctx.createBufferSource(); n.buffer = noise; n.loop = true; const hp = ctx.createBiquadFilter(); hp.type = "highpass"; hp.frequency.value = 5000; const g = ctx.createGain();
    g.gain.setValueAtTime(v, t); g.gain.exponentialRampToValueAtTime(.0001, t + dec); n.connect(hp); hp.connect(g); send(g, .4); n.start(t); n.stop(t + dec + .1);
  }
  function timpRoll(t, dur, m = 38) { for (let x = 0; x < dur; x += .055) drum(t + x, .08 + .3 * (x / dur), 1); }

  const E = .2, BAR = 6 * E; // səkkizlik = 0.2 s (6/8, ~100 zərbə/dəq)
  const D = 62; // re (D4) — şur ladının tonikası
  // [başlanğıc səkkizlik, uzunluq səkkizlik, nota (D-yə görə)]
  const theme = [
    [0, 2, 0], [2, 1, 7], [3, 2, 7], [5, 1, 8],
    [6, 3, 7], [9, 3, 12],
    [12, 2, 10], [14, 1, 8], [15, 2, 7], [17, 1, 5],
    [18, 6, 7],
    [24, 2, 0], [26, 1, 7], [27, 2, 7], [29, 1, 8],
    [30, 3, 10], [33, 3, 15],
    [36, 2, 13], [38, 1, 12], [39, 2, 10], [41, 1, 8],
    [42, 3, 7], [45, 1, 5], [46, 1, 3], [47, 1, 2],
  ];
  const cadence = [[0, 2, 5], [2, 1, 3], [3, 2, 2], [5, 1, 0], [6, 6, 0]];
  const chords = [[0, 7, 12], [0, 7, 12], [-2, 5, 10], [-5, 2, 7], [0, 7, 12], [-4, 3, 8], [-2, 5, 10], [-5, 2, 7]];

  let t = t0;
  // 1) Giriş: nağara çapar (at ayağı), bas sim
  for (let b = 0; b < 2; b++) { const s = t + b * BAR; [0, 2, 3, 5].forEach((e, k) => drum(s + e * E, k === 0 ? .55 : .3, k !== 3)); pluck(D - 24, s, .14, 1.1); pluck(D - 12, s + 3 * E, .1, .6); }
  brass(D - 12, t + BAR * 1.5, BAR * .5, .1, .4);
  t += BAR * 2;

  // 2) Tema iki dəfə: əvvəl tək truba, sonra oktavalı və tam orkestr
  for (let pass = 0; pass < 2; pass++) {
    const s0 = t;
    theme.forEach(([st, ln, n]) => { brass(D + n, s0 + st * E, ln * E, pass ? .15 : .14, pass ? 1.3 : 1); if (pass) brass(D + n - 12, s0 + st * E, ln * E, .09, .6); });
    for (let b = 0; b < 8; b++) {
      const s = s0 + b * BAR, ch = chords[b];
      [0, 2, 3, 5].forEach((e, k) => drum(s + e * E, k === 0 ? .5 : .26, k !== 3));
      pluck(D - 24 + ch[0], s, .13, .9); pluck(D - 12 + ch[0], s + 3 * E, .08, .5);
      for (let e = 0; e < 6; e++) pluck(D + ch[(e % 3)], s + e * E, pass ? .05 : .035, .25); // tar arpejio
      if (pass) pad(ch.map(x => D - 12 + x), s, BAR, .028);
    }
    if (pass) cymbal(s0, .14);
    t += BAR * 8;
  }

  // 3) Kulminasiya: yüksək re, timpan gurultusu, son akkord
  timpRoll(t - BAR, BAR);
  cadence.forEach(([st, ln, n]) => { brass(D + 12 + n, t + st * E, ln * E, .16, 1.5); brass(D + n, t + st * E, ln * E, .1, .8); });
  [0, 3].forEach(e => drum(t + e * E, .55));
  t += BAR;
  const fin = t;
  [D - 24, D - 12, D - 5, D, D + 7, D + 12].forEach((m, k) => brass(m, fin, 3.2, k < 2 ? .1 : .09, 1.2));
  pad([D - 12, D - 5, D, D + 3, D + 7], fin, 3.4, .045); cymbal(fin, .22, 3.5); drum(fin, .7); drum(fin + .4, .4); drum(fin + .6, .5);
  bus.gain.setValueAtTime(.9 * vol, fin + 2.6); bus.gain.linearRampToValueAtTime(.0001, fin + 5.5);
  return { end: fin + 5.5, stop: (at = ctx.currentTime) => { bus.gain.cancelScheduledValues(at); bus.gain.setTargetAtTime(.0001, at, .4); } };
}

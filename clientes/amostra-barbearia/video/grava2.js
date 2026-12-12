const { chromium } = require('playwright');
(async () => {
  const dir = process.argv[2], url = process.argv[3];
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true,
    recordVideo: { dir, size: { width: 780, height: 1688 } } });
  const p = await ctx.newPage();
  await p.goto(url, { waitUntil: 'networkidle' });
  await p.evaluate(() => {
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), ns = [];
    while (w.nextNode()) ns.push(w.currentNode);
    ns.forEach(n => {
      let t = n.nodeValue; if (!/TODO/.test(t)) return;
      t = t.replace(/Rua TODO, 000 · Bairro TODO/g, 'Rua das Palmeiras, 120 · Centro').replace(/TODO\s*·\s*/g, '').replace(/\bTODO\b/g, '').trim();
      if (!t) { const e = n.parentElement; if (e) e.style.display = 'none'; } else n.nodeValue = t;
    });
  });
  const W = ms => p.waitForTimeout(ms);
  const vai = async (sel, dur, off = -60) => {
    await p.evaluate(([s, d, o]) => window.lenis ? lenis.scrollTo(s, { duration: d, offset: o, easing: t => 1 - Math.pow(1 - t, 3) }) : document.querySelector(s).scrollIntoView({ behavior: 'smooth' }), [sel, dur, off]);
    await W(dur * 1000 + 150);
  };
  const desce = async (px, dur) => {
    await p.evaluate(([y, d]) => window.lenis ? lenis.scrollTo(window.scrollY + y, { duration: d, easing: t => t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2 }) : scrollBy(0, y), [px, dur]);
    await W(dur * 1000 + 120);
  };
  const tap = async e => { try { await e.tap(); } catch (_) { await e.click().catch(() => {}); } };
  await W(5200);
  await desce(420, 2.2); await W(400);
  await vai('#tabela', 1.6); await W(900); await desce(700, 3.2); await W(400);
  await vai('#monte', 1.6); await W(700);
  await desce(330, 1.0); await W(300);
  const caps = await p.$$('#capServ .capsula');
  for (const i of [1, 0]) if (caps[i]) { await tap(caps[i]); await W(800); }
  const dias = await p.$$('#capDia .capsula'); if (dias[1]) { await tap(dias[1]); await W(700); }
  const per = await p.$$('#capPer .capsula'); if (per[1]) { await tap(per[1]); await W(700); }
  await vai('.recibo', 1.0, -200); await W(1400);
  await vai('#ritual', 1.6); await W(600);
  for (let i = 0; i < 5; i++) { await desce(520, 1.4); await W(250); }
  await vai('#cortes', 1.4); await W(600); await desce(700, 2.4); await W(300);
  await vai('#barbeiro', 1.4); await W(900); await desce(500, 1.8);
  await vai('#avaliacoes', 1.4); await W(1300);
  await vai('#onde', 1.4); await W(1200);
  await p.evaluate(() => window.lenis ? lenis.scrollTo(document.body.scrollHeight, { duration: 2 }) : scrollTo(0, 1e6));
  await W(2800);
  await ctx.close(); await b.close();
})();

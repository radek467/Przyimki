// verify.js: headless Chrome checks of the trainer (BUILD_PLAN §11).
// Usage: node verify.js [file.html] [lessons=3] [--shots] [--stub]   (default file: ../kurs-przyimki.html, or kurs-stub.html with --stub)
const { launch } = require('./cdp.js');
const path = require('path');
const args = process.argv.slice(2);
const fileArg = args.find(a => a.endsWith('.html'));
const FILE = 'file:///' + path.resolve(__dirname, fileArg || (args.includes('--stub') ? 'kurs-stub.html' : '../kurs-przyimki.html')).replace(/\\/g, '/');
const N = parseInt(args.find(a => /^\d+$/.test(a)) || '3', 10);
const SHOTS = args.includes('--shots');
const results = [];
function check(name, ok, info) { results.push({ name, ok: !!ok, info: info || '' }); console.log((ok ? 'PASS ' : 'FAIL ') + name + (info ? ' : ' + info : '')); }

// one UI step inside the page; answers correctly ~85% of the time using the data
const STEP = `(() => {
  const A = window.__app; if (!A) return 'noapp'; const q = s => document.querySelector(s); const S = A.S, X = A.X;
  if (q('.sum')) return 'summary';
  if (!S.ses) { const g = q('#go'); if (g && !g.disabled) { g.click(); return 'start'; } return 'idle'; }
  const ses = S.ses; const c = ses.cards[ses.pos];
  if (!c) return 'wait';
  if (q('#go')) { q('#go').click(); return 'resume'; }
  const nx = q('#nx'); const fbEl = q('#fb .fb');
  if (c.t !== 'item') {
    if (c.t === 'ind') { const ob = q('.opts button:not([disabled])'); if (ob) { ob.click(); return 'ind-opt'; } if (nx) { nx.click(); return 'ind-next'; } return 'stuck:ind'; }
    if (nx) { nx.click(); return 'card:' + c.t; } return 'stuck:' + c.t;
  }
  if (fbEl) { if (nx) { nx.click(); return 'next'; } const i0 = q('#in0'); if (i0 && q('#ck')) { i0.value = X.items[c.id].answer; q('#ck').click(); return 'hint-retry'; } return 'stuck:fb'; }
  const it = X.items[c.id]; const wrong = Math.random() < 0.15;
  const optText = b => b.textContent.replace(/^\\d+/, '');
  if (it.type === 'SF') {
    if (wrong) { if (it.ok) { q('#sfer').click(); q('#in0').value = 'xx'; q('#ck').click(); } else { q('#sfok').click(); } return 'sf-wrong'; }
    if (it.ok) { q('#sfok').click(); return 'sf'; }
    q('#sfer').click(); q('#in0').value = it.answer; q('#ck').click(); return 'sf-fix';
  }
  if (it.options) { const bs = [...document.querySelectorAll('.opts button')]; const b = (!wrong && bs.find(b => optText(b) === it.answer)) || bs.find(b => optText(b) !== it.answer); b.click(); return 'opt:' + it.type; }
  if (it.type === 'CT') { const p = it.answer.split('|').map(s => s.trim()); q('#in0').value = wrong ? 'zz' : p[0]; q('#in1').value = wrong ? 'zz' : p[1]; q('#ck').click(); return 'ct'; }
  const inp = q('#in0'); if (inp) { inp.value = wrong ? 'zz' : it.answer; q('#ck').click(); return 'typed:' + it.type; }
  return 'stuck:item';
})()`;

(async () => {
  const b = await launch({ width: 1100, height: 900 });
  try {
    await b.goto(FILE); await b.sleep(800);
    check('page loads', /Przyimki/.test(await b.eval('document.title')));
    check('engine present', await b.eval('!!(window.__app && window.__app.X && window.K)'));
    check('home renders with start button', await b.eval('!!document.querySelector("#go")'));
    let steps = 0, stuck = 0, lessons = 0; const seen = {};
    while (lessons < N && steps < 8000) {
      const r = await b.eval(STEP); steps++;
      const k = String(r).split(':')[0]; seen[k] = (seen[k] || 0) + 1;
      if (String(r).startsWith('stuck')) { stuck++; if (stuck > 4) { check('lesson runner not stuck', false, r); break; } await b.sleep(80); } else stuck = 0;
      if (r === 'summary') {
        lessons++;
        if (SHOTS) await b.shot(path.join(__dirname, 'shots', 'summary' + lessons + '.png'), true);
        const before = await b.eval('JSON.stringify([window.__app.S.done.length, Object.keys(window.__app.S.t).length])');
        await b.goto(FILE); await b.sleep(500);
        const after = await b.eval('JSON.stringify([window.__app.S.done.length, Object.keys(window.__app.S.t).length])');
        check('progress survives reload after lesson ' + lessons, before === after, before + ' vs ' + after);
        await b.eval('window.__today = window.K.dayStr(window.K.dayNum(window.__today || window.K.dayStr(window.K.todayLocal())) + 1); window.__app.setView("home")');
        if (lessons === 1) {
          await b.eval('document.querySelector("#go").click()');
          for (let i = 0; i < 12; i++) await b.eval(STEP);
          const pos = await b.eval('window.__app.S.ses.pos'); await b.goto(FILE); await b.sleep(500);
          const pos2 = await b.eval('window.__app.S.ses ? window.__app.S.ses.pos : -1');
          check('lesson in progress resumes at the same card after reload', pos === pos2, pos + ' vs ' + pos2);
          await b.eval('window.__app.setView("home")');
        }
      }
    }
    check('ran ' + N + ' lessons without getting stuck', lessons >= N, JSON.stringify(seen));
    const errs = b.events.filter(e => (e.method === 'Runtime.exceptionThrown') || (e.method === 'Log.entryAdded' && e.params.entry.level === 'error' && !/favicon/.test(e.params.entry.text || '')));
    check('no console errors', !errs.length, errs.slice(0, 2).map(e => JSON.stringify(e.params).slice(0, 300)).join(' | '));
    for (const v of ['lekcje', 'bledy', 'postep', 'pisanie', 'dane']) {
      const ok = await b.eval(`(() => { try { window.__app.setView('${v}'); return document.querySelector('#app').innerText.length > 20; } catch (e) { return String(e); } })()`);
      check('view ' + v + ' renders', ok === true, ok === true ? '' : ok);
    }
    check('export format round-trips', await b.eval(`(() => { const o = JSON.parse(JSON.stringify(window.__app.S)); return o.v1 === 1 && !!o.t && o.done.length === window.__app.S.done.length; })()`));
    await b.width(390, 800); await b.eval('window.__app.setView("home")'); await b.sleep(200);
    check('no horizontal scroll at 390 px (home)', await b.eval('document.documentElement.scrollWidth <= window.innerWidth + 1'));
    if (SHOTS) await b.shot(path.join(__dirname, 'shots', 'home390.png'));
    await b.eval('document.querySelector("#go") && document.querySelector("#go").click()'); await b.sleep(200);
    for (let i = 0; i < 8; i++) await b.eval(STEP);
    check('no horizontal scroll at 390 px (lesson)', await b.eval('document.documentElement.scrollWidth <= window.innerWidth + 1'));
    if (SHOTS) await b.shot(path.join(__dirname, 'shots', 'lesson390.png'), true);
  } catch (e) { check('verify script ran', false, e.message); }
  finally { b.close(); }
  const bad = results.filter(r => !r.ok).length; console.log(bad ? bad + ' FAILED' : 'ALL PASS'); process.exit(bad ? 1 : 0);
})();

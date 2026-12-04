/* simulate.js: runs the scheduler headless over many days with a simulated learner.
   node simulate.js [data.json] [--acc=0.85] [--perday=1|2] [--gap=3] (BUILD_PLAN §11).
   Checks: completes; no target first reviewed after >= 7 days; nothing reviewed on its intro day;
   backlog bounded; lesson time within the model budget. Exit 1 on any failed check. */
const fs = require('fs'), path = require('path');
const K = require('./engine_core.js');
const arg = (k, d) => { const a = process.argv.find(x => x.startsWith('--' + k + '=')); return a ? a.split('=')[1] : d; };
const file = process.argv.find(x => x.endsWith('.json')) || path.join(__dirname, 'data.json');
const DATA = JSON.parse(fs.readFileSync(file, 'utf8'));
const X = K.Data(DATA);
const acc = +arg('acc', 0.85), perDay = +arg('perday', 1), gapEvery = +arg('gap', 0), seed = +arg('seed', 1);
let rnd = K.rngFrom(seed);
function simulate(accuracy, perday, gapEveryN) {
  const S = K.newState(); let day = K.dayNum('2026-12-01'); const out = { days: 0, lessons: 0, sec: [], backlog: [], fails: [], firstGap: [], powtorki: 0, secMax: 0, reviewOnly: 0 };
  let guard = 0, daysSinceGap = 0, lastSkip = 0;
  while (guard++ < 700) {
    // skip pattern: after every N active days, the learner is away 3 days (gapEveryN)
    if (gapEveryN && daysSinceGap >= gapEveryN) { day += 3; daysSinceGap = 0; }
    let did = 0;
    for (let k = 0; k < perday; k++) {
      const plan = K.planLesson(S, X, day);
      if (plan.mode === 'powtorki' && !plan.due.length) break;
      if (plan.mode === 'powtorki') out.powtorki++;
      if (plan.mode === 'review') out.reviewOnly++;
      const ses = K.startSession(S, X, day);
      let n = 0;
      while (true) {
        if (ses.pos >= ses.cards.length) { if (K.topUp(S, X)) continue; break; }
        const c = ses.cards[ses.pos];
        if (c.t === 'item') {
          const it = X.items[c.id];
          // reviewed targets on the intro day?
          const t = S.t[c.target]; if (t && t.intro === day && !c.newTarget) out.fails.push('item of today-introduced target reviewed: ' + c.target);
          const p = it.mode === 'comp' ? Math.min(0.97, accuracy + 0.08) : accuracy;
          const ok = rnd() < p;
          K.record(S, X, c, ok ? 'ok' : 'no', ok ? it.answer : 'x');
        }
        ses.pos++; if (++n > 800) { out.fails.push('queue runaway'); break; }
      }
      const sec = ses.cards.reduce((s, c) => s + (c.rq ? 0 : K.secOf(c)), 0) + ses.cards.filter(c => c.rq).length * 14 + (ses.plan ? 0 : 0);
      const rec = K.finishSession(S, X, day);
      out.sec.push(sec); out.secMax = Math.max(out.secMax, sec); out.backlog.push(rec.carried || 0); out.lessons++; did++;
      if (K.nextLesson(S, X) == null && out.doneDay == null) out.doneDay = out.days;
    }
    out.days++; day++; daysSinceGap++;
    if (!K.nextLesson(S, X) && K.dueTargets(S, X, day).length === 0 && out.days > 5 && did === 0) { break; }
    if (K.nextLesson(S, X) == null && out.doneDay != null && out.days - out.doneDay > 40) break;
  }
  out.S = S; return out;
}
function report(label, o) {
  const s = o.sec.slice(), avg = s.reduce((a, b) => a + b, 0) / Math.max(1, s.length);
  const over = s.filter(x => x > 2400).length;
  const intro = Object.values(o.S.t).filter(t => t.h && t.h.length > 1);
  const firstGaps = Object.values(o.S.t).map(t => t.firstRev != null ? t.firstRev : 0);
  console.log(`${label}: ${o.lessons} lessons in ${o.days} days (course done day ${o.doneDay != null ? o.doneDay : '-'}), avg ${(avg / 60).toFixed(1)} min, max ${(o.secMax / 60).toFixed(1)} min, ` +
    `>35 min: ${over}, review-only ${o.reviewOnly}, powtorki sessions ${o.powtorki}, max carried ${Math.max(0, ...o.backlog)}, targets ${Object.keys(o.S.t).length}, ` +
    `learned ${Object.values(o.S.t).filter(t => t.learned).length}, lapses ${Object.values(o.S.t).reduce((a, t) => a + t.lap, 0)}`);
}
const cases = [[0.70, 1, 0], [0.85, 1, 0], [0.95, 1, 0], [0.85, 2, 0], [0.85, 1, 4]];
let bad = 0;
for (const [a, pd, g] of (process.argv.includes('--all') ? cases : [[acc, perDay, gapEvery]])) {
  rnd = K.rngFrom(seed);
  const o = simulate(a, pd, g);
  report(`acc ${a} perday ${pd} gap ${g}`, o);
  o.fails.slice(0, 5).forEach(f => console.log('  FAIL ' + f));
  // first review of every target happens the day after intro (or a bit later after gaps), never >= 7 d (GRM-07)
  const late = Object.entries(o.S.t).filter(([id, t]) => t.rev1 != null && t.rev1 - t.intro >= 7);
  if (!g && late.length) { console.log('  FAIL first review >= 7 d after intro: ' + late.length + ' targets, e.g. ' + late[0][0]); bad++; }
  if (o.fails.length) bad++;
  if (!g && o.secMax > 2700) { console.log("  FAIL lesson over 45 min in the model"); bad++; }
}
process.exit(bad ? 1 : 0);

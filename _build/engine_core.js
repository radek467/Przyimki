/* engine_core.js: scheduler, lesson builder and grading for the prepositions course. No DOM.
   Used by the HTML trainer and by simulate.js. Rule IDs in comments refer to Science/ (BUILD_PLAN §7).
   Every engineering value ("eng", no evidence-based number) lives in CFG. */
(function (root) {
'use strict';

const CFG = {
  // time model (eng): the lesson fits a time budget; feedback is never trimmed, review is (CORE-06, P-SCH-03)
  budgetSec: 1800,                 // 30 min a day for this course (D2)
  reviewMinSec: 420, reviewMaxSec: 960,
  powtorkiSec: 600,                // maintenance mode after the last lesson (D16)
  sec: { IC: 25, SI: 14, GF: 14, TF: 20, MC: 11, CT: 24, PS: 34, SF: 20, PI: 12, PC: 16, PF: 30, FX: 26, TR: 34,
         rule: 35, ind: 70, explain: 100, writing: 480, drip: 0, cp: 0 },
  // ladder: successes -> gap in calendar days before the next retrieval. Offsets from intro: 1, 4, 7, 14, 30, 60,
  // then 120, 240 (D16). First relearning next day (CORE-18, P-SCH-13); early gaps ~3 d, then 7 d (GRM-07, P-SCH-18).
  gaps: [1, 3, 3, 7, 16, 30, 60, 120],
  gapsN: [1, 2, 2, 3, 7, 16, 30, 60, 120],   // non-congruent lexical pairs: one extra step at +2 d (PHR-08)
  gapsW: [1, 2, 3, 4, 7, 14, 30, 60, 120],   // targets with 3+ lapses: tighter (P-SCH-20/21)
  graduate: 6,                     // successes needed to count as "ustabilizowane" (>=3 delayed sessions: P-SCH-05)
  lapseLeech: 3,
  blockedPerCase: 2, mixedPerCase: 1.3, criterionPerCase: 1,   // eng
  lexLags: [5, 11, 22],            // trials between retrievals of a new target (P-SCH-06, inference)
  requeue: 5,                      // errors come back after 5 cards (CORE-09)
  maxRequeue: 2,
  mcShareMax: 0.35,                // production >= recognition (GRM-04)
  timedUnlockRung: 3,
  dueCap: 140, secPerReview: 19,   // average of a review card incl. feedback (eng, from the type weights)
};

/* ---------------- utilities ---------------- */
function rngFrom(seed) { let a = seed >>> 0; return function () { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function shuffle(arr, rnd) { const a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
function stripAcc(s) { return s.normalize('NFD').replace(/[̀-ͯ]/g, ''); }
function normIt(s) {
  s = String(s || '').toLowerCase().replace(/[’‘`´]/g, "'").replace(/[«»"“”„]/g, '').replace(/…/g, '...');
  s = s.replace(/\s+/g, ' ').trim().replace(/\s*'\s*/g, "'").replace(/\s+([,;:!?.])/g, '$1').replace(/,/g, '');
  s = s.replace(/[.!?;:]+$/g, '').trim().replace(/\s+/g, ' ');
  return s;
}
const NONE_WORDS = ['ø', '-', '0', 'nic', 'brak', '∅', '—', '–'];
function isNone(s) { return NONE_WORDS.includes(String(s || '').trim().toLowerCase()); }
function canon(s) { return isNone(s) ? 'ø' : normIt(s); }
/* Grade Italian input. No typo tolerance: one letter separates prepositions (da/di, a/e).
   Missing accents are accepted but reported (profile: accents marked separately). */
function gradeIt(given, answers) {
  const g = canon(given); if (!g) return { r: 'no' };
  for (const a of answers) if (canon(a) === g) return { r: 'ok', match: a };
  const gs = stripAcc(g);
  for (const a of answers) if (stripAcc(canon(a)) === gs) return { r: 'accent', match: a };
  return { r: 'no' };
}
function diffSpan(given, correct) {
  const a = String(given || ''), b = String(correct || '');
  let i = 0; while (i < a.length && i < b.length && a[i].toLowerCase() === b[i].toLowerCase()) i++;
  let j = 0; while (j < a.length - i && j < b.length - i && a[a.length - 1 - j].toLowerCase() === b[b.length - 1 - j].toLowerCase()) j++;
  return [a.slice(0, i), a.slice(i, a.length - j), a.slice(a.length - j)];
}
/* day numbers: whole local calendar days (D7) */
function dayNum(d) { if (typeof d === 'number') return d; const p = String(d).split('-').map(Number); return Math.round(Date.UTC(p[0], p[1] - 1, p[2]) / 86400000); }
function dayStr(n) { return new Date(n * 86400000).toISOString().slice(0, 10); }
function todayLocal() { const d = new Date(); return dayNum(d.getFullYear() + '-' + (d.getMonth() + 1) + '-' + d.getDate()); }

/* ---------------- state ---------------- */
function newState() {
  return { v: 1, t: {},          // targets: id -> {k, lesson, intro, due, last, rung, lap, okLate, prodOk, recOk, learned, h}
    lessons: {},                 // lesson id -> {date, cards, first, errors, mode}
    done: [],                    // finished lesson ids in order
    use: {},                     // item id -> day last used
    variants: {},                // item id -> [accepted answers]
    errors: [],                  // [{day, item, target, given, answer}]  (last 400)
    writing: {},                 // task id -> {date, categories, rewrite, claude, text}
    tests: {},                   // test id -> {date, n, ok, byTarget}
    ses: null, today: 0, todayCount: 0, settings: { theme: 'auto' }, v1: 1 };
}

/* ---------------- data access ---------------- */
function Data(D) {
  const parts = D.parts, ix = {}; parts.forEach((p, i) => ix[p.id] = i);
  const items = {}, byTarget = {}, lessonOf = {};
  const add = (it, lesson) => { it.lesson = lesson; items[it.id] = it; (byTarget[it.target] = byTarget[it.target] || []).push(it); };
  Object.keys(D.items || {}).forEach(L => D.items[L].forEach(it => add(it, L)));
  Object.keys(D.drip || {}).forEach(pid => D.drip[pid].forEach(it => add(it, D.dripLesson[pid])));
  const tg = D.targets || {};
  Object.keys(tg).forEach(t => { lessonOf[t] = tg[t].lesson; });
  return { D, parts, ix, items, byTarget, targets: tg, lessonOf, tests: D.tests || {}, writing: D.writing || {} };
}
function partOf(X, id) { return X.parts[X.ix[id]]; }
function isLex(X, tid) { return (X.targets[tid] || {}).k === 'pair'; }
function itemsOf(X, tid, types, S, opts) {
  opts = opts || {};
  return (X.byTarget[tid] || []).filter(it => (!types || types.includes(it.type)) && unlocked(S, X, it));
}
/* unlock rules: "ic" after the intro card (PHR-04); "learned" after a delayed correct production recall (P-SCH-22) */
function unlocked(S, X, it) {
  if (!it.unlock) return true;
  const t = S.t[it.target];
  if (it.unlock === 'ic') return !!t || !!(INTRO && INTRO.has(it.target));
  if (it.unlock === 'learned') return !!(t && t.learned);
  return true;
}

let INTRO = null;   // targets whose intro card is part of the lesson being built (PHR-04)
/* ---------------- targets and ladder ---------------- */
function gapsFor(X, t, tid) {
  if (t.lap >= CFG.lapseLeech) return CFG.gapsW;
  const info = X.targets[tid] || {};
  if (info.k === 'pair' && (info.congruent === 'n' || info.congruent === 'p') && info.congruent !== 'y') return CFG.gapsN;
  return CFG.gaps;
}
function targetLabel(t) {   // state label for the user (never from self-rating: CORE-17)
  if (!t) return 'nowe';
  if (t.okLate >= CFG.graduate) return 'utrwalone';
  if (t.learned) return 'nauczone';
  return 'w nauce';
}
function dueTargets(S, X, today) {
  const out = [];
  for (const id in S.t) { const t = S.t[id]; if (t.due <= today && t.last !== today) out.push(id); }
  const ratio = id => { const t = S.t[id]; const g = gapsFor(X, t, id); const ivl = g[Math.min(t.okLate, g.length - 1)]; return (today - t.due + 1) / Math.max(1, ivl); };
  return out.sort((a, b) => ratio(b) - ratio(a));
}

/* ---------------- card helpers ---------------- */
function secOf(c) {
  if (c.t === 'item') return CFG.sec[c.type] || 15;
  if (c.t === 'ic') return CFG.sec.IC;
  return CFG.sec[c.t] || 20;
}
function cardItem(it, extra) { return Object.assign({ t: 'item', id: it.id, type: it.type, target: it.target, key: 'i:' + it.id }, extra || {}); }
function cardIC(it, extra) { return Object.assign({ t: 'ic', id: it.id, target: it.target, type: 'IC', key: 'ic:' + it.id }, extra || {}); }

function pickItems(S, X, tid, n, types, rnd, today, exclude, prefer) {
  let pool = itemsOf(X, tid, types, S).filter(it => it.type !== 'IC' && !(exclude && exclude.has(it.id)));
  if (!pool.length) return [];
  pool = shuffle(pool, rnd).sort((a, b) => (S.use[a.id] || 0) - (S.use[b.id] || 0));
  if (prefer) { const pf = pool.filter(prefer); if (pf.length) pool = pf.concat(pool.filter(x => !pf.includes(x))); }
  return pool.slice(0, n);
}
const PROD = ['GF', 'TF', 'PS', 'CT', 'SF', 'PC', 'PF', 'FX', 'TR'];
const COMPT = ['SI', 'MC', 'PI'];
const REVIEW_TYPES_RULE = ['GF', 'TF', 'PS', 'CT', 'SF', 'MC'];
const REVIEW_TYPES_LEX = ['PC', 'GF', 'PF', 'FX'];

/* A review card for one due target: one production item, light types preferred (a delayed success needs production:
   P-SCH-22, ANTI-10). A miss is re-queued by record() until correct (CORE-03: relearn to 1 correct). */
const REV_W = { GF: 4, PC: 4, TF: 3, SF: 2, CT: 1.5, PS: 1, PF: 1, FX: 1.5, MC: 0.7, TR: 0 };
function reviewCards(S, X, tid, rnd, today, used) {
  const t = S.t[tid]; const lex = isLex(X, tid);
  const types = lex ? REVIEW_TYPES_LEX : REVIEW_TYPES_RULE;
  let pool = pickItems(S, X, tid, 99, types, rnd, today, used, null).filter(i => i.mode === 'prod');
  if (!pool.length) pool = pickItems(S, X, tid, 99, null, rnd, today, used, null);
  if (!pool.length) return [];
  // least-recently-used first, but weighted toward cheap types; MC only when no production item is left
  const fresh = pool.filter(i => !S.use[i.id]); const base = fresh.length ? fresh : pool.slice(0, Math.max(2, Math.ceil(pool.length / 2)));
  let tot = 0; const w = base.map(i => { const x = REV_W[i.type] != null ? REV_W[i.type] : 1; tot += x; return x; });
  let r = rnd() * tot, pick = base[0]; for (let k = 0; k < base.length; k++) { r -= w[k]; if (r <= 0) { pick = base[k]; break; } }
  used.add(pick.id);
  return [cardItem(pick, { phase: 'rev', block: 'Powtórki' })];
}

function spread(list, keyf) {   // never two cards of one target in a row (CORE-04)
  const a = list.slice();
  for (let i = 1; i < a.length; i++) if (keyf(a[i]) === keyf(a[i - 1])) {
    let j = i + 1; while (j < a.length && keyf(a[j]) === keyf(a[i - 1])) j++;
    if (j < a.length) { const x = a[i]; a[i] = a[j]; a[j] = x; }
  }
  return a;
}

/* ---------------- lesson planning ---------------- */
function nextLesson(S, X) { for (const p of X.parts) if (!S.done.includes(p.id)) return p; return null; }
function newCostEstimate(X, p) {
  if (!p) return 0;
  const fl = p.flags || [];
  let c = CFG.sec.rule + CFG.sec.explain;
  if (fl.includes('ind')) c += CFG.sec.ind;
  if (p.kind === 'test') return 0;
  const nCases = p.cases.length, nPairs = p.pairs.length;
  c += nCases * (CFG.blockedPerCase + CFG.mixedPerCase + CFG.criterionPerCase) * 15;
  c += nPairs * (CFG.sec.IC + CFG.sec.PI + CFG.sec.PC + 2 * CFG.sec.GF + CFG.sec.PF);
  if (p.drip) c += CFG.sec.IC + CFG.sec.PI + CFG.sec.PC + CFG.sec.GF + CFG.sec.PF;
  if (fl.includes('W')) c += CFG.sec.writing;
  return c;
}

function planLesson(S, X, today) {
  const p = nextLesson(S, X);
  const sameDay = S.today === today ? S.todayCount : 0;
  const seed = (dayNum(today) * 7919 + sameDay * 104729 + S.done.length * 31 + 17);
  const rnd = rngFrom(seed);
  const due = dueTargets(S, X, today);
  const dueSec = due.length * CFG.secPerReview;
  let mode = p ? 'new' : 'powtorki';
  const newSec = newCostEstimate(X, p);
  let revBudget;
  if (mode === 'powtorki') revBudget = CFG.powtorkiSec;
  else revBudget = Math.max(CFG.reviewMinSec, Math.min(CFG.reviewMaxSec, CFG.budgetSec - newSec));
  // protective rule: backlog above two lessons' share -> review-only lesson, no new topic (§6, O6)
  if (mode === 'new' && dueSec > 2.2 * CFG.reviewMaxSec && p && p.kind !== 'test') { mode = 'review'; revBudget = CFG.budgetSec; }
  if (mode === 'new' && p && p.kind === 'test') revBudget = 0;   // test lessons are the review
  const take = []; let used = 0;
  for (const id of due) { const c = CFG.secPerReview; if (used + c > revBudget) break; take.push(id); used += c; if (take.length >= CFG.dueCap) break; }
  return { lesson: p, mode, due: take, carried: due.length - take.length, revBudget, newSec, rnd, today };
}

/* ---------------- building the lesson ---------------- */
function buildLesson(S, X, today, plan) {
  const P = plan || planLesson(S, X, today);
  const rnd = P.rnd, p = P.lesson, L = p ? p.id : null;
  const used = new Set();
  const cards = [];
  // 1. review queue: every due target from earlier days, most overdue first, to 1 correct each (CORE-03, P-SCH-04)
  let rev = [];
  P.due.forEach(tid => reviewCards(S, X, tid, rnd, today, used).forEach(c => rev.push(c)));
  rev = spread(rev, c => c.target);
  const newCards = P.mode === 'new' && p ? buildNew(S, X, p, rnd, today, used) : [];
  const headN = P.mode === 'new' ? Math.ceil(rev.length * 0.5) : rev.length;
  rev.slice(0, headN).forEach(c => cards.push(c));
  const tailRev = rev.slice(headN);
  // 2. new topic
  const lead = newCards.filter(c => c.lead), body = newCards.filter(c => !c.lead);
  lead.forEach(c => cards.push(c));
  // merge body with the tail of reviews: retrievals of new targets land at lags between review cards (CORE-04, P-SCH-06)
  const merged = mergeLags(body, tailRev);
  merged.forEach(c => cards.push(c));
  // 3. checkpoint / tests for CP and FINAL lessons
  if (P.mode === 'new' && p) testCards(S, X, p, rnd).forEach(c => cards.push(c));
  return { P, cards: fixAdjacent(cards) };
}
function fixAdjacent(cards) {
  // keep lead cards (rule, explain, IC) in place; only separate adjacent items of one target
  const a = cards.slice();
  for (let i = 1; i < a.length; i++) if (a[i].t === 'item' && a[i - 1].t === 'item' && a[i].target === a[i - 1].target && !a[i].keepAdj) {
    let j = i + 1; while (j < a.length && (a[j].t !== 'item' || a[j].target === a[i - 1].target || a[j].block !== a[i].block)) j++;
    if (j < a.length) { const x = a[i]; a[i] = a[j]; a[j] = x; }
  }
  return a;
}
function mergeLags(body, tailRev) {
  // body = ordered cards of the new topic (blocked, mixed, criterion); tailRev = leftover review cards used as spacing
  const out = []; let r = 0;
  const crit = body.filter(c => c.phase === 'crit'), main = body.filter(c => c.phase !== 'crit');
  const total = main.length + crit.length + tailRev.length;
  main.forEach(c => out.push(c));
  // spread criterion trials of new targets among the review tail
  const seq = [];
  const gap = tailRev.length ? Math.max(1, Math.floor(tailRev.length / Math.max(1, crit.length))) : 0;
  let ci = 0;
  for (let i = 0; i < tailRev.length || ci < crit.length; i++) {
    if (ci < crit.length && (gap === 0 || i % gap === 0 || i >= tailRev.length)) seq.push(crit[ci++]);
    if (i < tailRev.length) seq.push(tailRev[i]);
  }
  return out.concat(seq);
}

function caseIds(p) { return p.cases.map(c => c.case_id); }

function buildNew(S, X, p, rnd, today, used) {
  INTRO = new Set(p.pairs.concat(p.drip ? [p.drip] : []));
  try { return buildNew2(S, X, p, rnd, today, used); } finally { INTRO = null; }
}
function buildNew2(S, X, p, rnd, today, used) {
  const out = [];
  const L = p.id, fl = p.flags || [];
  if (p.kind === 'test') return out;
  const exp = X.D.explain && X.D.explain[L], rule = X.D.rules && X.D.rules[L];
  if (rule && rule.induction) out.push({ t: 'ind', lesson: L, key: 'ind:' + L, lead: 1, block: 'Nowy temat' });
  if (exp) out.push({ t: 'explain', lesson: L, key: 'explain:' + L, lead: 1, block: 'Nowy temat' });
  if (rule) out.push({ t: 'rule', lesson: L, key: 'rule:' + L, lead: 1, block: 'Nowy temat' });
  const cases = caseIds(p);
  const introduce = tid => { /* targets are created at finish; mark for unlock */ };
  const seen = new Set(); const st = { intro: {} };
  // --- rule targets: blocked per case, then mixed with competitors, then criterion trial per case
  if (cases.length) {
    const blockedCards = [], mixed = [], crit = [];
    const caseUsed = {};
    cases.forEach(cid => {
      const cinfo = p.cases.find(c => c.case_id === cid);
      const pool = (X.byTarget[cid] || []).filter(i => i.type !== 'IC');
      const si = shuffle(pool.filter(i => i.type === 'SI'), rnd);
      const gfs = shuffle(pool.filter(i => ['GF', 'TF'].includes(i.type)), rnd);
      let pick = [];
      if (cinfo && cinfo.si && si.length) pick.push(si[0]);
      pick = pick.concat(gfs).slice(0, CFG.blockedPerCase + (pick.length ? 0 : 0));
      if (pick.length < CFG.blockedPerCase) pick = pick.concat(shuffle(pool.filter(i => !pick.includes(i)), rnd)).slice(0, CFG.blockedPerCase);
      pick.forEach(i => { used.add(i.id); blockedCards.push(cardItem(i, { phase: 'block', block: 'Ćwiczenia: po kolei', caseId: cid })); });
      caseUsed[cid] = new Set(pick.map(i => i.id));
    });
    // blocked order: by case, in the lesson order
    blockedCards.forEach(c => out.push(c));
    // mixed: remaining items of this lesson's cases + competitor items from earlier targets (GRM-08)
    const nMix = Math.round(cases.length * CFG.mixedPerCase);
    const poolMix = [];
    cases.forEach(cid => (X.byTarget[cid] || []).forEach(i => { if (i.type !== 'IC' && !used.has(i.id) && unlocked(S, X, i)) poolMix.push(i); }));
    const mixPick = []; let mc = 0;
    shuffle(poolMix, rnd).forEach(i => {
      if (mixPick.length >= nMix) return;
      if (i.mode !== 'prod' && mc + 1 > Math.ceil(nMix * CFG.mcShareMax)) return;
      if (i.mode !== 'prod') mc++;
      mixPick.push(i);
    });
    const comps = [];
    const csets = new Set(); p.cases.forEach(c => (c.csets || []).forEach(s => csets.add(s)));
    Object.keys(S.t).forEach(tid => { if (!cases.includes(tid) && !isLex(X, tid)) {
      const info = X.targets[tid] || {};
      if ((info.csets || []).some(s => csets.has(s))) comps.push(tid); } });
    const nComp = Math.min(comps.length, Math.max(2, Math.round(nMix * 0.3)));
    const compPick = shuffle(comps, rnd).slice(0, nComp).map(tid => pickItems(S, X, tid, 1, ['MC', 'GF', 'CT', 'SF'], rnd, today, used, i => i.mode === 'prod')[0]).filter(Boolean);
    compPick.forEach(i => used.add(i.id));
    const mixCards = shuffle(mixPick.concat(compPick), rnd).map(i => cardItem(i, { phase: 'mix', block: 'Ćwiczenia: razem' }));
    // each mix pair of consecutive items of one case is separated
    spread(mixCards, c => c.target).forEach(c => out.push(c));
    // criterion trial per case, to be spaced among later cards
    cases.forEach(cid => {
      const it = pickItems(S, X, cid, 1, ['GF', 'PS', 'SF', 'CT', 'TF'], rnd, today, used, i => i.mode === 'prod')[0];
      if (it) { used.add(it.id); out.push(cardItem(it, { phase: 'crit', block: 'Ćwiczenia: sprawdzenie' })); }
    });
    // targets are introduced when the rule card was shown
    out.forEach(c => { if (c.t === 'item') c.newTarget = 1; });
  }
  // --- lexical targets: IC per node, then PI -> PC -> GF -> PF at lags
  if (p.pairs.length) {
    const pairs = p.pairs.slice();
    const nodes = {}; pairs.forEach(id => { const n = (X.targets[id] || {}).node || id; (nodes[n] = nodes[n] || []).push(id); });
    const order = Object.keys(nodes);
    const ics = [], r1 = [], r2 = [], r3 = [], r4 = [];
    order.forEach(n => nodes[n].forEach(id => {
      const ic = (X.byTarget[id] || []).find(i => i.type === 'IC');
      if (ic) ics.push(Object.assign(cardIC(ic, { block: 'Nowe wyrażenia', node: n }), { lead: 1 }));
      const pi = pickItems(S, X, id, 1, ['PI'], rnd, today, used, null)[0];
      const pc = pickItems(S, X, id, 1, ['PC'], rnd, today, used, null)[0];
      const gf = pickItems(S, X, id, 2, ['GF'], rnd, today, used, null);
      const pf = pickItems(S, X, id, 1, ['PF'], rnd, today, used, null)[0];
      if (pi) r1.push(cardItem(pi, { phase: 'block', block: 'Wyrażenia: pierwsze przypomnienie', newTarget: 1 }));
      if (pc) r2.push(cardItem(pc, { phase: 'mix', block: 'Wyrażenia: przypomnienie', newTarget: 1 }));
      if (gf[0]) r3.push(cardItem(gf[0], { phase: 'mix', block: 'Wyrażenia: przypomnienie', newTarget: 1 }));
      if (gf[1]) r4.push(cardItem(gf[1], { phase: 'crit', block: 'Wyrażenia: sprawdzenie', newTarget: 1 }));
      if (pf) r4.push(cardItem(pf, { phase: 'crit', block: 'Wyrażenia: sprawdzenie', newTarget: 1 }));
      [pi, pc].concat(gf, [pf]).filter(Boolean).forEach(i => used.add(i.id));
    }));
    ics.forEach(c => out.push(c));
    // lags: PI, then (after other items) PC, GF, then PF and GF2 as criterion trials among the review tail
    const l1 = r1, l2 = r2.concat(r3);
    spread(l1, c => c.target).forEach(c => out.push(c));
    spread(l2, c => c.target).forEach(c => out.push(c));
    spread(r4, c => c.target).forEach(c => out.push(c));
  }
  // --- drip card: one new member of a tight set (CORE-15): IC + PI + PC + GF + PF spread inside the lesson
  if (p.drip) {
    const pid = p.drip, its = (X.byTarget[pid] || []);
    const ic = its.find(i => i.type === 'IC');
    if (ic) {
      out.push(Object.assign(cardIC(ic, { block: 'Mała karta: jedno nowe wyrażenie', drip: 1 }), { lead: 0, phase: 'drip0' }));
      ['PI', 'PC', 'GF', 'PF'].forEach((ty, k) => {
        const it = pickItems(S, X, pid, 1, [ty], rnd, today, used, null)[0];
        if (it) { used.add(it.id); out.push(cardItem(it, { phase: k < 2 ? 'mix' : 'crit', block: 'Mała karta: jedno nowe wyrażenie', drip: 1, newTarget: 1 })); }
      });
    }
  }
  // --- writing slot
  if (fl.includes('W')) { const wid = writingFor(X, L); if (wid) out.push({ t: 'writing', task: wid, key: 'writing:' + wid, block: 'Pisanie', lead: 0, phase: 'writing' }); }
  return out;
}
function writingFor(X, L) { const ids = Object.keys(X.writing || {}); for (const id of ids) if (X.writing[id].lesson === L && !X.writing[id].recheck_of) return id; return null; }

function testCards(S, X, p, rnd) {
  const out = [];
  (p.flags || []).forEach(f => {
    let ids = [];
    if (f === 'CP') ids = ['CP-' + p.module];
    if (f === 'FINAL') ids = [p.id === 'L60' ? 'FINAL-1' : 'FINAL-2'];
    ids.forEach(tid => { const arr = X.tests[tid]; if (arr) arr.forEach(it => out.push(cardItem(it, { phase: 'test', test: tid, block: tid.startsWith('FINAL') ? 'Test końcowy' : 'Test modułu ' + p.module, keepAdj: 1 }))); });
  });
  return out;
}

/* ---------------- session ---------------- */
function startSession(S, X, today) {
  const b = buildLesson(S, X, today);
  const P = b.P;
  S.ses = { lesson: P.lesson ? P.lesson.id : null, mode: P.mode, date: today, pos: 0, cards: b.cards, log: [], due: P.due.slice(), carried: P.carried,
    first: {}, firstProd: {}, hinted: {}, introduced: {}, plan: { newSec: P.newSec, revBudget: P.revBudget } };
  return S.ses;
}
function cardOf(S, X, c) { return c.t === 'item' || c.t === 'ic' ? X.items[c.id] : null; }

/* Record an answer. result: 'ok' | 'accent' | 'no'. Returns {requeued}. A hinted retry is recorded by the UI as first attempt 'no'. */
function record(S, X, c, result, given, flags) {
  const ses = S.ses; const ok = result === 'ok' || result === 'accent';
  const it = X.items[c.id]; flags = flags || {};
  ses.log.push({ k: c.key, id: c.id, target: c.target, type: c.type, ok, result, given, phase: c.phase, test: c.test, rq: c.rq || 0, hint: flags.hint ? 1 : 0, ms: flags.ms || 0 });
  if (!(c.target in ses.first)) ses.first[c.target] = ok;
  if (it && it.mode === 'prod' && !(c.target in ses.firstProd) && c.phase !== 'test') ses.firstProd[c.target] = ok;
  if (!ok && it) { S.errors.push({ day: ses.date, item: c.id, target: c.target, given: String(given || '').slice(0, 120), answer: it.answer, type: c.type }); if (S.errors.length > 400) S.errors.shift(); }
  let requeued = false;
  if (!ok && (c.rq || 0) < CFG.maxRequeue && c.phase !== 'test' && !c.replay) {
    const clone = Object.assign({}, c, { rq: (c.rq || 0) + 1, block: 'Poprawa', phase: c.phase === 'test' ? 'test' : 'rq' });
    const at = Math.min(ses.cards.length, ses.pos + 1 + CFG.requeue);
    ses.cards.splice(at, 0, clone); requeued = true;
  }
  S.use[c.id] = ses.date;
  return { requeued };
}
function overrideLast(S, X, c, given) {
  const ses = S.ses; const last = ses.log[ses.log.length - 1];
  if (last) { last.ok = true; last.result = 'ok'; last.override = 1; }
  const it = X.items[c.id];
  if (ses.first[c.target] === false && ses.log.filter(l => l.target === c.target).length === 1) ses.first[c.target] = true;
  if (it && it.mode === 'prod' && ses.firstProd[c.target] === false && ses.log.filter(l => l.target === c.target && X.items[l.id] && X.items[l.id].mode === 'prod').length === 1) ses.firstProd[c.target] = true;
  for (let i = ses.pos + 1; i < ses.cards.length; i++) if (ses.cards[i].id === c.id && ses.cards[i].rq) { ses.cards.splice(i, 1); break; }
  if (S.errors.length && S.errors[S.errors.length - 1].item === c.id) S.errors.pop();
  if (given) (S.variants[c.id] = S.variants[c.id] || []).push(given);
}
function answersOf(S, it) { const a = [it.answer].concat(it.variants || []).concat(S.variants[it.id] || []); return a; }

/* Targets first met in this lesson: created when the lesson ends. Criterion: >= 3 correct production trials in the session
   (CORE-03/04): the engine tops up missing trials at the end of the queue (<= 2 per target, P-SCH-01/02). */
function newTargetsOf(S, X, ses) {
  const out = new Set();
  ses.cards.forEach(c => { if (c.newTarget && !c.rq) out.add(c.target); if (c.t === 'ic') out.add(c.target); });
  return Array.from(out);
}
function topUp(S, X) {
  const ses = S.ses; if (ses.replay || ses.topped >= 2 || ses.mode !== 'new') return 0;
  const nt = newTargetsOf(S, X, ses); let added = 0;
  nt.forEach(tid => {
    const okc = ses.log.filter(l => l.target === tid && l.ok && X.items[l.id] && X.items[l.id].mode === 'prod').length;
    const okAny = ses.log.filter(l => l.target === tid && l.ok).length;
    if (okc < 1) {
      const used = new Set(ses.log.map(l => l.id));
      const it = pickItems(S, X, tid, 1, isLex(X, tid) ? ['PC', 'GF', 'PF'] : ['GF', 'PS', 'TF'], rngFrom(ses.log.length + 7), ses.date, used, i => i.mode === 'prod')[0];
      if (it) { ses.cards.push(cardItem(it, { phase: 'crit', block: 'Poprawa', newTarget: 1, top: 1 })); added++; }
    }
  });
  ses.topped = (ses.topped || 0) + 1;
  return added;
}

/* Apply the schedule after the lesson is complete (CORE-03, P-SCH-13/18/20). */
function finishSession(S, X, today) {
  const ses = S.ses; const lesson = ses.lesson; const rec = { date: dayStr(today), mode: ses.mode, lesson };
  const touched = new Set();
  // reviewed targets: first production attempt decides (CORE-17: never self-rating)
  ses.due.forEach(tid => {
    const t = S.t[tid]; if (!t) return;
    const first = tid in ses.firstProd ? ses.firstProd[tid] : ses.first[tid];
    if (first === undefined) return;
    const g = gapsFor(X, t, tid);
    t.n = (t.n || 0) + 1; if (t.rev1 == null) t.rev1 = today;
    const gl = ses.log.filter(l => l.target === tid);
    const lastAttemptOk = gl.length ? gl[gl.length - 1].ok : true;
    if (first) {
      t.okLate++; t.rung = t.okLate; t.prodOk = (t.prodOk || 0) + 1;
      if (t.okLate >= 1) t.learned = true;            // delayed correct production recall (P-SCH-22)
      t.due = today + g[Math.min(t.okLate, g.length - 1)];
    } else {
      t.lap++; t.okLate = Math.max(0, t.okLate - 1); t.rung = t.okLate; t.due = today + 1;
    }
    t.last = today; (t.h = t.h || []).push([today, first ? 1 : 0]); if (t.h.length > 14) t.h.shift();
    touched.add(tid);
  });
  // checkpoint / test retrievals: a miss is a lapse (reported, schedule), a hit never advances the rung (CORE-17)
  const tests = {};
  ses.log.filter(l => l.phase === 'test' || l.test).forEach(l => { const r = tests[l.test] = tests[l.test] || { n: 0, ok: 0, by: {} }; if (l.rq) return; r.n++; if (l.ok) r.ok++; const b = r.by[l.target] = r.by[l.target] || [0, 0]; b[0]++; if (l.ok) b[1]++; });
  Object.keys(tests).forEach(id => { S.tests[id] = Object.assign({ date: dayStr(today) }, tests[id]);
    Object.keys(tests[id].by).forEach(tid => { const t = S.t[tid]; const b = tests[id].by[tid]; if (t && t.last !== today && b[1] < b[0]) { t.lap++; t.okLate = Math.max(0, t.okLate - 1); t.due = Math.min(t.due, today + 1); t.last = today; } }); });
  // new targets: introduced today, first relearning tomorrow (CORE-18)
  if (ses.mode === 'new' && lesson) {
    newTargetsOf(S, X, ses).forEach(tid => {
      if (S.t[tid]) return;
      const info = X.targets[tid] || {};
      S.t[tid] = { k: info.k || 'case', lesson: info.lesson || lesson, intro: today, due: today + 1, last: today, rung: 0, lap: 0, okLate: 0, prodOk: 0, learned: false, n: 0, h: [[today, ses.first[tid] ? 1 : 0]] };
    });
    if (!S.done.includes(lesson)) S.done.push(lesson);
  }
  ses.log.forEach(l => { S.use[l.id] = today; });
  const firsts = Object.values(ses.first);
  rec.cards = ses.log.length; rec.errors = ses.log.filter(l => !l.ok).length;
  rec.first = firsts.length ? Math.round(100 * firsts.filter(Boolean).length / firsts.length) : 100;
  rec.due = ses.due.length; rec.carried = ses.carried; rec.tests = Object.keys(tests);
  rec.sec = ses.cards.reduce((s, c) => s + (c.rq ? 0 : secOf(c)), 0);
  if (!S.lessons[lesson || ('P' + today)]) S.lessons[lesson || ('P' + today)] = rec; else Object.assign(S.lessons[lesson || ('P' + today)], rec);
  if (S.today === today) S.todayCount++; else { S.today = today; S.todayCount = 1; }
  S.ses = null;
  return rec;
}

/* Replay of a finished lesson: practice only; never moves the schedule (CORE-04, CORE-17) */
function startReplay(S, X, L, today) {
  const p = partOf(X, L); if (!p) return null;
  const rnd = rngFrom(today * 13 + L.length);
  const saved = S.t; // targets stay as they are; build as in the lesson but without reviews
  const used = new Set();
  const cards = buildNew(Object.assign({}, S, { ses: null }), X, p, rnd, today, used).filter(c => c.t === 'item');
  S.ses = { lesson: L, mode: 'replay', replay: 1, date: today, pos: 0, cards: cards.map(c => Object.assign(c, { replay: 1 })), log: [], due: [], carried: 0, first: {}, firstProd: {}, hinted: {}, introduced: {} };
  return S.ses;
}
function finishReplay(S) { const ses = S.ses; const firsts = Object.values(ses.first);
  const r = { replay: 1, lesson: ses.lesson, cards: ses.log.length, errors: ses.log.filter(l => !l.ok).length, first: firsts.length ? Math.round(100 * firsts.filter(Boolean).length / firsts.length) : 100 };
  S.ses = null; return r; }

function stats(S, X, today) {
  const ts = Object.keys(S.t).map(id => S.t[id]);
  return { lessonsDone: S.done.length, lessonsTotal: X.parts.length, targets: ts.length, learned: ts.filter(t => t.learned).length,
    stable: ts.filter(t => t.okLate >= CFG.graduate).length, due: dueTargets(S, X, today).length, weak: ts.filter(t => t.lap >= 2).length };
}

const API = { CFG, rngFrom, shuffle, stripAcc, normIt, canon, isNone, gradeIt, diffSpan, dayNum, dayStr, todayLocal, newState, Data, planLesson, buildLesson,
  startSession, record, overrideLast, topUp, finishSession, startReplay, finishReplay, answersOf, targetLabel, dueTargets, nextLesson, partOf,
  stats, secOf, unlocked, itemsOf, isLex, gapsFor, writingFor, newCostEstimate, cardOf, PROD, COMPT };
if (typeof module !== 'undefined' && module.exports) module.exports = API; else root.K = API;
})(typeof window !== 'undefined' ? window : globalThis);

/* engine_ui.js: screens of the prepositions trainer. Depends on engine_core.js (K) and DATA. */
(function () {
'use strict';
const KEY = 'it_przyimki_v1';
const X = K.Data(DATA);
const $ = s => document.querySelector(s);
const app = $('#app');
let S = null, view = 'home', card = null, fb = null, hintState = null;
const T0 = () => (window.__today != null ? K.dayNum(window.__today) : K.todayLocal());

/* ---------- storage (convenience; the page works without it: try/catch everywhere) ---------- */
function load() { try { const r = localStorage.getItem(KEY); if (r) { const s = JSON.parse(r); if (s && s.v1) return s; } } catch (e) {} return K.newState(); }
function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }
function toast(m) { const d = document.createElement('div'); d.className = 'toast'; d.textContent = m; document.body.appendChild(d); setTimeout(() => d.remove(), 2200); }
function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]); }
/* text: allow <b> from the bank (rule cards, intro cards, expl); *x* = Italian */
function rich(s) {
  s = esc(s).replace(/&lt;b&gt;/g, '<b class="hl2">').replace(/&lt;\/b&gt;/g, '</b>');
  return s.replace(/\*([^*]+)\*/g, '<i class="it">$1</i>').replace(/\n/g, '<br>');
}
function gapify(s) { return esc(s).replace(/___/g, '<span class="luka"></span>').replace(/\n/g, '<br>'); }

/* ---------- start ---------- */
function setView(v, arg) { view = v; card = null; fb = null; hintState = null; render(arg); window.scrollTo(0, 0); }
function render(arg) {
  $('#tMid').textContent = view === 'session' && S.ses ? sesTitle() : 'Przyimki włoskie: od zera do B1';
  ({ home: vHome, lekcje: vLekcje, bledy: vBledy, postep: vPostep, pisanie: vPisanie, dane: vDane, session: vSession, summary: vSummary, ref: vRef })[view](arg);
}
function sesTitle() { const p = X.parts[X.ix[S.ses.lesson]]; if (S.ses.mode === 'powtorki') return 'Powtórki'; if (S.ses.mode === 'review') return 'Powtórki (bez nowego tematu)'; return p ? p.id + ': ' + p.title : ''; }

function vHome() {
  const today = T0(), st = K.stats(S, X, today), pl = K.planLesson(S, X, today);
  const lesson = pl.lesson;
  let main, hint = '';
  if (S.ses) { main = 'Wróć do lekcji w toku'; hint = 'Lekcja zaczęta ' + K.dayStr(S.ses.date) + '.'; }
  else if (pl.mode === 'powtorki') { main = pl.due.length ? 'Powtórki na dziś (' + pl.due.length + ')' : 'Dziś nic do powtórki'; hint = 'Kurs skończony. Powtórki podtrzymują wiedzę: kilka minut dziennie.'; }
  else if (pl.mode === 'review') { main = 'Powtórki (' + pl.due.length + '): dziś bez nowego tematu'; hint = 'Zebrało się więcej powtórek niż mieści jedna lekcja. Najpierw je nadrabiasz, nowy temat wraca jutro.'; }
  else { main = 'Lekcja ' + lesson.id + ': ' + lesson.title; hint = 'Powtórki z wcześniejszych dni: ' + pl.due.length + (pl.carried ? ' (+' + pl.carried + ' przeniesione na później)' : '') + '. Około 30 minut.'; }
  const sameDay = S.today === today && S.todayCount ? '<p class="hint">Dziś zrobiona lekcja: ' + S.todayCount + '. Druga lekcja dnia uczy innego tematu; to, czego uczyłeś(-aś) się dziś, wraca dopiero jutro.</p>' : '';
  const canGo = S.ses || pl.mode !== 'powtorki' || pl.due.length;
  app.innerHTML = `<div class="hero"><h1>Przyimki włoskie: od zera do B1</h1><p>Jeden temat na lekcję, powtórki liczone w dniach kalendarzowych. Po każdej odpowiedzi od razu widzisz poprawną formę i powód.</p></div>
  <div class="stats"><div class="stat"><b>${st.lessonsDone}/${st.lessonsTotal}</b><span>lekcje</span></div><div class="stat"><b>${st.targets}</b><span>poznane zagadnienia</span></div>
  <div class="stat"><b>${st.learned}</b><span>potwierdzone po przerwie</span></div><div class="stat"><b>${st.due}</b><span>do powtórki dziś</span></div></div>
  <div class="dzis"><button class="btn btn-main btn-big" id="go" ${canGo ? '' : 'disabled'}>${esc(main)}</button><div class="hint">${esc(hint)}</div></div>${sameDay}
  ${DATA.stub ? '<div class="info warn"><b>Wersja testowa silnika</b>: ćwiczenia są sztuczne.</div>' : ''}${DATA.partial ? '<div class="info sm">Wersja częściowa kursu: gotowe lekcje do ' + esc(X.parts[X.parts.length - 1].id) + '.</div>' : ''}
  <div class="info sm"><b>Jak liczone są dni.</b> Powtórki zależą od dat, nie od liczby lekcji. Przy przerwie najpierw wracają najbardziej spóźnione. Wynik w tym kursie to „dokładność kontrolowana” (ćwiczenia z podpowiedziami kontekstu), nie swobodne mówienie.</div>`;
  const b = $('#go'); if (b) b.onclick = () => startOrResume();
}
function startOrResume() {
  const today = T0();
  if (!S.ses) {
    const pl = K.planLesson(S, X, today);
    if (pl.mode === 'powtorki' && !pl.due.length) return toast('Dziś nic do powtórki');
    K.startSession(S, X, today); save();
  }
  setView('session');
}

/* ---------- lessons list ---------- */
function vLekcje() {
  const mods = {}; X.parts.forEach(p => { (mods[p.module] = mods[p.module] || { t: p.module_title, l: [] }).l.push(p); });
  const next = K.nextLesson(S, X);
  let h = '<h2 class="h2">Lekcje</h2><p class="hint">Ukończoną lekcję możesz obejrzeć (reguła, „Dlaczego?”) albo powtórzyć jako ćwiczenie. Samo czytanie ani powtórka lekcji nie zmieniają harmonogramu.</p>';
  Object.keys(mods).forEach(m => { h += `<div class="faza"><h2><span class="fn">${esc(m)}</span>${esc(mods[m].t)}</h2><div class="lek">`;
    mods[m].l.forEach(p => { const done = S.done.includes(p.id), isNext = next && next.id === p.id;
      h += `<div class="lekbox"><button class="tile ${done ? 'done' : ''} ${isNext ? 'next' : ''}" data-l="${p.id}">${p.id}<span class="t">${esc(p.title)}</span></button></div>`; });
    h += '</div></div>'; });
  app.innerHTML = h;
  app.querySelectorAll('.tile').forEach(b => b.onclick = () => setView('ref', b.dataset.l));
}
function vRef(L) {
  const p = X.parts[X.ix[L]], done = S.done.includes(L);
  let h = `<h2 class="h2">${esc(p.id)}: ${esc(p.title)}</h2><div class="info sm">${done ? 'Lekcja zrobiona.' : 'Lekcja jeszcze przed Tobą; podgląd reguły nie liczy się jako nauka.'}</div>`;
  const r = X.D.rules[L], e = X.D.explain[L];
  if (done || DATA.stub) { if (r) h += ruleHtml(r); if (e) h += explainHtml(e); } else h += '<p>Reguła i wyjaśnienie pojawią się w lekcji.</p>';
  if (p.cases.length) h += '<h3>Zagadnienia</h3><ol class="tematy">' + p.cases.map(c => `<li class="${S.t[c.case_id] ? (S.t[c.case_id].learned ? 'done' : 'part') : ''}">${esc(c.label)}</li>`).join('') + '</ol>';
  h += `<div class="akcje">${done ? '<button class="btn" id="rp">Powtórz tę lekcję (ćwiczenie bez wpływu na harmonogram)</button>' : ''}<button class="btn" id="bk">Wróć</button></div>`;
  app.innerHTML = h;
  $('#bk').onclick = () => setView('lekcje');
  const rp = $('#rp'); if (rp) rp.onclick = () => { if (S.ses) return toast('Najpierw dokończ lekcję w toku'); K.startReplay(S, X, L, T0()); setView('session'); };
}

/* ---------- card html ---------- */
function ruleHtml(r) {
  return `<div class="card rule"><div class="kind">Reguła</div><div class="rt">${esc(r.title)}</div>${(r.rule || []).map(s => `<p class="rr">${rich(s)}</p>`).join('')}
  <div class="exs">${(r.examples || []).map(e => `<p><span class="it">${rich(e.it)}</span><br><span class="pl">${esc(e.pl)}</span></p>`).join('')}</div>${r.contrast ? `<p class="nt">${rich(r.contrast)}</p>` : ''}</div>`;
}
function explainHtml(e) {
  return `<div class="card expl"><div class="kind">Dlaczego tak?</div>${(e.sections || []).map(s => `<h4>${esc(s.h)}</h4>${s.p.map(p => `<p>${rich(p)}</p>`).join('')}`).join('')}</div>`;
}

/* ---------- session ---------- */
function vSession() {
  const ses = S.ses; if (!ses) return setView('home');
  if (ses.pos >= ses.cards.length) { if (!ses.replay && K.topUp(S, X)) { save(); return vSession(); } return finish(); }
  card = ses.cards[ses.pos]; fb = null; hintState = null;
  const done = ses.pos, total = ses.cards.length;
  const head = `<div class="prog"><i style="width:${Math.round(100 * done / Math.max(1, total))}%"></i></div><div class="meta"><span class="mt-l"><button class="wstecz" id="exit">&larr; Zakończ na dziś</button><span>${esc(card.block || '')}</span></span><span>${done + 1} / ${total}</span></div>`;
  if (card.t === 'ind') return cInd(head);
  if (card.t === 'explain') return cText(head, explainHtml(X.D.explain[card.lesson]), 'Dalej');
  if (card.t === 'rule') return cText(head, ruleHtml(X.D.rules[card.lesson]), 'Dalej');
  if (card.t === 'ic') return cIC(head);
  if (card.t === 'writing') return cWriting(head);
  return cItem(head);
}
function wireExit() { const b = $('#exit'); if (b) b.onclick = () => { if (confirm('Zakończyć lekcję? Postęp w tej lekcji zostanie zachowany, możesz do niej wrócić dziś.')) { save(); setView('home'); } }; }
function advance() { S.ses.pos++; save(); vSession(); }
function cText(head, html, btn) {
  app.innerHTML = head + html + `<div class="akcje"><button class="btn btn-main" id="nx">${btn}</button></div>`;
  wireExit(); $('#nx').onclick = advance; $('#nx').focus();
}
function cInd(head) {
  const r = X.D.rules[card.lesson], ind = r.induction; let step = 0, qi = 0;
  const paint = () => {
    let h = head + `<div class="card"><div class="kind">Zauważ regułę</div><div class="exs">${ind.examples.map(e => `<p><span class="it">${rich(e.it)}</span><br><span class="pl">${esc(e.pl)}</span></p>`).join('')}</div></div>`;
    if (step < ind.questions.length) {
      const q = ind.questions[step];
      h += `<div class="zad"><p class="ins">${esc(q.q)}</p></div><div class="opts">${q.options.map((o, i) => `<button data-o="${i}"><span class="k">${i + 1}</span>${rich(o)}</button>`).join('')}</div>`;
    } else if (step === ind.questions.length) {
      h += `<div class="zad"><p class="ins">Która reguła pasuje do tych przykładów?</p></div><div class="opts">${ind.rule_options.map((o, i) => `<button data-o="${i}"><span class="k">${i + 1}</span>${rich(o)}</button>`).join('')}</div>`;
    }
    app.innerHTML = h; wireExit();
    app.querySelectorAll('.opts button').forEach(b => b.onclick = () => {
      const q = step < ind.questions.length ? ind.questions[step] : null; const val = (q ? q.options : ind.rule_options)[+b.dataset.o]; const ans = q ? q.answer : ind.answer;
      app.querySelectorAll('.opts button').forEach(x => { x.disabled = true; if ((q ? q.options : ind.rule_options)[+x.dataset.o] === ans) x.classList.add('ok'); });
      if (val !== ans) b.classList.add('no');
      app.insertAdjacentHTML('beforeend', `<div class="akcje"><button class="btn btn-main" id="nx">Dalej</button></div>`);
      $('#nx').onclick = () => { step++; if (step > ind.questions.length) advance(); else paint(); }; $('#nx').focus();
    });
  };
  paint();
}
function cIC(head) {
  const it = X.items[card.id], cong = it.congruent;
  const note = cong === 'y' ? 'Po polsku jest podobnie.' : (it.contrast ? it.contrast : '');
  app.innerHTML = head + `<div class="card"><div class="kind">${card.drip ? 'Mała karta: jedno nowe wyrażenie' : 'Nowe wyrażenie'}</div><div class="hw">${rich(it.it || it.prompt)}</div>
  <div class="def">${esc(it.pl || '')}</div>${it.ex ? `<div class="exs"><p class="it">${rich(it.ex.it)}</p><p class="pl" style="border:none;padding:0">${esc(it.ex.pl)}</p></div>` : ''}${note ? `<p class="nt">${rich(note)}</p>` : ''}</div>
  <div class="akcje"><button class="btn btn-main" id="nx">Dalej</button><span class="hint">Zapamiętaj całe wyrażenie razem z przyimkiem. Za chwilę zapytam o nie.</span></div>`;
  wireExit(); S.ses.introduced[card.target] = 1; $('#nx').onclick = advance; $('#nx').focus();
}

/* ---------- items ---------- */
function cItem(head) {
  const it = X.items[card.id], ty = it.type; let body = '';
  const pr = it.prompt || '';
  const lines = pr.split('\n');
  if (ty === 'GF') body = `<div class="zad"><p class="q">${gapify(pr)}</p></div>${inp()}`;
  else if (ty === 'MC' || ty === 'PI') body = `<div class="zad"><p class="q">${gapify(pr)}</p></div>${opts(it)}`;
  else if (ty === 'SI') body = `<div class="zad"><p class="q">${esc(lines[0])}</p>${lines.slice(1).map(l => `<p class="ins">${esc(l)}</p>`).join('')}</div>${opts(it, 'list')}`;
  else if (ty === 'TF') { const m = pr.match(/^([^:]+):\s*([\s\S]+)$/); body = `<div class="zad">${m ? `<p class="ins">${esc(m[1])}</p><p class="q">${esc(m[2])}</p>` : `<p class="q">${esc(pr)}</p>`}</div>${inp(1)}`; }
  else if (ty === 'CT') body = `<div class="zad">${lines.map(l => `<p class="q">${gapify(l)}</p>`).join('')}</div><div class="twoinp"><input class="inp" id="in0" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Luka 1"><input class="inp" id="in1" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Luka 2"></div>${accBar()}<div class="akcje"><button class="btn btn-main" id="ck">Sprawdź</button></div>`;
  else if (ty === 'SF') body = `<div class="zad"><p class="ins">Czy to zdanie jest poprawne?</p><p class="q">${esc(pr)}</p></div><div class="sfrow"><button id="sfok">Jest poprawne</button><button id="sfer">Ma błąd</button></div><div id="sfx"></div>`;
  else if (ty === 'FX') body = `<div class="zad">${lines.slice(0, -1).map(l => `<p class="ins">${esc(l)}</p>`).join('')}<p class="q">${esc(lines[lines.length - 1])}</p></div>${inp(1)}`;
  else if (ty === 'PI') body = '';
  else body = `<div class="zad">${lines.map((l, i) => `<p class="${/^\(.*\)$/.test(l) ? 'ctx' : (i === 0 ? 'plq' : 'ctx')}">${esc(l)}</p>`).join('')}</div>${inp(1)}`;
  app.innerHTML = head + body + '<div id="fb"></div>';
  wireExit(); wireItem(it);
}
function accBar() { return '<div class="accbar">' + ['à', 'è', 'é', 'ì', 'ò', 'ù'].map(a => `<button type="button" data-a="${a}">${a}</button>`).join('') + '<span class="hint">akcenty (opcjonalnie)</span></div>'; }
function inp(wide) { return `<${wide ? 'textarea' : 'input'} class="inp" id="in0" ${wide ? 'rows="2"' : ''} autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Twoja odpowiedź"${wide ? '></textarea>' : '>'}${accBar()}<div class="akcje"><button class="btn btn-main" id="ck">Sprawdź</button><span class="hint">Ø albo - = bez przyimka</span></div>`; }
function opts(it, cls) { return `<div class="opts ${cls || ''}">${it.options.map((o, i) => `<button data-o="${i}"><span class="k">${i + 1}</span>${esc(o)}</button>`).join('')}</div>`; }
let lastFocus = null;
function wireItem(it) {
  const t0 = Date.now();
  const ins = Array.from(app.querySelectorAll('.inp')); ins.forEach(i => i.addEventListener('focus', () => lastFocus = i));
  app.querySelectorAll('.accbar button').forEach(b => b.onclick = () => { const i = lastFocus && document.body.contains(lastFocus) ? lastFocus : ins[0]; if (i) { const p = i.selectionStart || i.value.length; i.value = i.value.slice(0, p) + b.dataset.a + i.value.slice(p); i.focus(); i.selectionStart = i.selectionEnd = p + 1; } });
  if (it.options && it.type !== 'SF') {
    const bs = Array.from(app.querySelectorAll('.opts button'));
    bs.forEach(b => b.onclick = () => submit(it, it.options[+b.dataset.o], { ms: Date.now() - t0 }));
    const key = e => { if (fb) return; const n = +e.key; if (n >= 1 && n <= bs.length) { document.removeEventListener('keydown', key); bs[n - 1].click(); } };
    document.addEventListener('keydown', key); card._key = key;
    return;
  }
  if (it.type === 'SF') {
    $('#sfok').onclick = () => submit(it, '__ok', { ms: Date.now() - t0 });
    $('#sfer').onclick = () => { $('#sfx').innerHTML = `<textarea class="inp" id="in0" rows="2" autocomplete="off" spellcheck="false" aria-label="Poprawne zdanie">${esc(it.prompt)}</textarea>${accBar()}<div class="akcje"><button class="btn btn-main" id="ck">Sprawdź</button></div>`;
      $('#sfok').disabled = $('#sfer').disabled = true; const i = $('#in0'); i.focus(); lastFocus = i;
      $('#ck').onclick = () => submit(it, i.value, { ms: Date.now() - t0 }); i.addEventListener('keydown', e => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); $('#ck').click(); } });
      app.querySelectorAll('.accbar button').forEach(b => b.onclick = () => { const p = i.selectionStart; i.value = i.value.slice(0, p) + b.dataset.a + i.value.slice(p); i.focus(); i.selectionStart = i.selectionEnd = p + 1; }); };
    return;
  }
  const ck = $('#ck'); if (!ck) return;
  const go = () => { if (it.type === 'CT') submit(it, $('#in0').value.trim() + ' | ' + $('#in1').value.trim(), { ms: Date.now() - t0 }); else submit(it, ins[0].value, { ms: Date.now() - t0 }); };
  ck.onclick = go;
  ins.forEach((i, k) => i.addEventListener('keydown', e => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); if (it.type === 'CT' && k === 0 && !ins[1].value) ins[1].focus(); else go(); } }));
  ins[0].focus();
}
function grade(it, given) {
  const answers = K.answersOf(S, it);
  if (it.options && it.type !== 'SF') return { r: K.canon(given) === K.canon(it.answer) ? 'ok' : 'no' };
  if (it.type === 'SF') {
    if (it.ok === true) return { r: given === '__ok' ? 'ok' : 'no' };
    if (given === '__ok') return { r: 'no', said: 'ok' };
    return K.gradeIt(given, answers);
  }
  if (it.type === 'CT') {
    const g = String(given).split('|').map(s => K.canon(s)), cands = answers.map(a => a.split('|').map(s => K.canon(s)));
    for (const a of cands) if (a.length === g.length && a.every((x, i) => x === g[i])) return { r: 'ok' };
    const gs = g.map(K.stripAcc); for (const a of cands) if (a.length === gs.length && a.map(K.stripAcc).every((x, i) => x === gs[i])) return { r: 'accent' };
    return { r: 'no' };
  }
  if (it.type === 'GF') {
    const m = (it.prompt || '').match(/___\s*\(([^)]+)\)/);
    if (m) { const w = m[1].trim(), ext = [];
      answers.forEach(a => { const ca = K.canon(a); const cw = K.canon(w);
        if (ca.endsWith(cw)) ext.push(ca.slice(0, ca.length - cw.length).trim() || ca); else ext.push(ca + (ca.endsWith("'") ? '' : ' ') + cw); });
      return K.gradeIt(given, answers.concat(ext)); }
  }
  return K.gradeIt(given, answers);
}
function canHint(it) {
  if (!it.hint || card.phase === 'test' || card.replay || card.rq) return false;
  if (['SI', 'MC', 'PI', 'CT', 'SF', 'TR'].includes(it.type)) return false;
  const t = S.t[it.target]; return !!(t && t.last !== S.ses.date);     // only structures taught on an earlier day (P-FB-04)
}
function submit(it, given, flags) {
  if (fb) return; if (card._key) document.removeEventListener('keydown', card._key);
  const g = grade(it, given);
  if (g.r === 'no' && !hintState && canHint(it) && $('#in0')) {
    hintState = 1;
    const first = { r: 'no', given };
    K.record(S, X, card, 'no', given, flags); save(); fb = { pending: 1 };
    const box = $('#fb'); box.innerHTML = `<div class="fb pr"><div class="st">Spróbuj jeszcze raz</div><p class="note">${esc(it.hint)}</p></div>`;
    const i = $('#in0'); i.value = ''; i.focus(); fb = null; hintState = { first };
    const ck = $('#ck'); const go = () => { const g2 = grade(it, i.value); fb = true; show(it, i.value, g2, true); };
    ck.onclick = go; i.onkeydown = e => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); go(); } };
    return;
  }
  if (hintState && hintState.first) { show(it, given, g, true); return; }
  K.record(S, X, card, g.r === 'accent' ? 'accent' : g.r, given, flags); save();
  fb = true; show(it, given, g, false, true);
}
function fullSentence(it) {
  const t = it.type;
  const NL = String.fromCharCode(10);
  if (t === 'GF' || t === 'MC') return (it.prompt || '').split(NL)[0].replace('___', it.answer === 'Ø' ? '' : it.answer).replace(/\s+\(.*?\)/, '').replace(/\s{2,}/g, ' ').replace(/\s+([,.?!:;])/g, '$1');
  if (t === 'CT') { const a = String(it.answer).split('|').map(s => s.trim()); return (it.prompt || '').split(NL).map((l, i) => l.replace('___', a[i] === 'Ø' ? '' : (a[i] || '')).replace(/\s+\([^)]*\)/g, '').replace(/\s{2,}/g, ' ')).join(' / '); }
  if (t === 'SI') return (it.prompt || '').split(NL)[0];
  return '';
}
function trBlock(it) {
  const fs = fullSentence(it), tr = it.tr || '';
  if (!fs && !tr) return '';
  return `<div class="trb">${fs ? `<p class="it">${esc(fs)}</p>` : ''}${tr ? `<p class="pl">${esc(tr)}</p>` : ''}</div>`;
}
function answerShown(it) { if (it.type === 'SF' && it.ok === true) return it.answer + '  (poprawne)'; return it.answer; }
function show(it, given, g, afterHint, recorded) {
  const ok = g.r === 'ok' || g.r === 'accent';
  app.querySelectorAll('.inp,.opts button,.sfrow button,.accbar button').forEach(e => e.disabled = true);
  const ins = app.querySelector('#in0'); if (ins) ins.classList.add(ok ? 'ok' : 'no');
  if (it.options && it.type !== 'SF') app.querySelectorAll('.opts button').forEach(b => { const o = it.options[+b.dataset.o]; if (K.canon(o) === K.canon(it.answer)) b.classList.add('ok'); else if (K.canon(o) === K.canon(given)) b.classList.add('no'); });
  let h = '';
  const gl = Object.keys(it.gloss || {}).map(k => `${k} = ${it.gloss[k]}`).join('; ');
  if (ok && !afterHint) {
    h = `<div class="fb ok"><div class="st">✓ Dobrze</div>${g.r === 'accent' ? `<p class="note acc">Brak akcentu: <span class="it">${esc(g.match)}</span></p>` : ''}${it.mode === 'comp' || ['SI'].includes(it.type) ? `<p class="note">${rich(it.expl || '')}</p>` : ''}${trBlock(it)}</div>`;
  } else {
    const span = (!it.options && given && given !== '__ok') ? K.diffSpan(given, it.answer) : null;
    const tw = (!it.options && given && given !== '__ok' && !afterHint) ? `<p class="twoja">Twoja odpowiedź: ${span ? esc(span[0]) + '<s>' + esc(span[1]) + '</s>' + esc(span[2]) : esc(given)}</p>` : '';
    h = `<div class="fb ${afterHint && ok ? 'pr' : 'no'}"><div class="st">${afterHint && ok ? 'Z podpowiedzią' : '✗ Jeszcze nie'}</div>${tw}${it.l1_contrast ? `<p class="note">${rich(it.l1_contrast)}</p>` : ''}<p class="note">${rich(it.expl || '')}</p><p class="corr">Poprawnie: <b class="it">${esc(answerShown(it))}</b></p>${gl ? `<p class="note">${esc(gl)}</p>` : ''}${trBlock(it)}</div>`;
  }
  const canOverride = !ok && it.mode === 'prod' && !card.replay && card.phase !== 'test' && !afterHint;
  h += `<div class="akcje"><button class="btn btn-main" id="nx">Dalej</button>${canOverride ? '<button class="btn" id="ov">Uznaj moją odpowiedź</button>' : ''}</div>`;
  $('#fb').innerHTML = h;
  const nx = $('#nx'); nx.onclick = advance; nx.focus();
  const ov = $('#ov'); if (ov) ov.onclick = () => { K.overrideLast(S, X, card, given); save(); ov.disabled = true; ov.textContent = 'Zapisano jako poprawną'; };
  if (afterHint && !recorded) { /* first attempt already recorded as an error */ }
}

/* ---------- writing task ---------- */
function cWriting(head) {
  const w = X.writing[card.task]; let stage = 0; let own = '', rew = '';
  const paint = () => {
    let h = head + `<div class="card"><div class="kind">Pisanie ${esc(w.id)}</div><p>${rich(w.prompt)}</p><p class="hint">${w.words[0]}–${w.words[1]} słów</p></div>`;
    if (stage === 0) h += `<textarea class="inp" id="own" rows="7" placeholder="Twój tekst po włosku"></textarea><div class="akcje"><button class="btn btn-main" id="nx">Pokaż wzór i listę kontrolną</button><span class="hint">Najpierw napisz sam(a). Wzór poznasz po wysłaniu.</span></div>`;
    else if (stage === 1) h += `<div class="card"><div class="kind">Twój tekst</div><p class="it">${esc(own)}</p></div><div class="card"><div class="kind">Wzór</div><p class="it">${esc(w.model_text)}</p></div><div class="card"><div class="kind">Lista kontrolna</div>${w.checklist.map((c, i) => `<label style="display:block;margin:6px 0"><input type="checkbox" class="chk" data-i="${i}"> ${esc(c)}</label>`).join('')}</div><p class="hint">Zaznacz tylko to, co faktycznie sprawdziłeś(-aś) w swoim tekście. Zdania z błędami przepisz poniżej bez patrzenia na wzór.</p><textarea class="inp" id="rew" rows="5" placeholder="Poprawione zdania"></textarea><div class="akcje"><button class="btn btn-main" id="nx">Gotowe</button></div>`;
    else { const block = `[Kurs przyimków · ${w.id} · ${K.dayStr(S.ses ? S.ses.date : T0())} · nowy tekst: ${w.recheck_of ? 'tak' : 'nie'}]\nZadanie: ${w.prompt}\nKategorie: ${(w.target_categories || []).join(', ')}\nMój tekst:\n${own}\nMoja poprawiona wersja (po samokontroli):\n${rew}`;
      h += `<div class="card"><div class="kind">Do Claude'a</div><p>Wklej ten blok do rozmowy z Claude'em. Poprawi tekst i zapyta o przepisanie zdań. Czy opanowałeś(-aś) temat, pokaże dopiero nowy tekst za co najmniej 7 dni.</p><pre class="copy" id="blk">${esc(block)}</pre><div class="akcje"><button class="btn" id="cp">Skopiuj dla Claude'a</button><button class="btn btn-main" id="nx">Dalej</button></div></div>`; }
    app.innerHTML = h; wireExit();
    if (stage === 0) $('#nx').onclick = () => { own = $('#own').value.trim(); if (!own) return toast('Najpierw napisz tekst'); stage = 1; paint(); };
    else if (stage === 1) $('#nx').onclick = () => { rew = $('#rew').value.trim(); stage = 2; paint(); };
    else { $('#cp').onclick = () => { try { navigator.clipboard.writeText($('#blk').textContent).then(() => toast('Skopiowano')); } catch (e) { toast('Zaznacz tekst i skopiuj ręcznie'); } };
      $('#nx').onclick = () => { S.writing[w.id] = { date: K.dayStr(S.ses.date), day: S.ses.date, rewrite: !!rew, text: own.slice(0, 2000), claude: 0, recheck_of: w.recheck_of || null }; save(); advance(); }; }
  };
  paint();
}
function vPisanie() {
  const ws = Object.keys(X.writing).sort(); let h = '<h2 class="h2">Pisanie</h2><p class="hint">Teksty z lekcji oznaczonych W. Nowy tekst na ten sam temat jest dostępny po 7 dniach: tylko on pokazuje, czy temat jest opanowany.</p>';
  if (!ws.length) h += '<p>Zadania pisania pojawią się w kursie.</p>';
  ws.forEach(id => { const w = X.writing[id], r = S.writing[id]; const base = w.recheck_of ? S.writing[w.recheck_of] : null;
    const due = base && T0() - base.day >= (w.min_days_after || 7);
    h += `<div class="info"><b>${esc(id)}</b>: ${esc(w.prompt).slice(0, 120)}… <span class="tag">${r ? 'zrobione ' + esc(r.date) : (w.recheck_of ? (base ? (due ? 'do zrobienia teraz' : 'dostępne po 7 dniach') : 'po zadaniu ' + esc(w.recheck_of)) : 'w lekcji ' + esc(w.lesson))}</span></div>`; });
  app.innerHTML = h;
}

/* ---------- summary ---------- */
function finish() {
  const ses = S.ses, today = ses.date; const log = ses.log.slice();
  let rec;
  if (ses.replay) rec = K.finishReplay(S); else rec = K.finishSession(S, X, today);
  save(); view = 'summary'; render({ rec, log });
}
function vSummary(a) {
  const { rec, log } = a; const misses = {}; log.filter(l => !l.ok && !l.rq).forEach(l => misses[l.id] = l);
  const arr = Object.values(misses);
  const st = K.stats(S, X, T0());
  let h = `<div class="sum"><h2>${rec.replay ? 'Powtórka lekcji zakończona' : 'Lekcja zakończona'}</h2><div class="ring">${rec.first}%</div><p class="hint">odpowiedzi poprawne za pierwszym razem (dokładność kontrolowana w ćwiczeniach, nie swobodne użycie języka)</p>
  <p>Kart: ${rec.cards}. Błędów: ${rec.errors}.${rec.carried ? ' Powtórki przeniesione na później: ' + rec.carried + '.' : ''}</p>`;
  if (!rec.replay) h += `<p>Do powtórki jutro: ${st.due} zagadnień. Nie powtarzaj dzisiejszego tematu przed jutrem: przerwa na sen jest częścią nauki.</p>`;
  if (rec.tests && rec.tests.length) h += '<h3>Wynik testu</h3>' + rec.tests.map(id => { const t = S.tests[id]; return `<p>${esc(id)}: ${t.ok}/${t.n}</p>`; }).join('');
  if (arr.length) { h += '<h3>Do poprawy</h3><ul class="miss">' + arr.slice(0, 25).map(l => { const it = X.items[l.id]; return `<li><span class="q">${esc((it.prompt || '').replace(/\n/g, ' / '))}</span><br><span class="b">${esc(String(l.given || '').replace('__ok', 'poprawne'))}</span> <span class="a">${esc(it.answer)}</span><span class="t">${esc(it.expl || '')}</span></li>`; }).join('') + '</ul>'; }
  h += '<div class="akcje"><button class="btn btn-main" id="hm">Start</button></div></div>';
  app.innerHTML = h; $('#hm').onclick = () => setView('home');
}

/* ---------- errors, progress, data ---------- */
function vBledy() {
  const er = S.errors.slice(-60).reverse(); let h = '<h2 class="h2">Błędy</h2><p class="hint">Ostatnie błędy z ćwiczeń (wymagały poprawy). To nie jest powtórka: powtórki planuje kurs.</p>';
  if (!er.length) h += '<p>Brak błędów.</p>';
  else h += '<ul class="miss">' + er.map(e => { const it = X.items[e.item]; return `<li><span class="q">${esc(it ? (it.prompt || '').replace(/\n/g, ' / ') : e.item)}</span><br><span class="b">${esc(e.given || '(pusto)')}</span> <span class="a">${esc(e.answer)}</span><span class="t">${esc(K.dayStr(e.day))} · ${esc(e.target)}</span></li>`; }).join('') + '</ul>';
  app.innerHTML = h;
}
function vPostep() {
  const today = T0(); const byL = {}; Object.keys(S.t).forEach(id => { const t = S.t[id]; (byL[t.lesson] = byL[t.lesson] || []).push(id); });
  let h = '<h2 class="h2">Postęp</h2><p class="hint">Stan zagadnień wynika z odpowiedzi po przerwie, nie z samooceny. „Nauczone” = poprawna odpowiedź produktywna po co najmniej dniu przerwy; „utrwalone” = co najmniej 6 takich sukcesów.</p>';
  X.parts.forEach(p => { const ids = (p.cases.map(c => c.case_id)).concat(p.pairs, p.drip ? [p.drip] : []); const ts = ids.filter(id => S.t[id]); if (!ts.length) return;
    const l = ts.filter(id => S.t[id].learned).length, st = ts.filter(id => S.t[id].okLate >= K.CFG.graduate).length;
    h += `<div class="prow"><span>${esc(p.id)} ${esc(p.title).slice(0, 34)}</span><div class="pb"><i class="${st ? '' : 'w'}" style="width:${Math.round(100 * Math.max(l, st) / ids.length)}%"></i></div><span class="rungs">${l}/${ids.length} nauczone, ${st} utrwalone</span></div>`; });
  const lst = Object.keys(S.lessons).filter(k => /^L\d/.test(k)).sort();
  if (lst.length) h += '<h3>Lekcje</h3><table class="tbl"><tr><th>Lekcja</th><th>Data</th><th>1. próba</th><th>Błędy</th></tr>' + lst.map(k => { const r = S.lessons[k]; return `<tr><td>${k}</td><td>${esc(r.date)}</td><td>${r.first}%</td><td>${r.errors}</td></tr>`; }).join('') + '</table>';
  const tests = Object.keys(S.tests); if (tests.length) h += '<h3>Testy</h3><table class="tbl"><tr><th>Test</th><th>Data</th><th>Wynik</th></tr>' + tests.map(id => `<tr><td>${esc(id)}</td><td>${esc(S.tests[id].date)}</td><td>${S.tests[id].ok}/${S.tests[id].n}</td></tr>`).join('') + '</table>';
  app.innerHTML = h;
}
function vDane() {
  app.innerHTML = `<h2 class="h2">Dane</h2><div class="info"><b>Kopia zapasowa.</b> Pobierz plik i trzymaj go w bezpiecznym miejscu. Kopia jest potrzebna przy zmianie przeglądarki lub komputera.<div class="row"><button class="btn" id="ex">Pobierz kopię (JSON)</button><label class="btn">Wczytaj kopię<input type="file" id="im" accept=".json" hidden></label></div></div>
  <div class="info"><b>Zacznij od nowa.</b> Usuwa cały postęp w tej przeglądarce.<div class="row"><button class="btn danger" id="rs">Usuń postęp</button></div></div><p class="hint">Klucz zapisu: ${KEY}. Wersja danych: ${esc(DATA.version)}.</p>`;
  $('#ex').onclick = () => { const b = new Blob([JSON.stringify(S)], { type: 'application/json' }); const a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = 'przyimki-' + K.dayStr(T0()) + '.json'; a.click(); };
  $('#im').onchange = e => { const f = e.target.files[0]; if (!f) return; const r = new FileReader(); r.onload = () => { try { const s = JSON.parse(r.result); if (!s || !s.v1 || !s.t) throw 0; S = s; save(); toast('Wczytano'); setView('home'); } catch (x) { toast('To nie jest kopia tego kursu'); } }; r.readAsText(f); };
  $('#rs').onclick = () => { if (confirm('Usunąć cały postęp?')) { S = K.newState(); save(); setView('home'); } };
}

/* ---------- boot ---------- */
function applyTheme() { const t = (S.settings && S.settings.theme) || 'auto'; if (t === 'auto') document.documentElement.removeAttribute('data-theme'); else document.documentElement.setAttribute('data-theme', t); }
S = load(); applyTheme();
$('#bHome').onclick = () => setView('home');
document.querySelectorAll('[data-go]').forEach(b => b.onclick = () => setView(b.dataset.go));
$('#bTheme').onclick = () => { const o = ['auto', 'light', 'dark']; S.settings.theme = o[(o.indexOf(S.settings.theme || 'auto') + 1) % 3]; applyTheme(); save(); toast('Tryb: ' + S.settings.theme); };
document.addEventListener('keydown', e => { if (e.key === 'Enter' && fb && view === 'session') { const nx = $('#nx'); if (nx && document.activeElement !== nx) { e.preventDefault(); nx.click(); } } });
window.__app = { get S() { return S; }, X, K, setView, render: () => render(), save, reload: () => { S = load(); } };
render();
})();

'use strict';

/* ---------- strings ---------- */
const T = {
ar: {
  dir:'rtl', title:'محرك إليوت — Claude', langBtn:'English', beginner:'مبتدئ', pro:'محترف',
  dataDate:'تاريخ البيانات', generated:'وقت التوليد (UTC)', logRows:'صفوف السجل', headHash:'بصمة رأس السجل', fingerprint:'بصمة المحرك',
  stale:'البيانات متأخرة — قد يكون التحديث التلقائي فشل', loading:'جارٍ التحميل…', loadingSym:'جارٍ تحميل ملف الرمز…', loadFail:'تعذّر تحميل البيانات', noChartLib:'تعذّر تحميل مكتبة الشارت',
  tabs:{screener:'الفرز',matrix:'المصفوفة',symbol:'الرمز',signals:'الإشارات',about:'عن المحرك'},
  symbol:'الرمز', sector:'القطاع', frame:'الفريم', count:'العد الحالي', summary:'الخلاصة', pattern:'النمط', waveNow:'الموجة الحالية', state:'الحالة', direction:'الاتجاه',
  entry:'الدخول', t1:'الهدف 1', t2:'الهدف 2', stop:'الوقف', invalidation:'مستوى الإبطال', confidence:'الثقة', lastUpdate:'آخر تحديث', conflict:'تعارض', trigger:'سعر التفعيل', rr:'العائد/المخاطرة',
  all:'الكل', search:'بحث بالرمز', minRr:'أدنى عائد/مخاطرة', updatedAfter:'محدَّث من تاريخ', onlySignals:'إعدادات الموجة 3 فقط (لديها إشارة)', reset:'مسح الفلاتر', rows:'صفوف', noRows:'لا توجد صفوف مطابقة',
  frames:{weekly:'أسبوعي',daily:'يومي',hourly:'ساعة',m15:'15 دقيقة'}, framesShort:{weekly:'أ',daily:'ي',hourly:'س',m15:'15د'},
  degrees:{Primary:'رئيسية',Intermediate:'متوسطة',Minor:'صغرى',Minute:'دقيقة'},
  states:{Candidate:'مرشّح',Confirmed:'مؤكد',Invalidated:'مُبطَل'},
  dirs:{up:'صاعد',down:'هابط',neutral:'محايد'}, dirF:{up:'صاعدة',down:'هابطة',neutral:'محايدة'},
  patterns:{impulse:'دافعة',diagonal:'قطرية',zigzag:'زجزاج',flat:'مسطحة',triangle:'مثلث',wxy:'مركبة WXY',wxyxz:'مركبة WXYXZ'},
  subs:{regular:'عادية',expanded:'ممتدة',running:'جارية',contracting:'متقلّص',expanding:'متّسع',truncated:'مبتورة',barrier:'حاجز'},
  complete:'مكتمل', noCount:'لا يوجد عد صالح الآن',
  sInWave:(w,d)=>`في الموجة (${w}) ${d}`, sComplete:(p,d)=>`اكتمل نمط ${p} — المتوقع الآن حركة ${d}`,
  sAbove:v=>` — يبطل العد إذا تجاوز السعر ${v}`, sBelow:v=>` — يبطل العد إذا نزل السعر تحت ${v}`,
  sigState:{setup:'إعداد (ينتظر الإغلاق)','confirmed':'مؤكدة','in trade':'في الصفقة'},
  conflictTip:d=>`يعارض الفريم الأعلى (${d})`, conflictsPer:'عدد التعارضات', matrixNote:'السهم = اتجاه الموجة الجارية. اضغط خلية لفتح الرمز.',
  histLabels:'كل نهايات الموجات السابقة', now:'الآن', timeTravel:'ماذا قال المحرك يوم X؟', date:'التاريخ', time:'الوقت (نيويورك)', show:'اعرض',
  noLogBefore:d=>`لا سجل قبل ${d}`, asOf:x=>`كما قاله المحرك حتى ${x}`, saidAt:'قاله في', invalidatedAt:t=>`أُبطل هذا العد في ${t}`, completedAt:t=>`اكتمل هذا النمط في ${t}`,
  last15:'آخر 15 حدثًا حتى التاريخ', event:'الحدث', reason:'السبب (نص المحرك)', issued:'وقت القول', price:'السعر', label:'الموجة',
  kinds:{STATE:'حالة أول السجل',COUNT_UPDATE:'تحديث العد',COUNT_INVALIDATED:'إبطال العد',PATTERN_COMPLETE:'اكتمال النمط',WAVE_CONFIRMED:'تثبيت نهاية موجة',SIGNAL_SETUP:'إعداد إشارة',SIGNAL_CONFIRMED:'تأكيد إشارة',SIGNAL_ENTRY:'دخول',SIGNAL_VOID:'إشارة لاغية',SIGNAL_RESULT:'نتيجة إشارة',SIGNAL_CANCELLED:'إلغاء إشارة'},
  pineCopy:'نسخ إلى Pine', pineTip:'ينسخ سطرًا يُلصق في مؤشر EWC على TradingView (الوضع B)', pineDone:'نُسخ — الصقه في إعدادات المؤشر «Engine count line».',
  altHigher:'بديل أعلى ثقة الآن، لكن العد الأساسي لا يتغير إلا بحدث مُعلن (كسر الإبطال أو اكتمال النموذج) — هذا ما يمنع إعادة الرسم.',
  why:'لماذا هذا العد', rules:'القواعد الصارمة المتحققة', ratios:'نسب فيبوناتشي', parts:'أجزاء الدرجة', nearest:'أقرب بديل', top3:'أعلى 3 عدّات', none:'لا يوجد',
  partNames:{fib:'فيبوناتشي',alternation:'التناوب',time:'الزمن',momentum:'الزخم',structure:'البنية',prior:'الأسبقية',coverage:'التغطية'},
  chartNote:'الدائرة = نقطة مثبّتة · المربع البرتقالي مع «؟» = نقطة مرشّحة قد تتحرك · الخط الأحمر المتقطع = الإبطال · الرمادي = أبطله المحرك لاحقًا.',
  before:'بعض نقاط العد أقدم من بداية الشارت ولا تظهر.', invBreached:'إبطال (كُسر)', noBars:'لا توجد شموع حتى هذا التاريخ',
  outcome:'النتيجة', outcomes:{win:'ربح',loss:'خسارة',void:'لاغية',open:'مفتوحة','pending entry':'بانتظار الدخول'}, inWindow:'نافذة القياس', inside:'داخلها', outside:'خارجها',
  setupTime:'وقت الإعداد', entryTime:'وقت الدخول', exitTime:'وقت الخروج', exit:'سعر الخروج', R:'النتيجة R', more:'عرض المزيد',
  results:'ملخص النتائج', coverage:'التغطية لكل فريم', bars:'شموع', validPct:'٪ شموع بعد صالح', endPct:'٪ رموز بعد صالح في النهاية', minimum:'الحد الأدنى', pass:'ناجح', fail:'راسب', minSignals:'حد الإشارات (20)',
  metrics:'المقاييس لكل فريم وجهة', byYear:'حسب السنة', side:'الجهة', year:'السنة', sides:{all:'الكل',up:'صاعدة',down:'هابطة'},
  m:{signals:'إشارات',closed:'مغلقة',wins:'رابحة',losses:'خاسرة',void:'لاغية',open:'مفتوحة',t1_hit_pct:'٪ بلوغ الهدف 1',mean_R:'متوسط R',total_R:'مجموع R',max_dd_R:'أقصى تراجع R'},
  tests:'الاختبارات', cutTest:'اختبار عدم إعادة الرسم (قصّ البيانات)', cutVal:(s,f,x)=>`${s} سلسلة، ${f} إخفاق، شموع مضافة: ${x}`, audit:'تدقيق القواعد', auditVal:(n,v)=>`${n} عدًّا دُقّق، ${v} مخالفة`, chain:'فحص سلسلة السجل', ok:'سليم', broken:'مكسور',
  weeklyOnly:'للعرض فقط — لا يُقاس', m15Only:'يُقاس على النافذة الحية فقط',
  about:`<h2>الطريقة</h2><ul>
<li><b>نقاط الانعطاف السببية:</b> زجزاج مبني على ATR، ولا تُعرف نقطة الانعطاف إلا من الإغلاق الذي يؤكدها، لا قبله.</li>
<li><b>قواعد صارمة:</b> العد الذي يخالف قاعدة إليوت لا يُقبل.</li>
<li><b>الدرجات:</b> أسبوعي رئيسية ①②③ ⒶⒷⒸ، يومي متوسطة (1)(2)(3)، ساعة صغرى 1 2 3، 15 دقيقة i ii iii.</li>
<li><b>سجل مختوم:</b> كل ما يقوله المحرك يُكتب في سجل بسلسلة SHA-256، فلا يتغير الماضي دون أن ينكشف.</li>
<li><b>إشارة الموجة 3:</b> الدخول عند افتتاح الشمعة التالية لأول إغلاق يتجاوز نهاية الموجة 1؛ الوقف = نهاية الموجة 2؛ الهدف 1 = نهاية 2 + 100% من طول 1؛ الهدف 2 = نهاية 2 + 161.8% من طول 1.</li></ul>
<p class="note">R = الربح أو الخسارة مقاسًا بحجم المخاطرة (المسافة من الدخول إلى الوقف).</p>`
},
en: {
  dir:'ltr', title:'Elliott Engine — Claude', langBtn:'العربية', beginner:'Beginner', pro:'Professional',
  dataDate:'Data date', generated:'Generated (UTC)', logRows:'Log rows', headHash:'Log head hash', fingerprint:'Engine fingerprint',
  stale:'Data is stale — the automatic update may have failed', loading:'Loading…', loadingSym:'Loading symbol file…', loadFail:'Could not load data', noChartLib:'Chart library failed to load',
  tabs:{screener:'Screener',matrix:'Matrix',symbol:'Symbol',signals:'Signals',about:'About'},
  symbol:'Symbol', sector:'Sector', frame:'Frame', count:'Current count', summary:'Summary', pattern:'Pattern', waveNow:'Wave now', state:'State', direction:'Direction',
  entry:'Entry', t1:'T1', t2:'T2', stop:'Stop', invalidation:'Invalidation', confidence:'Confidence', lastUpdate:'Last update', conflict:'Conflict', trigger:'Trigger', rr:'Reward/risk',
  all:'All', search:'Symbol search', minRr:'Min reward/risk', updatedAfter:'Updated on/after', onlySignals:'Wave-3 setups only (has a signal)', reset:'Clear filters', rows:'rows', noRows:'No matching rows',
  frames:{weekly:'Weekly',daily:'Daily',hourly:'Hourly',m15:'15 min'}, framesShort:{weekly:'W',daily:'D',hourly:'H',m15:'15m'},
  degrees:{Primary:'Primary',Intermediate:'Intermediate',Minor:'Minor',Minute:'Minute'},
  states:{Candidate:'Candidate',Confirmed:'Confirmed',Invalidated:'Invalidated'},
  dirs:{up:'Up',down:'Down',neutral:'Neutral'}, dirF:{up:'up',down:'down',neutral:'neutral'},
  patterns:{impulse:'impulse',diagonal:'diagonal',zigzag:'zigzag',flat:'flat',triangle:'triangle',wxy:'WXY',wxyxz:'WXYXZ'},
  subs:{regular:'regular',expanded:'expanded',running:'running',contracting:'contracting',expanding:'expanding',truncated:'truncated',barrier:'barrier'},
  complete:'complete', noCount:'No valid count right now',
  sInWave:(w,d)=>`In wave (${w}), heading ${d}`, sComplete:(p,d)=>`The ${p} pattern is complete — the next move expected is ${d}`,
  sAbove:v=>` — the count fails if price goes above ${v}`, sBelow:v=>` — the count fails if price goes below ${v}`,
  sigState:{setup:'Setup (awaiting close)','confirmed':'Confirmed','in trade':'In trade'},
  conflictTip:d=>`Disagrees with the higher frame (${d})`, conflictsPer:'Conflicts', matrixNote:'Arrow = direction of the wave in progress. Click a cell to open the symbol.',
  histLabels:'All past wave ends', now:'Now', timeTravel:'What did the engine say on day X?', date:'Date', time:'Time (New York)', show:'Show',
  noLogBefore:d=>`No log before ${d}`, asOf:x=>`As the engine said it up to ${x}`, saidAt:'Said at', invalidatedAt:t=>`This count was invalidated at ${t}`, completedAt:t=>`This pattern completed at ${t}`,
  last15:'Last 15 events up to the date', event:'Event', reason:'Reason (engine text)', issued:'Said at', price:'Price', label:'Wave',
  kinds:{STATE:'State at log start',COUNT_UPDATE:'Count update',COUNT_INVALIDATED:'Count invalidated',PATTERN_COMPLETE:'Pattern complete',WAVE_CONFIRMED:'Wave end fixed',SIGNAL_SETUP:'Signal setup',SIGNAL_CONFIRMED:'Signal confirmed',SIGNAL_ENTRY:'Entry',SIGNAL_VOID:'Signal void',SIGNAL_RESULT:'Signal result',SIGNAL_CANCELLED:'Signal cancelled'},
  pineCopy:'Copy for Pine', pineTip:'Copies a line to paste into the EWC indicator on TradingView (mode B)', pineDone:'Copied — paste it into the indicator setting "Engine count line".',
  altHigher:'An alternative has higher confidence now, but the primary count changes only at an announced event (invalidation crossed or pattern complete) — this is what prevents repainting.',
  why:'Why this count', rules:'Strict rules met', ratios:'Fibonacci ratios', parts:'Score parts', nearest:'Nearest alternative', top3:'Top 3 counts', none:'None',
  partNames:{fib:'Fibonacci',alternation:'Alternation',time:'Time',momentum:'Momentum',structure:'Structure',prior:'Prior',coverage:'Coverage'},
  chartNote:'Circle = fixed point · orange square with "?" = candidate point that may still move · red dashed line = invalidation · grey = later invalidated by the engine.',
  before:'Some count points are older than the chart and are not shown.', invBreached:'Invalidation (breached)', noBars:'No bars up to this date',
  outcome:'Outcome', outcomes:{win:'Win',loss:'Loss',void:'Void',open:'Open','pending entry':'Pending entry'}, inWindow:'Scored window', inside:'Inside', outside:'Outside',
  setupTime:'Setup time', entryTime:'Entry time', exitTime:'Exit time', exit:'Exit', R:'R', more:'Show more',
  results:'Results summary', coverage:'Coverage per frame', bars:'Bars', validPct:'% bars with a valid count', endPct:'% symbols valid at end', minimum:'Minimum', pass:'Pass', fail:'Fail', minSignals:'Signal minimum (20)',
  metrics:'Metrics per frame and side', byYear:'By year', side:'Side', year:'Year', sides:{all:'All',up:'Up',down:'Down'},
  m:{signals:'Signals',closed:'Closed',wins:'Wins',losses:'Losses',void:'Void',open:'Open',t1_hit_pct:'T1 hit %',mean_R:'Mean R',total_R:'Total R',max_dd_R:'Max drawdown R'},
  tests:'Tests', cutTest:'Repaint test (data cut)', cutVal:(s,f,x)=>`${s} series, ${f} failures, extra bars: ${x}`, audit:'Rule audit', auditVal:(n,v)=>`${n} counts audited, ${v} violations`, chain:'Log chain check', ok:'OK', broken:'Broken',
  weeklyOnly:'Display only — not scored', m15Only:'Scored on the live window only',
  about:`<h2>Method</h2><ul>
<li><b>Causal pivots:</b> an ATR zigzag; a pivot is known only from the close that confirms it, never earlier.</li>
<li><b>Strict rules:</b> a count that breaks an Elliott rule is rejected.</li>
<li><b>Degrees:</b> weekly Primary ①②③ ⒶⒷⒸ, daily Intermediate (1)(2)(3), hourly Minor 1 2 3, 15m Minute i ii iii.</li>
<li><b>Sealed log:</b> everything the engine says is written to a SHA-256 chained log, so the past cannot change unnoticed.</li>
<li><b>Wave-3 signal:</b> entry at the next open after the first close beyond the wave-1 end; stop = wave-2 end; T1 = w2 + 100% of w1; T2 = w2 + 161.8% of w1.</li></ul>
<p class="note">R = profit or loss measured in units of the initial risk (entry to stop).</p>`
}};

const FRAMES = ['weekly','daily','hourly','m15'];

/* ---------- state ---------- */
const S = {
  lang: store('lang') === 'en' ? 'en' : 'ar',
  mode: store('mode') === 'pro' ? 'pro' : 'beginner',
  tab: 'screener', sym: 'SPY', frame: 'daily', hist: false, asof: null,
  meta: null, screener: null, signals: null, results: null, symCache: {},
  sort: {key:'symbol', asc:true},
  f: {q:'', sector:'', frame:'daily', state:'', pattern:'', wave:'', rr:'', after:'', sig:false},
  sf: {q:'', frame:'', dir:'', outcome:'', win:'', limit:200}
};
let chart = null;

function store(k, v) {
  try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; }
}
const L = () => T[S.lang];
const pro = () => S.mode === 'pro';
const $ = (s, el) => (el || document).querySelector(s);
const main = () => $('#main');
const esc = v => String(v).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const has = v => v !== null && v !== undefined && v !== '';
const fmt = (v, d = 2) => has(v) ? Number(v).toLocaleString('en-US', {maximumFractionDigits: d}) : '—';
const num = (v, d) => `<span class="num">${fmt(v, d)}</span>`;
const iso = v => '\u2066' + v + '\u2069'; // keep dates left-to-right inside Arabic text
const txt = v => has(v) ? esc(v) : '—';
const ltr = v => has(v) ? `<span class="ltr">${esc(v)}</span>` : '—';
const pick = (map, k) => has(k) ? esc(map[k] || k) : '—';
const dirSpan = d => has(d) ? `<span class="${esc(d)}">${{up:'▲',down:'▼',neutral:'◆'}[d] || ''} ${pick(L().dirs, d)}</span>` : '—';
const waveText = w => w === 'complete' ? L().complete : w;
const option = (v, label, sel) => `<option value="${esc(v)}"${v === sel ? ' selected' : ''}>${esc(label)}</option>`;
const table = (head, rows, cls = '') => `<table class="${cls}"><thead><tr>${head.map(h => `<th>${h}</th>`).join('')}</tr></thead><tbody>${rows.join('')}</tbody></table>`;
const tr = cells => `<tr>${cells.map(c => `<td>${c}</td>`).join('')}</tr>`;

async function getJson(path) {
  const r = await fetch(path, {cache: 'no-cache'});
  if (!r.ok) throw new Error(path + ' ' + r.status);
  return r.json();
}

/* one plain sentence for a row / state */
function sentence(x) {
  const l = L(), wave = x.wave_now, dir = x.direction || (x.d === 1 ? 'up' : x.d === -1 ? 'down' : 'neutral');
  if (!has(wave) || x.count === 'no valid count' || x.state === 'Invalidated') return l.noCount;
  const d = x.direction || (wave === 'complete' ? (x.d === 1 ? 'down' : x.d === -1 ? 'up' : 'neutral') : dir);
  let s = wave === 'complete' ? l.sComplete(l.patterns[x.pattern] || x.pattern || '—', l.dirF[d])
    : l.sInWave(String(wave).replace(/^\((.*)\)$/, '$1'), l.dirF[d]);
  const inv = x.invalidation !== undefined ? x.invalidation : x.inval;
  if (has(inv)) s += (x.inval_side === 'above' ? l.sAbove : l.sBelow)(fmt(inv));
  return s;
}

/* ---------- header, tabs, banner ---------- */
function nyToday() {
  return new Intl.DateTimeFormat('en-CA', {timeZone:'America/New_York', year:'numeric', month:'2-digit', day:'2-digit'}).format(new Date());
}
function weekdaysBehind(from, to) {
  const d = new Date(from + 'T00:00:00Z'), end = new Date(to + 'T00:00:00Z');
  let n = 0;
  while (d < end && n < 1000) {
    d.setUTCDate(d.getUTCDate() + 1);
    const w = d.getUTCDay();
    if (w !== 0 && w !== 6) n++;
  }
  return n;
}
function renderChrome() {
  const l = L(), m = S.meta;
  document.documentElement.lang = S.lang;
  document.documentElement.dir = l.dir;
  document.title = l.title;
  const stale = $('#stale');
  const day = m && m.data_last && m.data_last.daily;
  stale.hidden = !(S.metaFailed || (m && (!day || weekdaysBehind(day, nyToday()) > 3)));
  stale.textContent = l.stale;
  const item = (k, v) => `<span>${k}: <b class="ltr">${has(v) ? esc(v) : '—'}</b></span>`;
  $('#header').innerHTML = `<div><h1>${l.title}</h1><div class="meta">
    ${item(l.dataDate, day)}${item(l.generated, m && m.generated_utc)}
    ${pro() ? item(l.logRows, m && fmt(m.log_rows)) + item(l.headHash, m && m.head_hash && m.head_hash.slice(0, 12)) + item(l.fingerprint, m && m.engine_fingerprint && m.engine_fingerprint.slice(0, 12)) : ''}
    </div></div>
    <div class="toggles"><span class="seg">
      <button data-mode="beginner" class="${pro() ? '' : 'on'}">${l.beginner}</button>
      <button data-mode="pro" class="${pro() ? 'on' : ''}">${l.pro}</button></span>
      <button id="langBtn">${l.langBtn}</button></div>`;
  $('#tabs').innerHTML = Object.keys(l.tabs).map(k => `<button data-tab="${k}" class="${S.tab === k ? 'on' : ''}">${l.tabs[k]}</button>`).join('');
  $('#header').querySelectorAll('[data-mode]').forEach(b => b.onclick = () => { S.mode = b.dataset.mode; store('mode', S.mode); render(); });
  $('#langBtn').onclick = () => { S.lang = S.lang === 'ar' ? 'en' : 'ar'; store('lang', S.lang); render(); };
  $('#tabs').querySelectorAll('button').forEach(b => b.onclick = () => go(b.dataset.tab));
}

/* ---------- routing ---------- */
function go(tab, sym, frame) {
  let h = '#' + tab;
  if (tab === 'symbol') h += '/' + encodeURIComponent(sym || S.sym) + '/' + (frame || S.frame);
  if (location.hash === h) render(); else location.hash = h;
}
function readHash() {
  const p = location.hash.slice(1).split('/');
  S.tab = T.ar.tabs[p[0]] ? p[0] : 'screener';
  if (S.tab === 'symbol') {
    const sym = p[1] ? decodeURIComponent(p[1]) : S.sym;
    const frame = FRAMES.includes(p[2]) ? p[2] : S.frame;
    if (sym !== S.sym || frame !== S.frame) S.asof = null;
    S.sym = sym; S.frame = frame;
  }
}
function dropChart() { if (chart) { chart.remove(); chart = null; } }

function render() {
  dropChart();
  renderChrome();
  if (!S.screener && S.tab !== 'about') {
    main().innerHTML = `<div class="card">${S.loadFailed ? L().loadFail : L().loading}</div>`;
    return;
  }
  ({screener: viewScreener, matrix: viewMatrix, symbol: viewSymbol, signals: viewSignals, about: viewAbout})[S.tab]();
}

/* ---------- screener ---------- */
function viewScreener() {
  const l = L(), f = S.f;
  const uniq = k => [...new Set(S.screener.map(r => r[k]).filter(has))].sort();
  const ORDER = ['①','②','③','④','⑤','Ⓐ','Ⓑ','Ⓒ','Ⓓ','Ⓔ','Ⓦ','Ⓧ','Ⓨ','Ⓩ','(1)','(2)','(3)','(4)','(5)','(A)','(B)','(C)','(D)','(E)','(W)','(X)','(Y)','(Z)',
    '1','2','3','4','5','A','B','C','D','E','W','X','Y','Z','i','ii','iii','iv','v','a','b','c','d','e','w','x','y','z','complete'];
  const waveList = fr => [...new Set(S.screener.filter(r => !fr || r.frame === fr).map(r => r.wave_now).filter(has))]
    .sort((a, b) => (ORDER.indexOf(a) + 1 || 999) - (ORDER.indexOf(b) + 1 || 999));
  const sel = (id, label, values, names) => `<label>${label}<select data-f="${id}">${option('', l.all, f[id])}${values.map(v => option(v, names ? names[v] || v : v, f[id])).join('')}</select></label>`;
  main().innerHTML = `<div class="card filters">
    <label>${l.search}<input type="search" data-f="q" value="${esc(f.q)}" dir="ltr"></label>
    ${sel('sector', l.sector, uniq('sector'))}
    ${sel('frame', l.frame, FRAMES, l.frames)}
    ${sel('state', l.state, ['Candidate','Confirmed','Invalidated'], l.states)}
    ${sel('pattern', l.pattern, uniq('pattern'), l.patterns)}
    ${sel('wave', l.waveNow, waveList(f.frame), {complete: l.complete})}
    <label>${l.minRr}<input type="number" step="0.1" min="0" data-f="rr" value="${esc(f.rr)}" dir="ltr"></label>
    <label>${l.updatedAfter}<input type="date" data-f="after" value="${esc(f.after)}"></label>
    <label class="chk"><input type="checkbox" data-f="sig"${f.sig ? ' checked' : ''}>${l.onlySignals}</label>
    <button id="clear">${l.reset}</button></div>
    <p class="note" id="nrows"></p><div class="scroll" id="tbl"></div>`;
  main().querySelectorAll('[data-f]').forEach(el => el.oninput = () => {
    f[el.dataset.f] = el.type === 'checkbox' ? el.checked : el.value;
    drawScreener();
  });
  $('#clear').onclick = () => { S.f = {q:'', sector:'', frame:'', state:'', pattern:'', wave:'', rr:'', after:'', sig:false}; render(); };
  drawScreener();
}

function screenerColumns() {
  const l = L();
  const col = (key, title, cell, val, cls) => ({key, title, cell, val: val || (r => r[key]), cls});
  const n = k => col(k, l[k], r => num(r[k]));
  const symbol = col('symbol', l.symbol, r => `<b class="ltr">${esc(r.symbol)}</b>`);
  const frame = col('frame', l.frame, r => pick(l.frames, r.frame), r => FRAMES.indexOf(r.frame));
  const dir = col('direction', l.direction, r => dirSpan(r.direction));
  const update = col('last_update', l.lastUpdate, r => ltr(r.last_update));
  const flag = col('conflict', l.conflict, r => r.conflict ? `<span class="flag" title="${esc(l.conflictTip(l.dirs[r.higher_dir] || '—'))}">⚠</span>` : '', r => r.conflict ? 1 : 0);
  if (!pro()) return [symbol, frame, col('summary', l.summary, r => esc(sentence(r)), r => String(r.wave_now), 'wrap'), dir, n('t1'), n('stop'), update, flag];
  return [symbol, frame,
    col('count', l.count, r => `<b>${pick(l.patterns, r.pattern)}${r.sub ? ' ' + pick(l.subs, r.sub) : ''} · ${has(r.wave_now) ? esc(waveText(r.wave_now)) : '—'}</b><div class="code">${txt(r.count)}</div>`, r => (r.pattern || '') + r.wave_now, 'wrap'),
    col('state', l.state, r => pick(l.states, r.state)), dir, n('entry'), n('t1'), n('t2'), n('stop'), n('rr'), n('invalidation'),
    col('confidence', l.confidence, r => num(r.confidence, 0)), update, flag];
}

function drawScreener() {
  const l = L(), f = S.f, q = f.q.trim().toUpperCase();
  const rows = S.screener.filter(r =>
    (!q || r.symbol.toUpperCase().includes(q) || String(r.name).toUpperCase().includes(q)) &&
    (!f.sector || r.sector === f.sector) && (!f.frame || r.frame === f.frame) &&
    (!f.state || r.state === f.state) && (!f.pattern || r.pattern === f.pattern) &&
    (!f.wave || r.wave_now === f.wave) && (!f.sig || r.signal) &&
    (f.rr === '' || (has(r.rr) && r.rr >= Number(f.rr))) &&
    (!f.after || (r.last_update || '').slice(0, 10) >= f.after));
  const cols = screenerColumns();
  const sc = cols.find(c => c.key === S.sort.key) || cols[0];
  rows.sort((a, b) => {
    const x = sc.val(a), y = sc.val(b);
    if (!has(x) || !has(y)) return has(x) ? -1 : has(y) ? 1 : 0; // nulls last
    const d = typeof x === 'number' ? x - y : String(x).localeCompare(String(y));
    return S.sort.asc ? d : -d;
  });
  $('#nrows').textContent = `${rows.length} ${l.rows}`;
  $('#tbl').innerHTML = rows.length ? `<table><thead><tr>${cols.map(c => `<th class="sort" data-k="${c.key}">${c.title}${S.sort.key === c.key ? (S.sort.asc ? ' ↑' : ' ↓') : ''}</th>`).join('')}</tr></thead><tbody>${
    rows.map(r => `<tr class="click" tabindex="0" data-s="${esc(r.symbol)}" data-fr="${r.frame}">${cols.map(c => `<td class="${c.cls || ''}">${c.cell(r)}</td>`).join('')}</tr>`).join('')}</tbody></table>`
    : `<p class="card">${l.noRows}</p>`;
  $('#tbl').querySelectorAll('th').forEach(th => th.onclick = () => {
    const k = th.dataset.k;
    S.sort = {key: k, asc: S.sort.key === k ? !S.sort.asc : true};
    drawScreener();
  });
  $('#tbl').querySelectorAll('tr.click').forEach(row => {
    row.onclick = () => go('symbol', row.dataset.s, row.dataset.fr);
    row.onkeydown = e => { if (e.key === 'Enter') row.onclick(); };
  });
}

/* ---------- matrix ---------- */
function viewMatrix() {
  const l = L(), map = {};
  S.screener.forEach(r => (map[r.symbol] = map[r.symbol] || {})[r.frame] = r);
  const syms = (S.meta && S.meta.symbols) || Object.keys(map);
  const counts = FRAMES.map(fr => `${l.frames[fr]}: <b class="num">${S.screener.filter(r => r.frame === fr && r.conflict).length}</b>`).join(' · ');
  const cell = (s, fr) => {
    const r = map[s] && map[s][fr];
    if (!r) return '<td>—</td>';
    let tip = sentence(r);
    if (r.conflict) tip += ' | ' + l.conflictTip(l.dirs[r.higher_dir] || '—');
    const arrow = {up:'▲', down:'▼', neutral:'◆'}[r.direction] || '';
    return `<td class="${esc(r.direction || '')}" data-s="${esc(s)}" data-fr="${fr}" title="${esc(tip)}"><span class="ltr">${has(r.wave_now) ? esc(r.wave_now === 'complete' ? '✓' : r.wave_now) : '—'}</span> <span class="${esc(r.direction || '')}">${arrow}</span>${r.conflict ? ' <span class="flag">⚠</span>' : ''}</td>`;
  };
  main().innerHTML = `<div class="card">${l.conflictsPer} ⚠ — ${counts}<p class="note">${l.matrixNote} ✓ = ${l.complete}</p></div>
    <div class="scroll">${table([l.symbol, ...FRAMES.map(f => l.frames[f])], syms.map(s => `<tr><th class="ltr">${esc(s)}</th>${FRAMES.map(fr => cell(s, fr)).join('')}</tr>`), 'matrix')}</div>`;
  main().querySelectorAll('td[data-s]').forEach(td => td.onclick = () => go('symbol', td.dataset.s, td.dataset.fr));
  main().querySelectorAll('table.matrix th.ltr').forEach(th => { th.classList.add('click'); th.onclick = () => go('symbol', th.textContent.trim(), 'daily'); });
}

/* ---------- symbol view ---------- */
function loadSym(sym) {
  if (!S.symCache[sym]) {
    S.symCache[sym] = getJson('data/sym/' + encodeURIComponent(sym) + '.json')
      .catch(e => { delete S.symCache[sym]; throw e; });
  }
  return S.symCache[sym];
}

function viewSymbol() {
  const l = L(), syms = (S.meta && S.meta.symbols) || [...new Set(S.screener.map(r => r.symbol))];
  main().innerHTML = `<div class="card filters">
    <label>${l.symbol}<select id="symSel" dir="ltr">${syms.map(s => option(s, s, S.sym)).join('')}</select></label>
    <span class="seg">${FRAMES.map(f => `<button data-fr="${f}" class="${S.frame === f ? 'on' : ''}">${l.frames[f]}</button>`).join('')}</span>
    <label class="chk"><input type="checkbox" id="hist"${S.hist ? ' checked' : ''}>${l.histLabels}</label>
    <button id="pineCopy" title="${l.pineTip}">${l.pineCopy}</button><span id="pineMsg" class="note"></span></div>
    <div id="symBody"><div class="card">${l.loadingSym}</div></div>`;
  $('#symSel').onchange = e => go('symbol', e.target.value, S.frame);
  main().querySelectorAll('[data-fr]').forEach(b => b.onclick = () => go('symbol', S.sym, b.dataset.fr));
  $('#hist').onchange = e => { S.hist = e.target.checked; render(); };
  const want = S.sym + '/' + S.frame;
  loadSym(S.sym).then(d => {
    if (S.tab !== 'symbol' || want !== S.sym + '/' + S.frame || !$('#symBody')) return;
    drawSymbol(d);
    const st = d.frames[S.frame] && d.frames[S.frame].state, btn = $('#pineCopy');
    if (btn) btn.onclick = () => {
      const line = pineLine(S.sym, S.frame, st), msg = $('#pineMsg');
      const done = () => { if (msg) msg.textContent = L().pineDone; };
      if (navigator.clipboard) navigator.clipboard.writeText(line).then(done, () => { if (msg) msg.textContent = line; });
      else if (msg) msg.textContent = line;
    };
  }).catch(() => { const b = $('#symBody'); if (b) b.innerHTML = `<div class="card">${L().loadFail}</div>`; });
}

/* one line for the Pine indicator, mode B: EWC|SYM|frame|code|wave|label~time~price,...|inval~x|trigger~x|stop~x|t1~x|t2~x */
function pineLine(sym, fr, st) {
  if (!st || !st.points || !st.points.length) return 'EWC|' + sym + '|' + fr + '|none|none|';
  const code = String(st.count || '').split(' | ')[0].split(' ')[0];
  const pts = st.points.map(p => `${p.label}~${p.time}~${p.price}`).join(',');
  const a = (st.active || [])[0] || {};
  const v = x => (x === null || x === undefined) ? '' : x;
  return ['EWC', sym, fr, code, st.wave_now || '', pts, 'inval~' + v(st.inval), 'trigger~' + v(a.trigger), 'stop~' + v(a.stop),
          't1~' + v(a.t1), 't2~' + v(a.t2)].join('|');
}

/* what the log said up to X (no hindsight) */
function replay(fd, x) {
  const rows = fd.timeline.filter(r => r.t <= x);
  let i = -1;
  rows.forEach((r, k) => { if (r.kind === 'STATE' || r.kind === 'COUNT_UPDATE') i = k; });
  const count = i >= 0 ? rows[i] : null;
  const after = i >= 0 ? rows.slice(i + 1).filter(r => r.kind === 'COUNT_INVALIDATED' || r.kind === 'PATTERN_COMPLETE') : [];
  const sig = new Map();
  rows.forEach(r => {
    if (!r.kind.startsWith('SIGNAL_')) return;
    const key = [r.stop, r.t1, r.t2].join('|');
    const state = {SIGNAL_SETUP:'setup', SIGNAL_CONFIRMED:'confirmed', SIGNAL_ENTRY:'in trade'}[r.kind];
    if (state) sig.set(key, Object.assign({}, sig.get(key), r, {state}));
    else sig.delete(key);
  });
  return {rows, count, after, active: [...sig.values()]};
}

/* bars whose close was already known at X */
function barsUpTo(bars, frame, x) {
  const day = x.slice(0, 10);
  if (frame === 'daily') return bars.filter(b => b[0] <= day);
  if (frame === 'weekly') return bars.filter(b => {
    const d = new Date(b[0] + 'T00:00:00Z');
    d.setUTCDate(d.getUTCDate() + (5 - d.getUTCDay()));
    return d.toISOString().slice(0, 10) <= day;
  });
  const len = frame === 'hourly' ? 60 : 15;
  return bars.filter(b => {
    const [h, m] = b[0].slice(11).split(':').map(Number);
    const end = Math.min(h * 60 + m + len, 16 * 60);
    const hm = String(Math.floor(end / 60)).padStart(2, '0') + ':' + String(end % 60).padStart(2, '0');
    return b[0].slice(0, 10) + ' ' + hm <= x;
  });
}

function drawSymbol(d) {
  const l = L(), fd = d.frames[S.frame], body = $('#symBody');
  if (!fd) { body.innerHTML = `<div class="card">${l.noCount}</div>`; return; }
  const meta = (S.meta && S.meta.frames && S.meta.frames[S.frame]) || {};
  const intraday = S.frame === 'hourly' || S.frame === 'm15';
  const x = S.asof;
  const rp = x ? replay(fd, x) : null;
  const logFrom = S.frame === 'm15' && fd.timeline.length ? fd.timeline[0].t.slice(0, 10) : meta.log_from;
  const last = fd.bars.length ? fd.bars[fd.bars.length - 1][0] : '';
  const note = S.frame === 'weekly' ? l.weeklyOnly : S.frame === 'm15' ? l.m15Only : '';

  body.innerHTML = `<div class="card"><h2><span class="ltr">${esc(d.symbol)}</span> — <span class="ltr">${esc(d.name)}</span></h2>
      <div class="mute">${txt(d.sector)} · ${l.frames[S.frame]} · ${pick(l.degrees, fd.degree)}${note ? ' · ' + note : ''}</div>
      ${x ? `<p class="warn">${esc(l.asOf(iso(x)))}</p>` : `<p class="big">${esc(sentence(S.screener.find(r => r.symbol === S.sym && r.frame === S.frame) || fd.state))}</p>`}
      <div class="chart" id="chart" dir="ltr"></div><p class="note">${l.chartNote}</p><p class="note" id="chartWarn"></p></div>
    <div class="card"><h2>${l.timeTravel}</h2><div class="filters">
      <label>${l.date}<input type="date" id="ttDate" max="${last.slice(0, 10)}" value="${x ? x.slice(0, 10) : ''}"></label>
      ${intraday ? `<label>${l.time}<input type="time" id="ttTime" value="${x ? x.slice(11) : '16:00'}"></label>` : ''}
      <button id="ttShow">${l.show}</button><button id="ttNow" class="${x ? '' : 'on'}">${l.now}</button></div>
      <div id="ttOut"></div></div>
    <div id="why"></div>`;

  $('#ttShow').onclick = () => {
    const day = $('#ttDate').value;
    if (!day) return;
    S.asof = day + ' ' + (intraday ? ($('#ttTime').value || '16:00') : '23:59');
    S.hist = true;
    render();
  };
  $('#ttNow').onclick = () => { S.asof = null; S.hist = false; render(); };

  if (x) {
    drawReplay(rp, logFrom);
    if (rp.count) drawWhyReplay(rp.count);
  } else {
    drawWhy(fd.state);
  }
  drawChart(fd, rp);
}

function drawReplay(rp, logFrom) {
  const l = L();
  let h = '';
  if (!rp.rows.length) h = `<p class="warn">${esc(l.noLogBefore(iso(logFrom || '—')))}</p>`;
  else {
    rp.after.forEach(r => h += `<p class="warn">${esc((r.kind === 'COUNT_INVALIDATED' ? l.invalidatedAt : l.completedAt)(iso(r.t)))}</p>`);
    const rows = rp.rows.slice(-15).reverse().map(r => {
      const extra = ['label','price','trigger','entry','stop','t1','t2','exit','R'].filter(k => has(r[k]))
        .map(k => `${k === 'label' ? l.label : k === 'R' ? 'R' : l[k] || k}: ${k === 'label' ? ltr(r[k]) : num(r[k])}`).join(' · ');
      return tr([ltr(r.t), pick(l.kinds, r.kind), pick(l.states, r.status), extra || '—'].concat(pro() ? [ltr(r.reason), num(r.seq, 0)] : []));
    });
    h += `<h3>${l.last15}</h3><div class="scroll">${table([l.issued, l.event, l.state, l.summary].concat(pro() ? [l.reason, '#'] : []), rows)}</div>`;
  }
  $('#ttOut').innerHTML = h;
}

function ratioHtml(ratios) {
  const e = Object.entries(ratios || {});
  return e.length ? e.map(([k, v]) => `<div class="kv">${ltr(k)}${num(v, 3)}</div>`).join('') : `<p class="mute">${L().none}</p>`;
}

function drawWhy(st) {
  const l = L(), alts = st.alts || [];
  const parts = Object.entries(st.parts || {});
  const dir = st.d === 1 ? 'up' : st.d === -1 ? 'down' : null;
  const row = S.screener.find(r => r.symbol === S.sym && r.frame === S.frame) || {};
  const kv = (k, v) => `<div class="kv"><span>${k}</span><span>${v}</span></div>`;
  const alt = (a, i) => `<div class="kv"><span>${i + 1}. ${pick(l.patterns, a.pattern)} · ${has(a.wave_now) ? esc(waveText(a.wave_now)) : '—'}</span><span>${l.confidence}: ${num(a.conf, 0)}</span></div>${pro() ? `<div class="code">${txt(a.count)}</div>` : ''}`;
  const top = [st].concat(alts).slice(0, 3);
  $('#why').innerHTML = `<h2>${l.why}</h2><div class="grid">
    <div class="card">${kv(l.pattern, pick(l.patterns, st.pattern) + (st.sub ? ' · ' + pick(l.subs, st.sub) : ''))}
      ${kv(l.direction, dirSpan(row.direction || dir))}
      ${kv(l.waveNow, has(st.wave_now) ? `<span class="ltr">${esc(waveText(st.wave_now))}</span>` : '—')}
      ${kv(l.confidence, num(st.conf, 0))}${kv(l.invalidation, num(st.inval))}
      ${(st.active || []).map(a => kv(l.state, pick(l.sigState, a.state)) + kv(l.trigger, num(a.trigger)) + kv(l.entry, num(a.entry)) + kv(l.stop, num(a.stop)) + kv(l.t1, num(a.t1)) + kv(l.t2, num(a.t2))).join('')}
      ${pro() ? `<div class="code">${txt(st.count)}</div>` : ''}</div>
    <div class="card"><h3>${l.rules}</h3>${st.rules && st.rules.length ? `<ul class="checks">${st.rules.map(r => `<li>${ltr(r)}</li>`).join('')}</ul>` : `<p class="mute">${l.none}</p>`}
      <h3>${l.ratios}</h3>${ratioHtml(st.ratios)}</div>
    ${pro() ? `<div class="card"><h3>${l.parts}</h3>${parts.length ? parts.map(([k, v]) => `<div class="bar"><span>${pick(l.partNames, k)}</span><i><span style="width:${Math.max(0, Math.min(1, v)) * 100}%"></span></i>${num(v)}</div>`).join('') : `<p class="mute">${l.none}</p>`}</div>` : ''}
    <div class="card"><h3>${l.nearest}</h3>${alts.some(a => (a.conf || 0) > (st.conf || 0)) ? `<p class="note">${l.altHigher}</p>` : ''}${alts[0] ? `<div>${pick(l.patterns, alts[0].pattern)} · ${has(alts[0].wave_now) ? ltr(waveText(alts[0].wave_now)) : '—'}</div>${pro() ? `<div class="code">${txt(alts[0].count)}</div>` : ''}${kv(l.confidence, num(alts[0].conf, 0))}${kv(l.invalidation, num(alts[0].inval))}` : `<p class="mute">${l.none}</p>`}
      <h3>${l.top3}</h3>${top.map(alt).join('')}</div></div>`;
}

function drawWhyReplay(c) {
  const l = L();
  const alts = c.alts || [];
  $('#why').innerHTML = `<div class="card"><h2>${l.why}</h2>
    <div class="kv"><span>${l.saidAt}</span>${ltr(c.t)}</div>
    <div class="kv"><span>${l.state}</span><span>${pick(l.states, c.status)}</span></div>
    <div class="kv"><span>${l.confidence}</span>${num(c.conf, 0)}</div>
    <div class="kv"><span>${l.invalidation}</span>${num(c.inval)}</div>
    <div class="code">${c.count === 'no valid count' ? esc(l.noCount) : txt(c.count)}</div>
    <h3>${l.top3}</h3><div class="code">1. ${txt(c.count)} | conf ${fmt(c.conf, 0)}</div>
    ${alts.slice(0, 2).map((a, i) => `<div class="code">${i + 2}. ${esc(a)}</div>`).join('') || `<p class="mute">${l.none}</p>`}</div>`;
}

/* ---------- chart ---------- */
function chartTime(t) {
  if (t.length <= 10) return t;
  return Date.UTC(+t.slice(0, 4), +t.slice(5, 7) - 1, +t.slice(8, 10), +t.slice(11, 13), +t.slice(14, 16)) / 1000;
}

function drawChart(fd, rp) {
  const l = L(), box = $('#chart'), x = S.asof;
  if (!window.LightweightCharts) { box.textContent = l.noChartLib; return; }
  const bars = x ? barsUpTo(fd.bars, S.frame, x) : fd.bars;
  if (!bars.length) { box.textContent = l.noBars; return; }
  const intraday = S.frame === 'hourly' || S.frame === 'm15';

  /* index of the bar holding time t; atClose = t is a bar-close time */
  const idx = (t, atClose) => {
    const key = intraday ? t : t.slice(0, 10);
    let lo = 0, hi = bars.length - 1, out = -1;
    while (lo <= hi) {
      const mid = (lo + hi) >> 1, b = bars[mid][0];
      if (intraday && atClose ? b < key : b <= key) { out = mid; lo = mid + 1; } else hi = mid - 1;
    }
    return out;
  };

  chart = LightweightCharts.createChart(box, {
    autoSize: true,
    layout: {background: {color: '#fff'}, textColor: '#17202a'},
    grid: {vertLines: {color: '#f0f2f4'}, horzLines: {color: '#f0f2f4'}},
    timeScale: {timeVisible: intraday, secondsVisible: false},
    rightPriceScale: {borderColor: '#dfe3e8'},
    crosshair: {mode: 0}
  });
  const candles = chart.addCandlestickSeries({upColor:'#2a9d6e', downColor:'#cf5349', borderVisible:false, wickUpColor:'#2a9d6e', wickDownColor:'#cf5349'});
  candles.setData(bars.map(b => ({time: chartTime(b[0]), open: b[1], high: b[2], low: b[3], close: b[4]})));

  /* current (or replayed) count */
  let points, inval, active, breached = false;
  if (x) {
    const c = rp.count;
    points = c ? (c.points || []).map((p, i, a) => Object.assign({}, p, {status: c.status === 'Candidate' && i === a.length - 1 && !rp.after.length ? 'candidate' : 'confirmed'})) : [];
    inval = c ? c.inval : null;
    breached = rp.after.some(r => r.kind === 'COUNT_INVALIDATED');
    active = rp.active;
  } else {
    points = fd.state.points || [];
    inval = fd.state.inval;
    active = fd.state.active || [];
  }

  const markers = [];
  const add = (i, m) => { if (i >= 0) markers.push(Object.assign({time: chartTime(bars[i][0])}, m)); };
  const side = (i, price) => i >= 0 && price >= (bars[i][2] + bars[i][3]) / 2 ? 'aboveBar' : 'belowBar';
  const line = new Map();
  let early = false;
  const currentKeys = new Set();
  points.forEach(p => {
    if (p.time < bars[0][0].slice(0, p.time.length)) { early = true; return; }
    const i = idx(p.time, false);
    if (i < 0) return;
    const cand = p.status === 'candidate';
    currentKeys.add(p.time + p.label);
    line.set(i, {time: chartTime(bars[i][0]), value: p.price, cand});
    add(i, {position: side(i, p.price), shape: cand ? 'square' : 'circle', color: cand ? '#e08a00' : '#12446b', text: p.label + (cand ? ' ?' : ''), size: 1.2});
  });
  const pts = [...line.entries()].sort((a, b) => a[0] - b[0]).map(e => e[1]);
  const addLine = (data, style, color) => {
    const s = chart.addLineSeries({color, lineWidth: 2, lineStyle: style, priceLineVisible: false, lastValueVisible: false, crosshairMarkerVisible: false});
    s.setData(data.map(p => ({time: p.time, value: p.value})));
  };
  if (pts.length > 1) {
    const tail = pts[pts.length - 1].cand;
    const solid = tail ? pts.slice(0, -1) : pts;
    if (solid.length > 1) addLine(solid, 0, '#12446b');
    if (tail) addLine(pts.slice(-2), 2, '#e08a00');
  }

  if (S.hist) {
    const groups = new Map();
    fd.labels.forEach(lb => {
      if (x && lb.issued > x) return;
      if (lb.time < bars[0][0].slice(0, lb.time.length)) return;
      if (currentKeys.has(lb.time + lb.label)) return;
      // grey only if the invalidation was already known at the viewed time (no hindsight in time travel)
      const grey = lb.status_later === 'invalidated' && (!x || (lb.status_time && lb.status_time <= x));
      const key = lb.time + '|' + lb.kind + '|' + grey;
      const g = groups.get(key) || {time: lb.time, kind: lb.kind, grey, names: new Set()};
      g.names.add(lb.label);
      groups.set(key, g);
    });
    groups.forEach(g => add(idx(g.time, false), {position: g.kind === 'H' ? 'aboveBar' : 'belowBar', shape: 'circle', color: g.grey ? '#aab1ba' : '#6a4c93', text: [...g.names].join('/'), size: 0.5}));
  }

  /* past signals */
  fd.signals.forEach(s => {
    if (s.entry_time && has(s.entry) && s.outcome !== 'void' && s.outcome !== 'pending entry' && (!x || s.entry_time <= x) && s.entry_time >= bars[0][0]) {
      const up = s.dir === 'up';
      add(idx(s.entry_time, true), {position: up ? 'belowBar' : 'aboveBar', shape: up ? 'arrowUp' : 'arrowDown', color: up ? '#137a4b' : '#b3372f', text: up ? '▲' : '▼'});
    }
    if (s.exit_time && (s.outcome === 'win' || s.outcome === 'loss') && (!x || s.exit_time <= x) && s.exit_time >= bars[0][0]) {
      const win = s.outcome === 'win';
      add(idx(s.exit_time, true), {position: s.dir === 'up' ? 'aboveBar' : 'belowBar', shape: 'circle', color: win ? '#137a4b' : '#b3372f', text: win ? '✓' : '✗', size: 0.6});
    }
  });
  markers.sort((a, b) => a.time < b.time ? -1 : a.time > b.time ? 1 : 0);
  candles.setMarkers(markers);

  /* price lines */
  const levels = [];
  const priceLine = (price, color, style, title) => {
    if (!has(price)) return;
    levels.push(price);
    candles.createPriceLine({price, color, lineStyle: style, lineWidth: 1, axisLabelVisible: true, title});
  };
  priceLine(inval, '#d0021b', 2, breached ? l.invBreached : l.invalidation);
  active.forEach(a => {
    priceLine(has(a.entry) ? a.entry : a.trigger, '#12446b', 0, has(a.entry) ? l.entry : l.trigger);
    priceLine(a.stop, '#8a5a00', 0, l.stop);
    priceLine(a.t1, '#137a4b', 0, l.t1);
    priceLine(a.t2, '#137a4b', 1, l.t2);
  });
  candles.applyOptions({autoscaleInfoProvider: original => {
    const r = original();
    if (r && r.priceRange) {
      const {minValue, maxValue} = r.priceRange, span = maxValue - minValue;
      levels.filter(v => v > minValue - span && v < maxValue + span).forEach(v => {
        r.priceRange.minValue = Math.min(r.priceRange.minValue, v);
        r.priceRange.maxValue = Math.max(r.priceRange.maxValue, v);
      });
    }
    return r;
  }});

  const n = bars.length;
  const first = points.length ? Math.max(0, idx(points[0].time, false)) : n - 200;
  const from = Math.max(0, Math.min(first - 20, n - 120));
  chart.timeScale().setVisibleLogicalRange({from, to: n + 6});
  $('#chartWarn').textContent = early ? l.before : '';
}

/* ---------- signals ---------- */
function viewSignals() {
  const l = L();
  if (!S.results || !S.signals) {
    main().innerHTML = `<div class="card">${l.loading}</div>`;
    if (!S.sigPromise) {
      S.sigPromise = Promise.all([getJson('data/results.json'), getJson('data/signals.json')])
        .then(([r, s]) => { S.results = r; S.signals = s; if (S.tab === 'signals') render(); })
        .catch(() => { S.sigPromise = null; if (S.tab === 'signals') main().innerHTML = `<div class="card">${L().loadFail}</div>`; });
    }
    return;
  }
  const R = S.results, f = S.sf, MIN = {daily: 60, hourly: 50};
  const keys = Object.keys(l.m);
  const metricCells = m => keys.map(k => num(m && m[k], k.endsWith('_R') ? 3 : 1));
  const frameName = fr => l.frames[fr] + (fr === 'weekly' ? ` <span class="mute">(${l.weeklyOnly})</span>` : fr === 'm15' ? ` <span class="mute">(${l.m15Only})</span>` : '');
  const gate = ok => ok === undefined ? '—' : `<span class="${ok ? 'up' : 'down'}">${ok ? '✓ ' + l.pass : '✗ ' + l.fail}</span>`;
  const cov = FRAMES.map(fr => {
    const c = R.coverage[fr] || {}, g = (R.gates || {})[fr] || {};
    return tr([frameName(fr), num(c.bars), num(c.valid_pct, 1), num(c.valid_end_pct, 1), has(MIN[fr]) ? `<span class="num">${MIN[fr]}%</span>` : '—', gate(g.coverage_ok), gate(g.signals_ok)]);
  });
  const sides = [];
  FRAMES.forEach(fr => ['all','up','down'].forEach(s => sides.push(tr([frameName(fr), l.sides[s], ...metricCells((R.signals[fr] || {})[s])]))));
  const years = [];
  FRAMES.forEach(fr => Object.entries(R.by_year[fr] || {}).forEach(([y, m]) => years.push(tr([frameName(fr), ltr(y), ...metricCells(m)]))));
  const t = R.tests || {};
  const okText = ok => `<span class="${ok ? 'up' : 'down'}">${ok ? '✓ ' + l.ok : '✗ ' + l.broken}</span>`;
  const kv = (k, v) => `<div class="kv"><span>${k}</span><span>${v}</span></div>`;
  const metricHead = keys.map(k => l.m[k]);

  main().innerHTML = `<h2>${l.results}</h2>
    <div class="card"><h3>${l.coverage}</h3><div class="scroll">${table([l.frame, l.bars, l.validPct, l.endPct, l.minimum, l.coverage, l.minSignals], cov)}</div></div>
    <div class="card"><h3>${l.metrics}</h3><div class="scroll">${table([l.frame, l.side, ...metricHead], sides)}</div></div>
    <div class="card"><h3>${l.byYear}</h3><div class="scroll">${table([l.frame, l.year, ...metricHead], years)}</div></div>
    <div class="card"><h3>${l.tests}</h3>
      ${kv(l.cutTest, has(t.cut_series) ? esc(l.cutVal(t.cut_series, t.cut_failures, (t.extra_bars || []).join(', '))) : '—')}
      ${kv(l.audit, has(t.counts_audited) ? esc(l.auditVal(fmt(t.counts_audited), t.rule_violations)) : '—')}
      ${kv(l.chain, okText(t.chain_ok))}</div>
    <div class="card filters">
      <label>${l.search}<input type="search" data-s="q" value="${esc(f.q)}" dir="ltr"></label>
      <label>${l.frame}<select data-s="frame">${option('', l.all, f.frame)}${FRAMES.map(v => option(v, l.frames[v], f.frame)).join('')}</select></label>
      <label>${l.direction}<select data-s="dir">${option('', l.all, f.dir)}${['up','down'].map(v => option(v, l.dirs[v], f.dir)).join('')}</select></label>
      <label>${l.outcome}<select data-s="outcome">${option('', l.all, f.outcome)}${Object.keys(l.outcomes).map(v => option(v, l.outcomes[v], f.outcome)).join('')}</select></label>
      <label>${l.inWindow}<select data-s="win">${option('', l.all, f.win)}${option('1', l.inside, f.win)}${option('0', l.outside, f.win)}</select></label></div>
    <p class="note" id="nsig"></p><p class="note">${l.weeklyOnly}: ${l.frames.weekly} · ${l.m15Only}: ${l.frames.m15}</p>
    <div class="scroll" id="sigTbl"></div><button id="more">${l.more}</button>`;
  main().querySelectorAll('[data-s]').forEach(el => el.oninput = () => { f[el.dataset.s] = el.value; f.limit = 200; drawSignals(); });
  $('#more').onclick = () => { f.limit += 200; drawSignals(); };
  drawSignals();
}

function drawSignals() {
  const l = L(), f = S.sf, q = f.q.trim().toUpperCase();
  const rows = S.signals.filter(s => (!q || s.symbol.includes(q)) && (!f.frame || s.frame === f.frame) && (!f.dir || s.dir === f.dir) &&
    (!f.outcome || s.outcome === f.outcome) && (f.win === '' || Boolean(s.in_window) === (f.win === '1')))
    .sort((a, b) => String(b.setup_time).localeCompare(String(a.setup_time)));
  const note = s => s.frame === 'weekly' ? l.weeklyOnly : s.frame === 'm15' ? l.m15Only : '';
  const head = [l.symbol, l.frame, l.direction, l.outcome, l.setupTime, l.entryTime, l.entry, l.stop, l.t1, l.t2, l.exitTime, l.exit, l.R, l.inWindow].concat(pro() ? [l.count] : []);
  const body = rows.slice(0, f.limit).map(s => `<tr class="click" data-sym="${esc(s.symbol)}" data-fr="${s.frame}">${[
    `<b class="ltr">${esc(s.symbol)}</b>`, `<span title="${esc(note(s))}">${pick(l.frames, s.frame)}${note(s) ? ' *' : ''}</span>`, dirSpan(s.dir),
    `<span class="${s.outcome === 'win' ? 'up' : s.outcome === 'loss' ? 'down' : 'mute'}">${pick(l.outcomes, s.outcome)}</span>`,
    ltr(s.setup_time), ltr(s.entry_time), num(s.entry), num(s.stop), num(s.t1), num(s.t2), ltr(s.exit_time), num(s.exit), num(s.R), s.in_window ? l.inside : l.outside
  ].concat(pro() ? [`<div class="code">${txt(s.count)}</div>`] : []).map(c => `<td>${c}</td>`).join('')}</tr>`);
  $('#nsig').textContent = `${Math.min(rows.length, f.limit)} / ${rows.length} ${l.rows}`;
  $('#sigTbl').innerHTML = rows.length ? table(head, body) : `<p class="card">${l.noRows}</p>`;
  $('#more').hidden = rows.length <= f.limit;
  $('#sigTbl').querySelectorAll('tr.click').forEach(r => r.onclick = () => go('symbol', r.dataset.sym, r.dataset.fr));
}

/* ---------- about ---------- */
function viewAbout() {
  main().innerHTML = `<div class="card about">${L().about}</div>`;
}

/* ---------- start ---------- */
window.addEventListener('hashchange', () => { readHash(); render(); window.scrollTo(0, 0); });
readHash();
render();
getJson('data/meta.json').then(m => { S.meta = m; render(); }).catch(() => { S.metaFailed = true; render(); });
getJson('data/screener.json').then(s => { S.screener = s; render(); }).catch(() => { S.loadFailed = true; render(); });

ENTRIES = [
dict(id="d01", name="Number counter", src="Video 1 · 03/13",
 spec="value counts from the current number to the new one (700 ms, ease-out cubic) with tabular figures, so digits never jiggle; a new value retargets mid-count",
 use="Revenue, totals, stats that change while people watch.",
 avoid="Proportional digits (the width wobbles) or counting from 0 on every update.",
 a11y="The final value is set in the text; reduced motion shows it instantly. Use aria-live only for values the user caused.",
 html='<button class="ui-card stat"><span class="ui-muted">Revenue</span><span class="v a-tnum">$2,450</span><span class="ui-muted">click to update</span></button>',
 css=""".d01 .stat { width: 240px; display: grid; gap: 2px; text-align: left; cursor: pointer; color: #EDEDED; font: inherit; }
.d01 .v { font-size: 38px; font-weight: 800; letter-spacing: -.02em; }""",
 js="""const v = root.querySelector('.v'), vals = [2450, 8920, 5310];
let i = 0;
root.querySelector('.stat').addEventListener('click', () => { i = (i + 1) % vals.length; Animate.count(v, vals[i], { prefix: '$' }); });""",
 steps=[("click", ".stat"), ("wait", 900), ("expect", "root.querySelector('.v').textContent === '$8,920'"),
        ("click", ".stat"), ("wait", 200), ("click", ".stat"), ("wait", 950), ("expect", "root.querySelector('.v').textContent === '$2,450'")]),

dict(id="d02", name="Progress steps", src="Video 2 · 02/11",
 spec="on Next: current node fills with a check, the connector fills top to bottom (220 ms), then the next node lights up; one continuous motion",
 use="Onboarding, checkout, multi-step setup.",
 avoid="Steps that jump to the next state with no connection between them.",
 a11y="aria-current='step' on the active node; step text updates.",
 html='<div class="ui-card stp"><b>New project</b><ol><li class="node cur" aria-current="step"><i>1</i>Details</li><li class="seg"></li><li class="node"><i>2</i>Team</li><li class="seg"></li><li class="node"><i>3</i>Review</li></ol><button class="ui-btn nx">Next</button></div>',
 css=""".d02 .stp { width: 220px; display: grid; gap: 10px; }
.d02 ol { list-style: none; margin: 0; padding: 0; }
.d02 .node { display: flex; align-items: center; gap: 10px; color: #8B8D94; font-weight: 600; transition: color var(--a-dur-3) var(--a-ease-out); }
.d02 .node i { font-style: normal; width: 24px; height: 24px; border-radius: 50%; border: 2px solid #3A3B40; display: grid; place-items: center; font-size: 11px;
  transition: background-color var(--a-dur-3) var(--a-ease-out), border-color var(--a-dur-3) var(--a-ease-out), color var(--a-dur-3) var(--a-ease-out); }
.d02 .node.cur, .d02 .node.done { color: #EDEDED; }
.d02 .node.cur i { border-color: #F4F4F5; }
.d02 .node.done i { background: #F4F4F5; border-color: #F4F4F5; color: #111; }
.d02 .seg { position: relative; width: 2px; height: 22px; margin: 2px 0 2px 11px; background: #3A3B40; overflow: hidden; }
.d02 .seg::after { content: ''; position: absolute; inset: 0; background: #F4F4F5; transform: scaleY(0); transform-origin: top;
  transition: transform var(--a-dur-3) var(--a-ease-inout); }
.d02 .seg.on::after { transform: scaleY(1); }""",
 js="""const nodes = [...root.querySelectorAll('.node')], segs = [...root.querySelectorAll('.seg')], nx = root.querySelector('.nx');
let i = 0;
nx.addEventListener('click', () => {
  if (i >= nodes.length - 1) {  /* restart the demo */
    nodes.forEach((n, k) => { n.className = 'node' + (k ? '' : ' cur'); n.querySelector('i').textContent = k + 1; n.removeAttribute('aria-current'); });
    segs.forEach(s => s.classList.remove('on')); nodes[0].setAttribute('aria-current', 'step'); i = 0; nx.textContent = 'Next'; return;
  }
  const cur = nodes[i];
  cur.classList.replace('cur', 'done'); cur.querySelector('i').textContent = '✓'; cur.removeAttribute('aria-current');
  segs[i].classList.add('on');
  const next = nodes[++i];
  setTimeout(() => { next.classList.add('cur'); next.setAttribute('aria-current', 'step'); }, Animate.ms('dur-3'));
  if (i === nodes.length - 1) nx.textContent = 'Restart';
});""",
 steps=[("click", ".nx"), ("wait", 100), ("expect", "!root.querySelectorAll('.node')[1].classList.contains('cur')", "motion"), ("wait", 300),
        ("expect", "root.querySelectorAll('.node')[0].classList.contains('done') && root.querySelectorAll('.node')[1].classList.contains('cur')"),
        ("expect", "new DOMMatrix(getComputedStyle(root.querySelectorAll('.seg')[0], '::after').transform).d > 0.99")]),

dict(id="d03", name="Animated sorting", src="Video 1 · 10/13",
 spec="when rows change order, each row slides from its old position to its new one (FLIP, 300 ms ease-out) instead of the list snapping",
 use="Sortable tables, leaderboards, live-ranked lists.",
 avoid="Re-rendering the list so rows teleport; animating more than ~50 rows at once.",
 a11y="aria-sort on the column header; reduced motion snaps instantly.",
 html='<div class="ui-card tbl"><div class="hd"><span>Project</span><button class="srt" aria-sort="none">Done ↕</button></div><div class="rows"><div class="r"><span>Website</span><b>34%</b></div><div class="r"><span>Billing</span><b>88%</b></div><div class="r"><span>Onboarding</span><b>61%</b></div><div class="r"><span>Mobile app</span><b>12%</b></div><div class="r"><span>Docs</span><b>95%</b></div></div></div>',
 css=""".d03 .tbl { width: 260px; padding: 10px; }
.d03 .hd { display: flex; justify-content: space-between; color: #8B8D94; font: 600 11px system-ui, sans-serif; letter-spacing: .06em; text-transform: uppercase; padding: 0 8px 6px; }
.d03 .srt { background: none; border: 0; color: #EDEDED; font: inherit; cursor: pointer; }
.d03 .r { display: flex; justify-content: space-between; padding: 7px 8px; border-radius: 7px; background: #17181B; }
.d03 .r:nth-child(odd) { background: #1C1D21; }""",
 js="""const rows = root.querySelector('.rows'), srt = root.querySelector('.srt');
let dir = 1;
srt.addEventListener('click', () => {
  const items = [...rows.children];
  Animate.flip(items, () => {
    items.sort((a, b) => dir * (parseFloat(b.querySelector('b').textContent) - parseFloat(a.querySelector('b').textContent)))
      .forEach(r => rows.appendChild(r));
  });
  srt.setAttribute('aria-sort', dir > 0 ? 'descending' : 'ascending');
  srt.textContent = dir > 0 ? 'Done ↓' : 'Done ↑';
  dir = -dir;
});""",
 steps=[("click", ".srt"), ("wait", 40), ("expect", "T.running(root.querySelector('.rows'))", "motion"), ("wait", 400),
        ("expect", "root.querySelector('.r span').textContent === 'Docs' && !T.running(root.querySelector('.rows'))")]),

dict(id="d04", name="Odometer digits", src="",
 spec="each digit is a vertical strip 0-9 that rolls to its new value (translateY, 480 ms ease-out); unchanged digits stay still",
 use="Follower counts, prices, scoreboards where the change itself is the story.",
 avoid="Rolling every digit for every update, or very long rolls.",
 a11y="Strips are aria-hidden; a visually hidden span holds the real number.",
 html='<button class="ui-card odo-b"><span class="ui-muted">Followers</span><span class="odo" aria-hidden="true"></span><span class="sr"></span></button>',
 css=""".d04 .odo-b { display: grid; gap: 4px; text-align: left; cursor: pointer; color: #EDEDED; font: inherit; width: 220px; }
.d04 .odo { display: flex; font: 800 40px/1 system-ui, sans-serif; height: 1em; overflow: hidden; font-variant-numeric: tabular-nums; }
.d04 .col { display: flex; flex-direction: column; transition: transform var(--a-dur-5) var(--a-ease-out); }
.d04 .col span { height: 1em; }
.d04 .sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }""",
 js="""const odo = root.querySelector('.odo'), sr = root.querySelector('.sr');
const render = n => {
  const s = n.toLocaleString('en-US');
  sr.textContent = s; root.dataset.v = n;
  if (odo.dataset.shape !== s.replace(/[0-9]/g, '9')) {   /* rebuild only when the digit layout changes */
    odo.dataset.shape = s.replace(/[0-9]/g, '9');
    odo.innerHTML = [...s].map(c => /[0-9]/.test(c) ? '<span class="col">' + '0123456789'.split('').map(d => `<span>${d}</span>`).join('') + '</span>' : `<span>${c}</span>`).join('');
  }
  const cols = odo.querySelectorAll('.col');
  [...s].filter(c => /[0-9]/.test(c)).forEach((d, k) => { cols[k].style.transform = `translateY(${-d}em)`; });
};
let n = 1284;
render(n);
root.querySelector('.odo-b').addEventListener('click', () => { n += 7 + Math.floor(Math.random() * 40); render(n); });""",
 steps=[("click", ".odo-b"), ("wait", 600),
        ("expect", "(() => { const fs = parseFloat(getComputedStyle(root.querySelector('.odo')).fontSize); const ds = [...root.querySelectorAll('.col')].map(c => Math.round(-T.ty(c) / fs)).join(''); return ds === String(root.dataset.v); })()")]),

dict(id="d05", name="Progress bar", src="",
 spec="fill moves with transform scaleX (not width) to the new value, 480 ms ease-out; a new value retargets from the current fill",
 use="Uploads, quotas, course progress, goals.",
 avoid="Animating width (layout work every frame) or linear easing.",
 a11y="role=progressbar with aria-valuenow; the number is shown as text too.",
 html='<div class="ui-card pb"><div class="row"><b>Storage</b><span class="pct a-tnum">32%</span></div><div class="track" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="32" aria-label="Storage used"><div class="fill"></div></div><button class="ui-btn dark go">Add files</button></div>',
 css=""".d05 .pb { width: 260px; display: grid; gap: 10px; }
.d05 .row { display: flex; justify-content: space-between; }
.d05 .track { height: 8px; border-radius: 4px; background: #2A2B30; overflow: hidden; }
.d05 .fill { height: 100%; background: #A3E635; transform-origin: left; transform: scaleX(.32); transition: transform var(--a-dur-5) var(--a-ease-out); }""",
 js="""const fill = root.querySelector('.fill'), pct = root.querySelector('.pct'), tr = root.querySelector('.track');
let v = 32;
root.querySelector('.go').addEventListener('click', () => {
  v = v >= 90 ? 12 : Math.min(100, v + 23);
  fill.style.transform = `scaleX(${v / 100})`;
  tr.setAttribute('aria-valuenow', v);
  Animate.count(pct, v, { suffix: '%', duration: Animate.ms('dur-5') });
  root.dataset.v = v;
});""",
 steps=[("click", ".go"), ("wait", 650), ("expect", "Math.abs(T.sx(root.querySelector('.fill')) - root.dataset.v / 100) < 0.01 && root.querySelector('.pct').textContent === root.dataset.v + '%'")]),

dict(id="d06", name="Progress ring", src="",
 spec="SVG circle stroke-dashoffset moves to the new value (480 ms ease-out) while the centre number counts with it",
 use="Goals, scores, completion on dashboards and mobile.",
 avoid="Rotating the whole ring; starting from 0 on every update.",
 a11y="The ring is a button whose aria-label states the value; the SVG is aria-hidden.",
 html='<button class="ui-card rg" aria-label="Goal 40 percent complete"><svg viewBox="0 0 120 120" aria-hidden="true"><circle class="bg" cx="60" cy="60" r="52"/><circle class="fg" cx="60" cy="60" r="52"/></svg><span class="c a-tnum">40%</span></button>',
 css=""".d06 .rg { position: relative; width: 150px; height: 150px; display: grid; place-items: center; cursor: pointer; padding: 0; color: #EDEDED; }
.d06 svg { position: absolute; inset: 10px; width: 130px; height: 130px; transform: rotate(-90deg); }
.d06 circle { fill: none; stroke-width: 10; }
.d06 .bg { stroke: #2A2B30; }
.d06 .fg { stroke: #A3E635; stroke-linecap: round; stroke-dasharray: 326.73; stroke-dashoffset: 196.04; transition: stroke-dashoffset var(--a-dur-5) var(--a-ease-out); }
.d06 .c { font: 800 26px system-ui, sans-serif; }""",
 js="""const fg = root.querySelector('.fg'), c = root.querySelector('.c'), b = root.querySelector('.rg');
const C = 2 * Math.PI * 52;
let v = 40;
b.addEventListener('click', () => {
  v = v >= 100 ? 15 : Math.min(100, v + 25);
  fg.style.strokeDashoffset = C * (1 - v / 100);
  Animate.count(c, v, { suffix: '%', duration: Animate.ms('dur-5') });
  b.setAttribute('aria-label', `Goal ${v} percent complete`);
  root.dataset.v = v;
});""",
 steps=[("click", ".rg"), ("wait", 650), ("expect", "Math.abs(parseFloat(getComputedStyle(root.querySelector('.fg')).strokeDashoffset) - 2*Math.PI*52*(1 - root.dataset.v/100)) < 0.5")]),

dict(id="d07", name="Line chart draw", src="",
 spec="the line draws itself left to right (pathLength 1, stroke-dashoffset 1 -> 0, 800 ms ease-in-out) when the chart appears",
 use="The first view of a chart, once. It shows the direction of the trend.",
 avoid="Redrawing on every data refresh, or drawing slower than ~1 s.",
 a11y="The chart has a text summary; reduced motion draws it instantly.",
 html='<div class="ui-card ch"><div class="ui-muted">Visitors, last 7 days</div><svg viewBox="0 0 220 90" role="img" aria-label="Visitors rose from 1.2k to 3.4k"><path class="ln" pathLength="1" d="M5 78 L40 70 L75 72 L110 50 L145 44 L180 24 L215 12"/></svg><button class="ui-btn dark re">Replay</button></div>',
 css=""".d07 .ch { width: 260px; display: grid; gap: 8px; }
.d07 svg { width: 100%; height: 90px; }
.d07 .ln { fill: none; stroke: #A3E635; stroke-width: 3; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 1; stroke-dashoffset: 0; }""",
 js="""const ln = root.querySelector('.ln');
const draw = () => {
  ln.getAnimations().forEach(a => a.cancel());
  ln.animate([{ strokeDashoffset: 1 }, { strokeDashoffset: 0 }], { duration: Animate.d(800), easing: Animate.ease('inout') });
};
root.querySelector('.re').addEventListener('click', draw);
Animate.inView([root], draw);""",
 steps=[("click", ".re"), ("wait", 300), ("expect", "parseFloat(getComputedStyle(root.querySelector('.ln')).strokeDashoffset) > 0.05", "motion"),
        ("wait", 700), ("expect", "parseFloat(getComputedStyle(root.querySelector('.ln')).strokeDashoffset) < 0.001")]),

dict(id="d08", name="Bar chart grow", src="",
 spec="bars grow from the baseline (scaleY 0 -> 1, origin bottom) with a 40 ms stagger; 480 ms ease-out each",
 use="Comparisons on first view.",
 avoid="Bars that grow from the middle or bounce.",
 a11y="Each bar has a text label; reduced motion shows final bars.",
 html='<div class="ui-card bc"><div class="bars" role="img" aria-label="Sales by weekday"><i style="--h:.45"></i><i style="--h:.7"></i><i style="--h:.55"></i><i style="--h:.9"></i><i style="--h:.62"></i><i style="--h:.3"></i><i style="--h:.5"></i></div><button class="ui-btn dark re">Replay</button></div>',
 css=""".d08 .bc { width: 260px; display: grid; gap: 10px; }
.d08 .bars { height: 110px; display: flex; align-items: flex-end; gap: 8px; }
.d08 .bars i { flex: 1; height: calc(var(--h) * 100%); background: #A3E635; border-radius: 5px 5px 2px 2px; transform-origin: bottom; }""",
 js="""const bars = root.querySelectorAll('.bars i');
const grow = () => Animate.stagger(bars, [{ transform: 'scaleY(0)' }, { transform: 'scaleY(1)' }], { duration: Animate.ms('dur-5') });
root.querySelector('.re').addEventListener('click', grow);
Animate.inView([root], grow);""",
 steps=[("click", ".re"), ("wait", 80), ("expect", "T.sy(root.querySelectorAll('.bars i')[6]) < 0.2", "motion"), ("wait", 800),
        ("expect", "[...root.querySelectorAll('.bars i')].every(b => Math.abs(T.sy(b) - 1) < 0.001)")]),

dict(id="d09", name="Value change flash", src="",
 spec="when a live value changes, its background flashes green (up) or red (down) and fades over 600 ms; an arrow shows the direction",
 use="Live prices, metrics, dashboards that update without user action.",
 avoid="Flashing values the user just typed, or flashing many cells at once.",
 a11y="Direction is also shown by ▲/▼ and colour-independent text; reduced motion removes the flash.",
 html='<div class="ui-card fl"><span class="ui-muted">BTC / USD</span><span class="px a-tnum">64,210</span><span class="dl">▲ 0.0%</span><button class="ui-btn dark tick">Next tick</button></div>',
 css=""".d09 .fl { width: 230px; display: grid; gap: 6px; }
.d09 .px { font: 800 30px system-ui, sans-serif; border-radius: 6px; padding: 0 4px; margin: 0 -4px; }
.d09 .dl { font-size: 13px; font-weight: 700; }
.d09 .dl.up { color: #4ADE80; } .d09 .dl.down { color: #F87171; }""",
 js="""const px = root.querySelector('.px'), dl = root.querySelector('.dl');
const seq = [180, -320, 95, -40, 260];
let v = 64210, k = 0;
root.querySelector('.tick').addEventListener('click', () => {
  const d = seq[k++ % seq.length]; v += d;
  px.textContent = v.toLocaleString('en-US');
  dl.className = 'dl ' + (d > 0 ? 'up' : 'down');
  dl.textContent = (d > 0 ? '▲ ' : '▼ ') + Math.abs(d / v * 100).toFixed(2) + '%';
  root.dataset.dir = d > 0 ? 'up' : 'down';
  if (!Animate.reduced()) px.animate([{ backgroundColor: d > 0 ? 'rgba(34,197,94,.35)' : 'rgba(239,68,68,.35)' }, { backgroundColor: 'rgba(0,0,0,0)' }], { duration: Animate.ms('dur-5'), easing: Animate.ease('out') });
});""",
 steps=[("click", ".tick"), ("wait", 50), ("expect", "root.querySelector('.dl').classList.contains('up')"), ("expect", "T.running(root.querySelector('.px'))", "motion"),
        ("click", ".tick"), ("wait", 50), ("expect", "root.querySelector('.dl').classList.contains('down')")]),

dict(id="d10", name="Countdown digits", src="",
 spec="the outgoing number slides up and fades while the incoming one rises from below (220 ms ease-out); only the changed digits move",
 use="Timers, sale countdowns, OTP resend timers.",
 avoid="Flip-clock effects on every second of long timers (tiring).",
 a11y="The time is real text with tabular digits. If you announce it, use one aria-live region and speak only at meaningful moments (for example every 10 s), never every second.",
 html='<div class="ui-card cd"><span class="ui-muted">Offer ends in</span><div class="clk a-tnum"><span class="slot"><span>00</span></span>:<span class="slot sec"><span>30</span></span></div><button class="ui-btn dark tick">Tick</button></div>',
 css=""".d10 .cd { width: 220px; display: grid; gap: 6px; }
.d10 .clk { font: 800 36px system-ui, sans-serif; display: flex; align-items: center; }
.d10 .slot { position: relative; display: inline-grid; overflow: hidden; height: 1.2em; align-items: center; }
.d10 .slot > span { grid-area: 1 / 1; }""",
 js="""const sec = root.querySelector('.sec');
let s = 30;
root.querySelector('.tick').addEventListener('click', () => {
  s = s <= 0 ? 30 : s - 1;
  const old = sec.lastElementChild, nu = document.createElement('span');
  nu.textContent = String(s).padStart(2, '0');
  sec.appendChild(nu);
  const o = { duration: Animate.ms('dur-3'), easing: Animate.ease('out') };
  nu.animate([{ transform: 'translateY(60%)', opacity: 0 }, { transform: 'none', opacity: 1 }], o);
  old.animate([{ transform: 'none', opacity: 1 }, { transform: 'translateY(-60%)', opacity: 0 }], { ...o, fill: 'forwards' }).onfinish = () => old.remove();
});""",
 steps=[("click", ".tick"), ("wait", 40), ("expect", "T.ty(root.querySelector('.sec').lastElementChild) > 2", "motion"), ("wait", 350),
        ("expect", "root.querySelector('.sec').textContent === '29' && root.querySelector('.sec').children.length === 1")]),

dict(id="d11", name="Live status pulse", src="",
 spec="a ring expands from the status dot (scale 1 -> 2.4) and fades, every 1.6 s; it stops with reduced motion",
 use="'Live', 'Recording', 'Online' indicators. One per screen.",
 avoid="Pulsing anything that is not live; several pulses at once.",
 a11y="The word 'Live' carries the meaning; the pulse is decoration and loops are disabled with reduced motion.",
 html='<div class="ui-card lv"><span class="dot a-loop" aria-hidden="true"></span><b>Live</b><span class="ui-muted">128 watching</span></div>',
 css=""".d11 .lv { display: flex; align-items: center; gap: 10px; }
.d11 .dot { position: relative; width: 10px; height: 10px; border-radius: 50%; background: #EF4444; }
.d11 .dot::after { content: ''; position: absolute; inset: 0; border-radius: 50%; background: #EF4444; animation: d11pulse 1.6s var(--a-ease-out) infinite; }
@keyframes d11pulse { from { transform: scale(1); opacity: .6; } to { transform: scale(2.4); opacity: 0; } }""",
 js="",
 steps=[("expect", "getComputedStyle(root.querySelector('.dot'), '::after').animationName === 'd11pulse'", "motion"), ("expect", "getComputedStyle(root.querySelector('.dot'), '::after').animationName === 'none'", "reduced")]),

dict(id="d12", name="Delta badge", src="",
 spec="after a metric updates, its change badge slides in from 6 px left and fades in (220 ms ease-out, 120 ms after the number starts)",
 use="KPI cards: the number first, then its meaning.",
 avoid="Badge and number arriving at once and competing.",
 a11y="Badge text includes the sign and 'vs last week'.",
 html='<button class="ui-card kp"><span class="ui-muted">Active users</span><span class="v a-tnum">4,218</span><span class="bd" hidden></span></button>',
 css=""".d12 .kp { width: 230px; display: grid; gap: 4px; justify-items: start; text-align: left; color: #EDEDED; font: inherit; cursor: pointer; }
.d12 .v { font: 800 32px system-ui, sans-serif; }
.d12 .bd { font-size: 12px; font-weight: 700; padding: 3px 8px; border-radius: 999px; background: rgba(74,222,128,.15); color: #4ADE80; }""",
 js="""const v = root.querySelector('.v'), bd = root.querySelector('.bd');
root.querySelector('.kp').addEventListener('click', () => {
  Animate.count(v, 4740);
  bd.hidden = false; bd.textContent = '+12.4% vs last week';
  bd.animate([{ opacity: 0, transform: 'translateX(-6px)' }, { opacity: 1, transform: 'none' }],
    { duration: Animate.ms('dur-3'), easing: Animate.ease('out'), delay: Animate.d(120), fill: 'backwards' });
});""",
 steps=[("click", ".kp"), ("wait", 900), ("expect", "!root.querySelector('.bd').hidden && T.op(root.querySelector('.bd')) > 0.99 && root.querySelector('.v').textContent === '4,740'")]),

dict(id="d13", name="New row highlight", src="",
 spec="a new row opens its height (220 ms) and starts with a soft accent background that fades over 1.2 s",
 use="Tables and feeds where items arrive while the user watches.",
 avoid="Rows that appear at the top with no cue, pushing content down silently.",
 a11y="An aria-live region announces 'New invoice added'.",
 html='<div class="ui-card nr"><div class="rows"><div class="ui-row"><span>Invoice #207</span><span class="ui-muted">Paid</span></div><div class="ui-row"><span>Invoice #206</span><span class="ui-muted">Paid</span></div></div><button class="ui-btn dark add">Add invoice</button><span class="live" aria-live="polite"></span></div>',
 css=""".d13 .nr { width: 260px; display: grid; gap: 8px; }
.d13 .live { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }""",
 js="""const rows = root.querySelector('.rows'), live = root.querySelector('.live');
let n = 208;
root.querySelector('.add').addEventListener('click', () => {
  const r = document.createElement('div');
  r.className = 'ui-row'; r.innerHTML = `<span>Invoice #${n}</span><span class="ui-muted">Due</span>`;
  Animate.height(rows, () => rows.prepend(r), { duration: Animate.ms('dur-3') });
  r.animate([{ backgroundColor: 'rgba(163,230,53,.28)' }, { backgroundColor: '#202125' }], { duration: Animate.d(1200), easing: Animate.ease('out') });
  live.textContent = `New invoice #${n} added`; n++;
});""",
 steps=[("click", ".add"), ("wait", 80), ("expect", "root.querySelectorAll('.rows .ui-row').length === 3"), ("expect", "T.running(root.querySelector('.rows'))", "motion"),
        ("wait", 1300), ("expect", "!T.running(root.querySelector('.rows')) && root.querySelector('.rows .ui-row span').textContent === 'Invoice #208'")]),
]

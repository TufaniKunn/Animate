ENTRIES = [
dict(id="p01", name="Button press", src="Video 1 · 01/13",
 spec="press: scale 1 -> 0.96 in 100 ms ease-out; release: back to 1 in 220 ms with a small spring overshoot",
 use="Every clickable button and card. The shrink confirms the click before anything else happens.",
 avoid="Scaling below 0.95 (feels squishy) or animating on hover only (touch has no hover).",
 a11y="Reduced motion sets --a-press to 1, so the button does not move.",
 html='<button class="ui-btn btn">Save changes</button>',
 css=""".p01 .btn { padding: 12px 20px; transition: transform var(--a-dur-3) var(--a-ease-spring); }
.p01 .btn:active { transform: scale(var(--a-press)); transition-duration: var(--a-dur-1); transition-timing-function: var(--a-ease-out); }""",
 js="",
 steps=[("down", ".btn"), ("wait", 200), ("expect", "T.sx(root.querySelector('.btn')) < 0.97", "motion"),
        ("up",), ("wait", 450), ("expect", "Math.abs(T.sx(root.querySelector('.btn')) - 1) < 0.005")]),

dict(id="p02", name="Magnetic button", src="Video 1 · 05/13",
 spec="button leans toward the pointer inside its zone, max offset 10 px, 300 ms ease-out; desktop (fine pointer) only",
 use="One primary call to action on a marketing page. It invites the click.",
 avoid="Many magnetic elements on one page, or more than ~10 px of travel (the target runs away).",
 a11y="Skipped on touch and with reduced motion; the button is a normal button for keyboard users.",
 html='<div class="zone"><button class="ui-btn pill">Upgrade plan</button></div>',
 css=""".p02 .zone { width: 230px; height: 170px; display: grid; place-items: center; border-radius: 50%; border: 1px dashed rgba(255,255,255,.18); }
.p02 .pill { border-radius: 999px; padding: 13px 22px; }""",
 js="Animate.magnetic(root.querySelector('.pill'), { max: 10, zone: root.querySelector('.zone') });",
 steps=[("move", ".zone", 0.95, 0.5), ("wait", 450),
        ("expect", "T.tx(root.querySelector('.pill')) > 3 && T.tx(root.querySelector('.pill')) <= 10.01", "motion"),
        ("move", ".zone", 0.5, 0.02), ("wait", 450), ("expect", "T.ty(root.querySelector('.pill')) < -3", "motion")]),

dict(id="p03", name="Expanding icon button", src="Video 1 · 08/13",
 spec="icon-only button reveals its label on hover and :focus-visible; grid column 0fr -> 1fr + label fade, 300 ms ease-out",
 use="Compact toolbars and list headers where the label helps only when someone reaches for the button.",
 avoid="Hover-only reveal: keyboard users must get it too (:focus-visible). Never hide the only label from screen readers.",
 a11y="aria-label keeps the name; the reveal also runs on keyboard focus.",
 html='<div class="ui-card bar"><div><b>Projects</b><div class="ui-muted">12 active</div></div><button class="xbtn" aria-label="New project"><span class="ic" aria-hidden="true">+</span><span class="lbl" aria-hidden="true">New project</span></button></div>',
 css=""".p03 .bar { display: flex; align-items: center; justify-content: space-between; width: 290px; }
.p03 .xbtn { display: inline-grid; grid-template-columns: auto 0fr; align-items: center; gap: 0; height: 36px; padding: 0 11px;
  border: 0; border-radius: 999px; background: #F4F4F5; color: #111; font: 600 13px/1 system-ui, sans-serif; cursor: pointer;
  transition: grid-template-columns var(--a-dur-4) var(--a-ease-out), gap var(--a-dur-4) var(--a-ease-out); }
.p03 .ic { font-size: 18px; line-height: 1; }
.p03 .lbl { overflow: hidden; white-space: nowrap; opacity: 0; transition: opacity var(--a-dur-3) var(--a-ease-out); }
.p03 .xbtn:hover, .p03 .xbtn:focus-visible { grid-template-columns: auto 1fr; gap: 6px; }
.p03 .xbtn:hover .lbl, .p03 .xbtn:focus-visible .lbl { opacity: 1; }""",
 js="",
 steps=[("expect", "root.querySelector('.lbl').getBoundingClientRect().width < 2"),
        ("hover", ".xbtn"), ("wait", 450), ("expect", "root.querySelector('.lbl').getBoundingClientRect().width > 50")]),

dict(id="p04", name="Icon morphing (menu to close)", src="Video 1 · 07/13",
 spec="three bars: outer bars translate to centre and rotate +45° / -45°, middle bar fades; 300 ms ease-out",
 use="Any icon with two states: menu/close, play/pause, add/remove. One icon changes shape instead of being swapped.",
 avoid="Swapping two unrelated icons instantly; spinning the whole icon 360°.",
 a11y="aria-expanded and aria-label update with the state.",
 html='<button class="ui-card morph" aria-label="Open menu" aria-expanded="false"><span></span><span></span><span></span></button>',
 css=""".p04 .morph { width: 88px; height: 88px; display: grid; place-content: center; gap: 9px; padding: 0; cursor: pointer; }
.p04 .morph span { display: block; width: 40px; height: 5px; border-radius: 3px; background: #EDEDED;
  transition: transform var(--a-dur-4) var(--a-ease-out), opacity var(--a-dur-2) var(--a-ease-out); }
.p04 .morph[aria-expanded="true"] span:nth-child(1) { transform: translateY(14px) rotate(45deg); }
.p04 .morph[aria-expanded="true"] span:nth-child(2) { opacity: 0; }
.p04 .morph[aria-expanded="true"] span:nth-child(3) { transform: translateY(-14px) rotate(-45deg); }""",
 js="""const b = root.querySelector('.morph');
b.addEventListener('click', () => {
  const open = b.getAttribute('aria-expanded') !== 'true';
  b.setAttribute('aria-expanded', open);
  b.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
});""",
 steps=[("click", ".morph"), ("wait", 450), ("expect", "root.querySelector('.morph').getAttribute('aria-expanded') === 'true'"),
        ("expect", "Math.abs(T.m(root.querySelectorAll('.morph span')[0]).b - Math.sin(Math.PI/4)) < 0.01"),
        ("expect", "T.op(root.querySelectorAll('.morph span')[1]) < 0.01")]),

dict(id="p05", name="Hold to confirm", src="Video 2 · 07/11",
 spec="press and hold 1.2 s; a fill sweeps left to right (linear); releasing early reverses the fill at 4x speed and cancels",
 use="Destructive or irreversible actions (delete project, cancel subscription) instead of a second dialog.",
 avoid="Hold times over ~1.5 s, or using it for frequent safe actions.",
 a11y="Works with Space/Enter held down. The hold is a time rule, so it stays with reduced motion.",
 html='<div class="ui-card box"><div class="t">Delete project?</div><div class="ui-muted">This project and its 48 tasks will be removed.</div><button class="hold"><span class="fill" data-hold-fill></span><span class="lab">Hold to delete</span></button><button class="ui-btn ghost">Cancel</button></div>',
 css=""".p05 .box { width: 240px; display: grid; gap: 10px; }
.p05 .t { font-weight: 700; font-size: 15px; }
.p05 .hold { position: relative; overflow: hidden; height: 40px; border: 1px solid #7F1D1D; border-radius: 10px; background: #2A1113;
  color: #FECACA; font: 600 13px system-ui, sans-serif; cursor: pointer; touch-action: none; user-select: none; }
.p05 .fill { position: absolute; inset: 0; background: #DC2626; transform: scaleX(0); transform-origin: left; }
.p05 .lab { position: relative; }
.p05 .hold.done { background: #DC2626; border-color: #DC2626; color: #fff; }""",
 js="""const b = root.querySelector('.hold'), lab = b.querySelector('.lab');
Animate.hold(b, { ms: 1200, onConfirm() { b.classList.add('done'); lab.textContent = '✓ Deleted'; } });""",
 steps=[("down", ".hold"), ("wait", 500), ("up",), ("wait", 400), ("expect", "!root.querySelector('.hold').classList.contains('done')"),
        ("down", ".hold"), ("wait", 1450), ("up",), ("expect", "root.querySelector('.hold').classList.contains('done')")]),

dict(id="p06", name="Ripple from the click point", src="",
 spec="circle grows from the exact pointer position to 2x the button size while fading out; 480 ms ease-out",
 use="Material-style surfaces and large tap targets on touch screens, where the finger hides a scale change.",
 avoid="Ripple plus scale plus colour change all at once; ripples on small inline links.",
 a11y="Skipped with reduced motion; the button still works.",
 html='<button class="ui-btn rip">Continue</button>',
 css=""".p06 .rip { position: relative; overflow: hidden; padding: 13px 26px; }
.p06 .wave { position: absolute; border-radius: 50%; background: rgba(0,0,0,.18); pointer-events: none; }""",
 js="""const b = root.querySelector('.rip');
b.addEventListener('pointerdown', e => {
  if (Animate.reduced()) return;
  const r = b.getBoundingClientRect(), s = Math.max(r.width, r.height) * 2;
  const w = document.createElement('span');
  w.className = 'wave';
  w.style.cssText = `width:${s}px;height:${s}px;left:${e.clientX - r.left - s / 2}px;top:${e.clientY - r.top - s / 2}px`;
  b.appendChild(w);
  w.animate([{ transform: 'scale(0)', opacity: 1 }, { transform: 'scale(1)', opacity: 0 }], // motion-audit: ignore - a ripple grows from a point
    { duration: Animate.ms('dur-5'), easing: Animate.ease('out') }).onfinish = () => w.remove();
});""",
 steps=[("down", ".rip"), ("wait", 60), ("expect", "!!root.querySelector('.wave')", "motion"), ("up",), ("wait", 650),
        ("expect", "!root.querySelector('.wave')")]),

dict(id="p07", name="Hover lift", src="",
 spec="card rises 2 px and its shadow deepens on hover; 220 ms ease-out; hover devices only",
 use="Clickable cards in grids (pricing, projects, articles).",
 avoid="Lifts above ~4 px or scale-ups that shift neighbours; hover effects on touch.",
 a11y="Reduced motion sets --a-lift to 0; the shadow change still shows the hover.",
 html='<div class="ui-card lift" tabindex="0"><b>Pro plan</b><div class="ui-muted">$12 / month, billed yearly</div></div>',
 css=""".p07 .lift { width: 220px; box-shadow: 0 1px 2px rgba(0,0,0,.4); cursor: pointer;
  transition: transform var(--a-dur-3) var(--a-ease-out), box-shadow var(--a-dur-3) var(--a-ease-out); }
@media (hover: hover) { .p07 .lift:hover { transform: translateY(var(--a-lift)); box-shadow: 0 12px 28px rgba(0,0,0,.5); } }""",
 js="",
 steps=[("hover", ".lift"), ("wait", 350), ("expect", "T.ty(root.querySelector('.lift')) < -1.5", "motion")]),

dict(id="p08", name="Arrow nudge", src="",
 spec="arrow inside a link moves 4 px right on hover and focus; 220 ms ease-out",
 use="Text links and 'Read more' calls to action: shows where the link goes.",
 avoid="Looping or bouncing arrows that never stop.",
 a11y="Arrow is aria-hidden; works on :focus-visible.",
 html='<a class="cta" href="#">Read the guide <span class="arr" aria-hidden="true">→</span></a>',
 css=""".p08 .cta { color: #EDEDED; text-decoration: none; font-weight: 600; font-size: 16px; display: inline-flex; gap: 6px; align-items: center; }
.p08 .arr { display: inline-block; transition: transform var(--a-dur-3) var(--a-ease-out); }
.p08 .cta:hover .arr, .p08 .cta:focus-visible .arr { transform: translateX(4px); }""",
 js="root.querySelector('.cta').addEventListener('click', e => e.preventDefault());",
 steps=[("hover", ".cta"), ("wait", 350), ("expect", "T.tx(root.querySelector('.arr')) > 3.5")]),

dict(id="p09", name="Loading button (width stays fixed)", src="",
 spec="label lifts 4 px and fades (160 ms) while a spinner scales in (220 ms); label and spinner share one grid cell, so the width never changes",
 use="Any submit that waits on the network.",
 avoid="Replacing the label with a spinner so the button shrinks and the layout jumps.",
 a11y="aria-busy and aria-disabled while loading (not the disabled attribute, so keyboard focus stays on the button); repeat clicks are ignored; the spinner is aria-hidden; the label changes to the result.",
 html='<button class="ui-btn lb"><span class="lab">Save changes</span><span class="spin" aria-hidden="true"></span></button>',
 css=""".p09 .lb { display: inline-grid; place-items: center; padding: 12px 20px; }
.p09 .lb > * { grid-area: 1 / 1; }
.p09 .lab, .p09 .spin { transition: opacity var(--a-dur-2) var(--a-ease-out), transform var(--a-dur-3) var(--a-ease-out); }
.p09 .spin { width: 16px; height: 16px; border-radius: 50%; border: 2px solid rgba(0,0,0,.2); border-top-color: #111;
  opacity: 0; transform: scale(.6); animation: p09spin .7s linear infinite; }
.p09 .lb.busy .lab { opacity: 0; transform: translateY(-4px); }
.p09 .lb.busy .spin { opacity: 1; transform: scale(1); }
@keyframes p09spin { to { rotate: 360deg; } }""",
 js="""const b = root.querySelector('.lb'), lab = b.querySelector('.lab');
b.addEventListener('click', () => {
  if (b.classList.contains('busy')) return;
  b.classList.add('busy'); b.setAttribute('aria-busy', 'true'); b.setAttribute('aria-disabled', 'true');
  setTimeout(() => { b.classList.remove('busy'); b.removeAttribute('aria-busy'); b.removeAttribute('aria-disabled'); lab.textContent = 'Saved'; }, 1400);
});""",
 steps=[("eval", "root._w = root.querySelector('.lb').offsetWidth"), ("click", ".lb"), ("wait", 300),
        ("expect", "root.querySelector('.lb').classList.contains('busy') && root.querySelector('.lb').offsetWidth === root._w"),
        ("expect", "T.op(root.querySelector('.spin')) > 0.95"), ("wait", 1400), ("expect", "root.querySelector('.lab').textContent === 'Saved'")]),

dict(id="p10", name="Success check draw", src="",
 spec="button turns green and a check mark draws itself (stroke-dashoffset 24 -> 0, 300 ms ease-out, 80 ms delay)",
 use="Publish, send, pay: the moment an action has succeeded.",
 avoid="Confetti-level celebration for routine saves.",
 a11y="aria-label changes to the result; reduced motion draws the check instantly.",
 html='<button class="ui-btn sm"><span class="lab">Publish</span><svg class="ck" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></button>',
 css=""".p10 .sm { display: inline-grid; place-items: center; padding: 12px 22px; transition: background-color var(--a-dur-3) var(--a-ease-out); }
.p10 .sm > * { grid-area: 1 / 1; }
.p10 .lab { transition: opacity var(--a-dur-2) var(--a-ease-out); }
.p10 .ck { width: 20px; height: 20px; fill: none; stroke: #111; stroke-width: 2.6; stroke-linecap: round; stroke-linejoin: round;
  stroke-dasharray: 24; stroke-dashoffset: 24; transition: stroke-dashoffset var(--a-dur-4) var(--a-ease-out) 80ms; }
.p10 .sm.ok { background: #A3E635; }
.p10 .sm.ok .lab { opacity: 0; }
.p10 .sm.ok .ck { stroke-dashoffset: 0; }""",
 js="""const b = root.querySelector('.sm');
b.addEventListener('click', () => {
  const ok = b.classList.toggle('ok');
  b.setAttribute('aria-label', ok ? 'Published' : 'Publish');
});""",
 steps=[("click", ".sm"), ("wait", 600), ("expect", "parseFloat(getComputedStyle(root.querySelector('.ck')).strokeDashoffset) < 0.5")]),

dict(id="p11", name="Toggle switch", src="",
 spec="thumb slides 22 px with a small spring (300 ms); track colour fades (220 ms)",
 use="Instant on/off settings.",
 avoid="Toggles that wait for the server before moving; use optimistic state and roll back on error.",
 a11y="role=switch with aria-checked; Space toggles (native button).",
 html='<button class="sw" role="switch" aria-checked="false" aria-label="Notifications"><span class="th"></span></button>',
 css=""".p11 .sw { width: 52px; height: 30px; border-radius: 999px; border: 0; padding: 3px; background: #3A3B40; cursor: pointer;
  transition: background-color var(--a-dur-3) var(--a-ease-out); }
.p11 .th { display: block; width: 24px; height: 24px; border-radius: 50%; background: #fff; box-shadow: 0 1px 3px rgba(0,0,0,.4);
  transition: transform var(--a-dur-4) var(--a-ease-spring); }
.p11 .sw[aria-checked="true"] { background: #22C55E; }
.p11 .sw[aria-checked="true"] .th { transform: translateX(22px); }""",
 js="""const s = root.querySelector('.sw');
s.addEventListener('click', () => s.setAttribute('aria-checked', s.getAttribute('aria-checked') !== 'true'));""",
 steps=[("click", ".sw"), ("wait", 450), ("expect", "Math.abs(T.tx(root.querySelector('.th')) - 22) < 0.5")]),

dict(id="p12", name="Like with pop and burst", src="",
 spec="heart scales 1 -> 1.3 -> 1 with spring (300 ms), fills red, 8 particles burst and fade (300 ms), count rolls up",
 use="Low-stakes, emotional actions: like, favourite, react.",
 avoid="Bursts on every click of a serious control.",
 a11y="aria-pressed; particles are aria-hidden and skipped with reduced motion.",
 html='<button class="like" aria-pressed="false" aria-label="Like"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/></svg><span class="n a-tnum">24</span></button>',
 css=""".p12 .like { display: inline-flex; align-items: center; gap: 8px; padding: 10px 16px; border: 0; border-radius: 999px;
  background: #202125; color: #EDEDED; font: 600 15px system-ui, sans-serif; cursor: pointer; }
.p12 svg { width: 22px; height: 22px; fill: none; stroke: #EDEDED; stroke-width: 2;
  transition: fill var(--a-dur-2) var(--a-ease-out), stroke var(--a-dur-2) var(--a-ease-out); }
.p12 .like[aria-pressed="true"] svg { fill: #F43F5E; stroke: #F43F5E; }""",
 js="""const b = root.querySelector('.like'), svg = b.querySelector('svg'), n = b.querySelector('.n');
b.addEventListener('click', () => {
  const on = b.getAttribute('aria-pressed') !== 'true';
  b.setAttribute('aria-pressed', on);
  Animate.count(n, on ? 25 : 24, { duration: 250 });
  if (!on) return;
  svg.animate([{ transform: 'scale(1)' }, { transform: 'scale(1.3)' }, { transform: 'scale(1)' }],
    { duration: Animate.ms('dur-4'), easing: Animate.ease('spring') });
  Animate.particles(svg, { count: 8, colors: ['#F43F5E', '#FB7185', '#FDA4AF'], distance: 26 });
});""",
 steps=[("click", ".like"), ("wait", 450), ("expect", "root.querySelector('.like').getAttribute('aria-pressed') === 'true' && root.querySelector('.n').textContent === '25'")]),

dict(id="p13", name="Copy to clipboard", src="",
 spec="'Copy link' slides up and out while '✓ Copied' slides up into place (220 ms); both share one grid cell; reverts after 1.6 s",
 use="Copy buttons for links, codes, API keys.",
 avoid="A toast for something the button itself can confirm.",
 a11y="Result text is in the button and announced via aria-live.",
 html='<button class="ui-btn dark cp" aria-live="polite"><span class="a">Copy link</span><span class="b">✓ Copied</span></button>',
 css=""".p13 .cp { display: inline-grid; place-items: center; padding: 12px 18px; overflow: hidden; }
.p13 .cp > span { grid-area: 1 / 1; transition: opacity var(--a-dur-3) var(--a-ease-out), transform var(--a-dur-3) var(--a-ease-out); }
.p13 .b { opacity: 0; transform: translateY(8px); color: #A3E635; }
.p13 .cp.done .a { opacity: 0; transform: translateY(-8px); }
.p13 .cp.done .b { opacity: 1; transform: none; }""",
 js="""const b = root.querySelector('.cp');
let t = null;
b.addEventListener('click', () => {
  try { navigator.clipboard && navigator.clipboard.writeText(location.href).catch(() => {}); } catch (e) {}
  b.classList.add('done');
  clearTimeout(t); t = setTimeout(() => b.classList.remove('done'), 1600);
});""",
 steps=[("click", ".cp"), ("wait", 350), ("expect", "root.querySelector('.cp').classList.contains('done') && T.op(root.querySelector('.cp .b')) > 0.95")]),
]

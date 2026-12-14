ENTRIES = [
dict(id="r01", name="Theme switch reveal", src="Video 2 · 01/11",
 spec="the new theme spreads as a circle from the exact spot that was clicked (origin = toggle centre), clip-path circle 0 -> full, 480 ms ease-in-out",
 use="Light/dark toggles and any whole-surface look change.",
 avoid="Instant swaps that flash the whole screen; reveals that start from a corner unrelated to the toggle.",
 a11y="Toggle is a switch with aria-checked; reduced motion swaps instantly. For a full page, document.startViewTransition() can drive the same clip-path.",
 html='<div class="ui-card th"><div class="hd"><div><b>Appearance</b><div class="ui-muted">Applies to every workspace.</div></div><button class="tg" role="switch" aria-checked="false" aria-label="Light theme">☀</button></div><div class="opts"><div class="o"><b>Density</b><span class="ui-muted">Comfortable</span></div><div class="o"><b>Accent</b><span class="sw"><i></i><i></i><i></i></span></div></div></div>',
 css=""".r01 .th { width: 290px; display: grid; gap: 12px; }
.r01 .hd { display: flex; justify-content: space-between; align-items: center; }
.r01 .tg { width: 34px; height: 34px; border-radius: 50%; border: 0; background: #26272C; color: #EDEDED; cursor: pointer; }
.r01 .opts { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
.r01 .o { display: grid; gap: 2px; background: #202125; border-radius: 10px; padding: 9px; font-size: 13px; }
.r01 .sw { display: flex; gap: 4px; } .r01 .sw i { width: 12px; height: 12px; border-radius: 50%; background: #3B82F6; } .r01 .sw i:nth-child(2) { background: #A855F7; } .r01 .sw i:nth-child(3) { background: #F97316; }
.r01 .th.light { background: #FAFAF9; color: #111; border-color: #E7E5E4; }
.r01 .th.light .o { background: #F0EFEC; } .r01 .th.light .tg { background: #E7E5E4; color: #111; } .r01 .th.light .ui-muted { color: #6B6B6B; }""",
 js="""const card = root.querySelector('.th');
let cur = null;
root.addEventListener('click', e => {
  if (!e.target.closest('.tg') || e.target.closest('[aria-hidden=true]')) return;
  if (cur) cur.finish();
  cur = Animate.circleReveal(card, el => {
    const light = el.classList.toggle('light');
    const tg = el.querySelector('.tg');
    tg.setAttribute('aria-checked', light); tg.textContent = light ? '☾' : '☀'; tg.setAttribute('aria-label', light ? 'Dark theme' : 'Light theme');
  }, card.querySelector('.tg'));
});""",
 steps=[("click", ".th:not([aria-hidden]) .tg"), ("wait", 120), ("expect", "root.querySelectorAll('.th').length === 2", "motion"), ("wait", 600),
        ("expect", "root.querySelectorAll('.th').length === 1 && root.querySelector('.th').classList.contains('light') && root.querySelector('.tg').getAttribute('aria-checked') === 'true'")]),

dict(id="r02", name="Sun to moon icon", src="",
 spec="the sun rotates -90° and shrinks out while the moon rotates in from 90° and scales up (300 ms ease-out), stacked in one cell",
 use="Theme toggles, day/night modes.",
 avoid="Two icons swapping position or blinking.",
 a11y="aria-pressed on the button; label names the mode it switches to.",
 html='<button class="ui-card sm" aria-pressed="false" aria-label="Switch to dark mode"><svg class="ui-icon sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg><svg class="ui-icon moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg></button>',
 css=""".r02 .sm { width: 64px; height: 64px; display: grid; place-items: center; cursor: pointer; color: #FACC15; }
.r02 .sm svg { grid-area: 1 / 1; width: 28px; height: 28px; transition: transform var(--a-dur-4) var(--a-ease-out), opacity var(--a-dur-3) var(--a-ease-out); }
.r02 .moon { opacity: 0; transform: rotate(90deg) scale(.5); color: #C4B5FD; }
.r02 .sm[aria-pressed=true] .sun { opacity: 0; transform: rotate(-90deg) scale(.5); }
.r02 .sm[aria-pressed=true] .moon { opacity: 1; transform: none; }""",
 js="""const b = root.querySelector('.sm');
b.addEventListener('click', () => {
  const dark = b.getAttribute('aria-pressed') !== 'true';
  b.setAttribute('aria-pressed', dark);
  b.setAttribute('aria-label', dark ? 'Switch to light mode' : 'Switch to dark mode');
});""",
 steps=[("click", ".sm"), ("wait", 450), ("expect", "T.op(root.querySelector('.moon')) > 0.99 && T.op(root.querySelector('.sun')) < 0.01")]),

dict(id="r03", name="Scroll reveal", src="",
 spec="sections fade in and rise 8 px once, when 20% visible (IntersectionObserver, 300 ms ease-out); content is only hidden after the script has run",
 use="Marketing pages and long-form content, for the first view of each section.",
 avoid="Re-animating every time an element re-enters; hiding content before JS loads (blank page if JS fails).",
 a11y="Reduced motion shows everything immediately; nothing is permanently hidden.",
 html='<div class="ui-card sv"><p class="ui-muted">Scroll inside this card</p><div class="blk">Section one</div><div class="blk">Section two</div><div class="blk">Section three</div><div class="blk last">Section four</div></div>',
 css=""".r03 .sv { width: 270px; height: 200px; overflow: auto; }
.r03 .blk { height: 90px; margin: 10px 0; border-radius: 10px; background: #202125; display: grid; place-items: center; font-weight: 700; }
.r03 .sv.armed .blk { opacity: 0; transform: translateY(var(--a-rise)); transition: opacity var(--a-dur-4) var(--a-ease-out), transform var(--a-dur-4) var(--a-ease-out); }
.r03 .sv.armed .blk.in { opacity: 1; transform: none; }""",
 js="""const sv = root.querySelector('.sv');
sv.classList.add('armed');   /* hide only once JavaScript is running */
Animate.inView(sv.querySelectorAll('.blk'), el => el.classList.add('in'), { root: sv, threshold: 0.2 });""",
 steps=[("expect", "!root.querySelector('.last').classList.contains('in')"),
        ("eval", "const s = root.querySelector('.sv'); s.scrollTop = s.scrollHeight"), ("wait", 500),
        ("expect", "root.querySelector('.last').classList.contains('in') && T.op(root.querySelector('.last')) > 0.99")]),

dict(id="r04", name="Headline words rise", src="",
 spec="each word of a headline rises from 100% below a clip line and fades in, 60 ms apart (480 ms ease-out per word)",
 use="One hero headline per page, on load.",
 avoid="Letter-by-letter effects on body text; animating every heading on the page.",
 a11y="The heading keeps its full text in aria-label; the word spans are aria-hidden.",
 html='<div class="hw"><h2 class="hl" aria-label="Make work flow."></h2><button class="ui-btn dark re">Replay</button></div>',
 css=""".r04 .hw { display: grid; justify-items: start; gap: 12px; }
.r04 .hl { margin: 0; font: 800 36px/1.1 system-ui, sans-serif; letter-spacing: -.02em; display: flex; flex-wrap: wrap; gap: 0 .25em; }
.r04 .w { display: inline-block; overflow: hidden; padding-bottom: .08em; }
.r04 .w > span { display: inline-block; }""",
 js="""const hl = root.querySelector('.hl');
hl.innerHTML = hl.getAttribute('aria-label').split(' ').map(w => `<span class="w" aria-hidden="true"><span>${w}</span></span>`).join('');
const play = () => Animate.stagger(hl.querySelectorAll('.w > span'), [{ transform: 'translateY(100%)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: Animate.ms('dur-5'), gap: Animate.d(60) });
root.querySelector('.re').addEventListener('click', play);
Animate.inView([root], play);""",
 steps=[("click", ".re"), ("wait", 50), ("expect", "T.ty(root.querySelectorAll('.w > span')[2]) > 5", "motion"), ("wait", 800),
        ("expect", "[...root.querySelectorAll('.w > span')].every(s => T.op(s) > 0.99 && Math.abs(T.ty(s)) < 0.5)")]),

dict(id="r05", name="Image blur-up", src="",
 spec="a tiny blurred preview shows instantly; when the full image loads it fades in over it (480 ms) and the blur layer is removed",
 use="Hero images, product photos, avatars on slow networks.",
 avoid="Grey boxes that pop into images; layout shift because the image has no size.",
 a11y="Real alt text on the final image; both layers share fixed aspect-ratio so nothing moves.",
 html='<div class="bu"><div class="frame"><img class="lq" alt="" aria-hidden="true"><img class="hq" alt="Abstract gradient artwork"></div><button class="ui-btn dark re">Reload</button></div>',
 css=""".r05 .bu { display: grid; justify-items: center; gap: 10px; }
.r05 .frame { position: relative; width: 260px; aspect-ratio: 16 / 9; border-radius: 12px; overflow: hidden; background: #202125; }
.r05 .frame img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.r05 .lq { filter: blur(12px); transform: scale(1.08); }
.r05 .hq { opacity: 0; transition: opacity var(--a-dur-5) var(--a-ease-out); }
.r05 .hq.loaded { opacity: 1; }""",
 js="""const svg = c => 'data:image/svg+xml,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 9"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7C3AED"/><stop offset=".55" stop-color="#EC4899"/><stop offset="1" stop-color="#F59E0B"/></linearGradient></defs><rect width="16" height="9" fill="url(#g)"/>${c}</svg>`);
const lq = root.querySelector('.lq'), hq = root.querySelector('.hq');
lq.src = svg('');
const load = () => {
  hq.classList.remove('loaded'); hq.removeAttribute('src');
  setTimeout(() => { hq.onload = () => hq.classList.add('loaded'); hq.src = svg('<circle cx="11" cy="4" r="2.2" fill="#fff" opacity=".85"/><path d="M0 9 L5 5 L9 8 L12 6 L16 9Z" fill="#111827" opacity=".7"/>'); }, 600);
};
root.querySelector('.re').addEventListener('click', load);
load();""",
 steps=[("click", ".re"), ("wait", 300), ("expect", "!root.querySelector('.hq').classList.contains('loaded')"), ("wait", 1000),
        ("expect", "root.querySelector('.hq').classList.contains('loaded') && T.op(root.querySelector('.hq')) > 0.99")]),

dict(id="r06", name="View crossfade", src="",
 spec="switching views fades the old one out (160 ms) and the new one in while rising 8 px (220 ms ease-out), in the same place",
 use="Switching between list/detail or tabs of content inside a card or page.",
 avoid="Long page transitions that delay content.",
 a11y="Focus moves to the new view's heading. Full pages can use document.startViewTransition() for the same effect.",
 html='<div class="ui-card vc"><div class="view" tabindex="-1"><b>Inbox</b><div class="ui-muted">3 unread messages</div></div><button class="ui-btn dark sw">Open settings</button></div>',
 css=""".r06 .vc { width: 260px; display: grid; gap: 12px; }
.r06 .view { display: grid; gap: 4px; min-height: 48px; outline: none; }""",
 js="""const view = root.querySelector('.view'), sw = root.querySelector('.sw');
const views = [['Inbox', '3 unread messages', 'Open settings'], ['Settings', 'Notifications, privacy, billing', 'Back to inbox']];
let k = 0;
sw.addEventListener('click', () => {
  k = 1 - k;
  view.animate([{ opacity: 1 }, { opacity: 0 }], { duration: Animate.ms('dur-2'), easing: Animate.ease('in'), fill: 'forwards' }).onfinish = () => {
    view.querySelector('b').textContent = views[k][0]; view.querySelector('.ui-muted').textContent = views[k][1]; sw.textContent = views[k][2];
    view.getAnimations().forEach(a => a.cancel());
    view.animate([{ opacity: 0, transform: `translateY(${Animate.ms('rise')}px)` }, { opacity: 1, transform: 'none' }], { duration: Animate.ms('dur-3'), easing: Animate.ease('out') });
    view.focus();
  };
});""",
 steps=[("click", ".sw"), ("wait", 90), ("expect", "T.op(root.querySelector('.view')) < 0.9", "motion"), ("wait", 450),
        ("expect", "root.querySelector('.view b').textContent === 'Settings' && T.op(root.querySelector('.view')) > 0.99")]),

dict(id="r07", shot=4, name="Image zoom from thumbnail", src="",
 spec="the thumbnail grows into the large view from its own position (FLIP: translate + scale, 300 ms ease-out) over a fading backdrop; closing shrinks it back to the thumbnail",
 use="Galleries, product images, avatars, screenshots.",
 avoid="Lightboxes that fade in from nowhere, losing the link to the thumbnail.",
 a11y="Thumbnail is a button; the large view is a dialog closed by click, Escape or its close button; focus returns.",
 html='<div class="zm"><button class="th" aria-label="Open image"><span class="art"></span></button><div class="ov" role="dialog" aria-modal="true" aria-label="Image preview" hidden><span class="art big" role="img" aria-label="Gradient artwork, large"></span><button class="ui-btn close">Close</button></div></div>',
 css=""".r07 .zm { width: 100%; height: 200px; display: grid; place-items: center; }
.r07 .th { width: 90px; height: 60px; padding: 0; border: 0; border-radius: 8px; overflow: hidden; cursor: zoom-in; }
.r07 .art { display: block; width: 100%; height: 100%; background: linear-gradient(135deg, #7C3AED, #EC4899 55%, #F59E0B); }
.r07 .ov { position: absolute; inset: 0; background: rgba(0,0,0,.6); display: grid; place-items: center; align-content: center; gap: 10px; }
.r07 .ov[hidden] { display: none; }
.r07 .big { width: 300px; height: 168px; border-radius: 12px; transform-origin: top left; cursor: zoom-out; }""",
 js="""const th = root.querySelector('.th'), ov = root.querySelector('.ov'), big = root.querySelector('.big');
const delta = () => {
  const a = th.getBoundingClientRect(), b = big.getBoundingClientRect();
  return `translate(${a.left - b.left}px, ${a.top - b.top}px) scale(${a.width / b.width}, ${a.height / b.height})`;
};
const o = () => ({ duration: Animate.ms('dur-4'), easing: Animate.ease('out') });
th.addEventListener('click', () => {
  ov.hidden = false;
  big.animate([{ transform: delta() }, { transform: 'none' }], o());
  ov.animate([{ backgroundColor: 'rgba(0,0,0,0)' }, { backgroundColor: 'rgba(0,0,0,.6)' }], o());
  ov.querySelector('.close').focus();
});
const close = () => {
  big.animate([{ transform: 'none' }, { transform: delta() }], { ...o(), fill: 'forwards' });
  ov.animate([{ backgroundColor: 'rgba(0,0,0,.6)' }, { backgroundColor: 'rgba(0,0,0,0)' }], { ...o(), fill: 'forwards' }).onfinish = () => {
    ov.hidden = true; ov.getAnimations({ subtree: true }).forEach(a => a.cancel()); th.focus();
  };
};
big.addEventListener('click', close); ov.querySelector('.close').addEventListener('click', close);
ov.addEventListener('keydown', e => { if (e.key === 'Escape') close(); });""",
 steps=[("click", ".th"), ("wait", 40), ("expect", "T.sx(root.querySelector('.big')) < 0.8", "motion"), ("wait", 400),
        ("expect", "!root.querySelector('.ov').hidden && Math.abs(T.sx(root.querySelector('.big')) - 1) < 0.001"),
        ("key", "Escape"), ("wait", 450), ("expect", "root.querySelector('.ov').hidden && document.activeElement === root.querySelector('.th')")]),

dict(id="r08", name="Logo marquee", src="",
 spec="a row of logos scrolls left forever (two copies, translateX 0 -> -50%, 20 s linear); hover pauses it; reduced motion shows a static row",
 use="'Trusted by' strips on marketing pages.",
 avoid="Fast marquees, or marquees of text people need to read.",
 a11y="The duplicate copy is aria-hidden; pause on hover and focus; static with reduced motion.",
 html='<div class="mq" aria-label="Customers"><div class="track a-loop"><ul><li>Northwind</li><li>Acme</li><li>Globex</li><li>Initech</li><li>Umbrella</li></ul><ul aria-hidden="true"><li>Northwind</li><li>Acme</li><li>Globex</li><li>Initech</li><li>Umbrella</li></ul></div></div>',
 css=""".r08 .mq { width: 300px; overflow: hidden; -webkit-mask: linear-gradient(90deg, transparent, #000 15%, #000 85%, transparent); mask: linear-gradient(90deg, transparent, #000 15%, #000 85%, transparent); }
.r08 .track { display: flex; width: max-content; animation: r08m 20s linear infinite; }
.r08 .mq:hover .track, .r08 .mq:focus-within .track { animation-play-state: paused; }
.r08 ul { display: flex; gap: 28px; margin: 0; padding: 0 14px; list-style: none; }
.r08 li { font: 800 18px system-ui, sans-serif; color: #A1A1AA; white-space: nowrap; }
@keyframes r08m { to { transform: translateX(-50%); } }""",
 js="",
 steps=[("expect", "getComputedStyle(root.querySelector('.track')).animationName === 'r08m'", "motion"), ("expect", "getComputedStyle(root.querySelector('.track')).animationName === 'none'", "reduced"), ("hover", ".mq"), ("wait", 100),
        ("expect", "getComputedStyle(root.querySelector('.track')).animationPlayState === 'paused'", "motion")]),

dict(id="r09", name="Pointer parallax", src="",
 spec="three layers shift with the pointer by 4, 10 and 18 px (front moves most), 300 ms ease-out; flat on touch and reduced motion",
 use="Hero illustrations and product shots.",
 avoid="Large shifts that make text hard to read, or parallax on long scrolling pages that causes motion sickness.",
 a11y="Decorative layers are aria-hidden; disabled with reduced motion.",
 html='<div class="px" aria-hidden="true"><span class="l1"></span><span class="l2"></span><span class="l3"></span></div>',
 css=""".r09 .px { position: relative; width: 260px; height: 170px; border-radius: 14px; background: #17181B; overflow: hidden; }
.r09 .px span { position: absolute; border-radius: 50%; transition: transform var(--a-dur-4) var(--a-ease-out); }
.r09 .l1 { width: 160px; height: 160px; left: -30px; top: 30px; background: #1E3A8A; }
.r09 .l2 { width: 100px; height: 100px; right: 20px; top: -20px; background: #7C3AED; }
.r09 .l3 { width: 50px; height: 50px; left: 120px; top: 70px; background: #A3E635; }""",
 js="""const px = root.querySelector('.px'), layers = [[px.querySelector('.l1'), 4], [px.querySelector('.l2'), 10], [px.querySelector('.l3'), 18]];
if (Animate.finePointer()) {
  px.addEventListener('pointermove', e => {
    if (Animate.reduced()) return;
    const r = px.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
    layers.forEach(([el, d]) => { el.style.transform = `translate(${x * d * 2}px, ${y * d * 2}px)`; });
  });
  px.addEventListener('pointerleave', () => layers.forEach(([el]) => { el.style.transform = ''; }));
}""",
 steps=[("move", ".px", 0.98, 0.98), ("wait", 400),
        ("expect", "T.tx(root.querySelector('.l3')) > 15 && T.tx(root.querySelector('.l3')) > T.tx(root.querySelector('.l1')) * 3", "motion")]),

dict(id="r10", name="Animated focus border", src="",
 spec="when the field is focused, a conic gradient border rotates around it (3 s linear loop) and fades in (220 ms)",
 use="One special input: AI prompt, search on a landing page, promo code.",
 avoid="Using it on every input; using it as the only focus indicator.",
 a11y="A normal focus outline stays; the loop stops with reduced motion.",
 html='<label class="gb"><span class="ring a-loop" aria-hidden="true"></span><input class="ui-input" placeholder="Ask anything…" aria-label="Ask anything"></label>',
 css="""@property --r10a { syntax: '<angle>'; inherits: false; initial-value: 0deg; }
.r10 .gb { position: relative; display: block; width: 270px; padding: 2px; border-radius: 12px; }
.r10 .ring { position: absolute; inset: 0; border-radius: 12px; opacity: 0; transition: opacity var(--a-dur-3) var(--a-ease-out);
  background: conic-gradient(from var(--r10a), #A3E635, #22D3EE, #A855F7, #A3E635); animation: r10s 3s linear infinite; }
.r10 .gb:focus-within .ring { opacity: 1; }
.r10 .gb input { position: relative; border-color: transparent; border-radius: 10px; }
@keyframes r10s { to { --r10a: 360deg; } }""",
 js="",
 steps=[("click", "input"), ("wait", 350), ("expect", "T.op(root.querySelector('.ring')) > 0.99"), ("expect", "getComputedStyle(root.querySelector('.ring')).animationName === 'r10s'", "motion")]),

dict(id="r11", name="Stats count up in view", src="",
 spec="when the stats block becomes visible, each number counts up from 0 (900 ms, ease-out cubic), once",
 use="'By the numbers' sections on landing pages.",
 avoid="Counting again on every scroll; counting tiny numbers (3 -> 3 looks broken).",
 a11y="Final values are in the text; reduced motion shows them instantly.",
 html='<div class="ui-card cu"><p class="ui-muted">Scroll down inside this card</p><div class="pad"></div><div class="stats"><div><b class="n a-tnum" data-to="12000" data-suffix="+">0</b><span class="ui-muted">teams</span></div><div><b class="n a-tnum" data-to="99.9" data-dec="1" data-suffix="%">0</b><span class="ui-muted">uptime</span></div></div></div>',
 css=""".r11 .cu { width: 270px; height: 190px; overflow: auto; }
.r11 .pad { height: 220px; }
.r11 .stats { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; padding-bottom: 10px; }
.r11 .stats div { display: grid; } .r11 .n { font: 800 26px system-ui, sans-serif; }""",
 js="""Animate.inView(root.querySelectorAll('.n'), el => Animate.count(el, parseFloat(el.dataset.to), { duration: 900, decimals: +(el.dataset.dec || 0), suffix: el.dataset.suffix || '' }), { root: root.querySelector('.cu'), threshold: 0.5 });""",
 steps=[("expect", "root.querySelector('.n').textContent === '0'"), ("eval", "const c = root.querySelector('.cu'); c.scrollTop = c.scrollHeight"), ("wait", 1200),
        ("expect", "root.querySelectorAll('.n')[0].textContent === '12,000+' && root.querySelectorAll('.n')[1].textContent === '99.9%'")]),

dict(id="r12", name="Carousel with direction", src="",
 spec="slides move as one track (translateX by whole slides, 300 ms ease-out); the active dot stretches into a pill (width 8 -> 20 px)",
 use="Testimonials, onboarding cards, feature tours.",
 avoid="Auto-advancing carousels (people cannot read them); fades that hide direction.",
 a11y="Prev/Next buttons and arrow keys; slides are labelled 'n of N'; hidden slides are inert.",
 html='<div class="ui-card cr" role="region" aria-roledescription="carousel" aria-label="Testimonials"><div class="vp"><div class="tr"><div class="sl" aria-label="1 of 3">“Setup took ten minutes.”</div><div class="sl" aria-label="2 of 3" inert>“Our team finally ships on time.”</div><div class="sl" aria-label="3 of 3" inert>“Support answers in minutes.”</div></div></div><div class="ctl"><button class="ui-btn dark pv" aria-label="Previous">←</button><span class="dots"><i class="on"></i><i></i><i></i></span><button class="ui-btn dark nx" aria-label="Next">→</button></div></div>',
 css=""".r12 .cr { width: 280px; display: grid; gap: 12px; }
.r12 .vp { overflow: hidden; }
.r12 .tr { display: flex; transition: transform var(--a-dur-4) var(--a-ease-out); }
.r12 .sl { flex: 0 0 100%; min-height: 60px; display: grid; place-items: center; text-align: center; font-weight: 600; padding: 0 10px; }
.r12 .ctl { display: flex; justify-content: space-between; align-items: center; }
.r12 .dots { display: flex; gap: 6px; }
.r12 .dots i { width: 8px; height: 8px; border-radius: 4px; background: #3A3B40; transition: width var(--a-dur-4) var(--a-ease-out), background-color var(--a-dur-3) var(--a-ease-out); }
.r12 .dots i.on { width: 20px; background: #F4F4F5; }""",
 js="""const tr = root.querySelector('.tr'), sl = [...root.querySelectorAll('.sl')], dots = [...root.querySelectorAll('.dots i')];
let i = 0;
const go = d => {
  i = (i + d + sl.length) % sl.length;
  tr.style.transform = `translateX(${-i * 100}%)`;
  sl.forEach((s, k) => { s.inert = k !== i; });
  dots.forEach((x, k) => x.classList.toggle('on', k === i));
};
root.querySelector('.nx').addEventListener('click', () => go(1));
root.querySelector('.pv').addEventListener('click', () => go(-1));
root.querySelector('.cr').addEventListener('keydown', e => { if (e.key === 'ArrowRight') go(1); if (e.key === 'ArrowLeft') go(-1); });""",
 steps=[("click", ".nx"), ("wait", 450),
        ("expect", "Math.abs(T.tx(root.querySelector('.tr')) + root.querySelector('.vp').offsetWidth) < 1 && root.querySelectorAll('.dots i')[1].offsetWidth === 20")]),

dict(id="r13", name="Back to top", src="",
 spec="the button fades in and rises 8 px after 120 px of scrolling (220 ms); clicking scrolls smoothly to the top (instant with reduced motion)",
 use="Long pages, documentation, feeds.",
 avoid="Back-to-top buttons that cover content or appear immediately.",
 a11y="A real button with a label; focus moves to the top heading after scrolling.",
 html='<div class="ui-card bt"><h3 tabindex="-1">Changelog</h3><div class="body"></div><button class="ui-btn up" aria-label="Back to top">↑</button></div>',
 css=""".r13 .bt { position: relative; width: 270px; height: 200px; overflow: auto; }
.r13 h3 { margin: 0 0 8px; outline: none; }
.r13 .up { position: sticky; bottom: 0; left: 100%; display: block; margin-left: auto; width: 36px; height: 36px; padding: 0; border-radius: 50%;
  opacity: 0; transform: translateY(var(--a-rise)); pointer-events: none; transition: opacity var(--a-dur-3) var(--a-ease-out), transform var(--a-dur-3) var(--a-ease-out); }
.r13 .up.on { opacity: 1; transform: none; pointer-events: auto; }""",
 js="""const bt = root.querySelector('.bt'), up = root.querySelector('.up');
root.querySelector('.body').innerHTML = Array.from({ length: 14 }, (_, i) => `<p class="ui-muted">v1.${14 - i}: improvements and fixes.</p>`).join('');
bt.addEventListener('scroll', () => up.classList.toggle('on', bt.scrollTop > 120), { passive: true });
up.addEventListener('click', () => { bt.scrollTo({ top: 0, behavior: Animate.reduced() ? 'auto' : 'smooth' }); root.querySelector('h3').focus({ preventScroll: true }); });""",
 steps=[("eval", "root.querySelector('.bt').scrollTop = 300"), ("wait", 350), ("expect", "T.op(root.querySelector('.up')) > 0.99"),
        ("click", ".up"), ("wait", 1000), ("expect", "root.querySelector('.bt').scrollTop === 0")]),
]

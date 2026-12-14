ENTRIES = [
dict(id="n01", name="Tab indicator", src="Video 1 · 02/13",
 spec="one highlight slides from the old tab to the new one; position and width animate together, 300 ms ease-out",
 use="Tabs, segmented controls, filters: the movement shows where you came from and where you are.",
 avoid="Each tab having its own background that blinks on and off.",
 a11y="role=tablist/tab with aria-selected; Left/Right arrow keys move between tabs.",
 html='<div class="ui-card tabs" role="tablist"><span class="ind" aria-hidden="true"></span><button role="tab" aria-selected="true">Overview</button><button role="tab" aria-selected="false" tabindex="-1">Analytics</button><button role="tab" aria-selected="false" tabindex="-1">Activity</button></div>',
 css=""".n01 .tabs { position: relative; display: flex; gap: 2px; padding: 4px; border-radius: 12px; }
.n01 [role=tab] { position: relative; z-index: 1; border: 0; background: none; color: #A1A1AA; font: 500 13px system-ui, sans-serif;
  padding: 9px 15px; border-radius: 8px; cursor: pointer; transition: color var(--a-dur-3) var(--a-ease-out); }
.n01 [role=tab][aria-selected=true] { color: #111; }
.n01 .ind { position: absolute; top: 4px; bottom: 4px; left: 0; width: 0; border-radius: 8px; background: #F4F4F5;
  transition: transform var(--a-dur-4) var(--a-ease-out), width var(--a-dur-4) var(--a-ease-out); }""",
 js="""const tabs = [...root.querySelectorAll('[role=tab]')], ind = root.querySelector('.ind');
const place = t => { ind.style.width = t.offsetWidth + 'px'; ind.style.transform = `translateX(${t.offsetLeft}px)`; };
const select = t => {
  tabs.forEach(x => { x.setAttribute('aria-selected', x === t); x.tabIndex = x === t ? 0 : -1; });
  place(t);
};
tabs.forEach(t => t.addEventListener('click', () => select(t)));
root.querySelector('[role=tablist]').addEventListener('keydown', e => {
  const i = tabs.indexOf(document.activeElement);
  if (i < 0 || (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft')) return;
  const n = tabs[(i + (e.key === 'ArrowRight' ? 1 : tabs.length - 1)) % tabs.length];
  n.focus(); select(n);
});
ind.style.transition = 'none'; place(tabs[0]); ind.offsetWidth; ind.style.transition = '';""",
 steps=[("click", "[role=tab]:nth-of-type(3)"), ("wait", 450),
        ("expect", "(() => { const t = root.querySelectorAll('[role=tab]')[2], i = root.querySelector('.ind'); return Math.abs(T.tx(i) - t.offsetLeft) < 1 && Math.abs(i.offsetWidth - t.offsetWidth) < 1; })()"),
        ("key", "ArrowLeft"), ("wait", 450),
        ("expect", "root.querySelectorAll('[role=tab]')[1].getAttribute('aria-selected') === 'true'")]),

dict(id="n02", name="Slide direction", src="Video 1 · 09/13",
 spec="going forward, the new step slides in from the right (24 px) while the old one leaves left; going back, the reverse; 300 ms ease-out",
 use="Wizards, onboarding, multi-step forms, carousels: the direction tells people where they are going.",
 avoid="The same fade for forward and back, which hides the direction.",
 a11y="Step counter text updates (Step 2 / 3); reduced motion turns it into an instant swap.",
 html='<div class="ui-card wiz"><div class="ui-muted step" aria-live="polite">Step 1 / 3</div><div class="view"><div class="pane">Name project</div></div><div class="nav"><button class="ui-btn ghost back">Back</button><button class="ui-btn next">Next</button></div></div>',
 css=""".n02 .wiz { width: 240px; display: grid; gap: 8px; }
.n02 .view { display: grid; height: 70px; overflow: hidden; align-items: center; }
.n02 .pane { grid-area: 1 / 1; font-weight: 700; font-size: 17px; }
.n02 .nav { display: flex; justify-content: space-between; }""",
 js="""const view = root.querySelector('.view'), stepEl = root.querySelector('.step');
const names = ['Name project', 'Invite team', 'Pick template'];
let i = 0;
function go(d) {
  const j = i + d;
  if (j < 0 || j >= names.length) return;
  i = j;
  const old = view.querySelector('.pane:last-child');
  const nu = document.createElement('div');
  nu.className = 'pane'; nu.textContent = names[i];
  view.appendChild(nu);
  stepEl.textContent = `Step ${i + 1} / 3`;
  const x = 24 * d, dur = Animate.ms('dur-4'), ease = Animate.ease('out');
  nu.animate([{ transform: `translateX(${x}px)`, opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: dur, easing: ease });
  old.animate([{ transform: 'none', opacity: 1 }, { transform: `translateX(${-x}px)`, opacity: 0 }],
    { duration: dur * 0.7, easing: ease, fill: 'forwards' }).onfinish = () => old.remove();
}
root.querySelector('.next').addEventListener('click', () => go(1));
root.querySelector('.back').addEventListener('click', () => go(-1));""",
 steps=[("click", ".next"), ("wait", 40), ("expect", "T.tx(root.querySelector('.pane:last-child')) > 2", "motion"), ("wait", 450),
        ("expect", "root.querySelector('.pane:last-child').textContent === 'Invite team' && root.querySelectorAll('.pane').length === 1"),
        ("click", ".back"), ("wait", 40), ("expect", "T.tx(root.querySelector('.pane:last-child')) < -2", "motion")]),

dict(id="n03", name="Hover highlight that follows", src="",
 spec="one shared highlight glides between nav items under the pointer (position + width, 220 ms); first entry appears in place without sliding",
 use="Top navigation, sidebars, menus with several items close together.",
 avoid="Sliding in from the left edge on first hover.",
 a11y="Follows keyboard focus too; links stay normal links.",
 html='<nav class="ui-card nv" aria-label="Main"><span class="hl" aria-hidden="true"></span><a href="#">Docs</a><a href="#">Pricing</a><a href="#">Blog</a><a href="#">Changelog</a></nav>',
 css=""".n03 .nv { position: relative; display: flex; padding: 4px; }
.n03 .nv a { position: relative; z-index: 1; color: #D4D4D8; text-decoration: none; padding: 8px 12px; font: 500 13px system-ui, sans-serif; }
.n03 .hl { position: absolute; top: 4px; bottom: 4px; left: 0; width: 0; border-radius: 8px; background: #2A2B30; opacity: 0;
  transition: transform var(--a-dur-3) var(--a-ease-out), width var(--a-dur-3) var(--a-ease-out), opacity var(--a-dur-2) var(--a-ease-out); }""",
 js="""const nv = root.querySelector('.nv'), hl = root.querySelector('.hl');
const to = a => {
  const snap = hl.style.opacity !== '1';
  if (snap) hl.style.transition = 'opacity var(--a-dur-2) var(--a-ease-out)';
  hl.style.width = a.offsetWidth + 'px'; hl.style.transform = `translateX(${a.offsetLeft}px)`; hl.style.opacity = '1';
  if (snap) { hl.offsetWidth; hl.style.transition = ''; }
};
nv.querySelectorAll('a').forEach(a => {
  a.addEventListener('pointerenter', () => to(a));
  a.addEventListener('focus', () => to(a));
  a.addEventListener('click', e => e.preventDefault());
});
nv.addEventListener('pointerleave', () => { hl.style.opacity = '0'; });
nv.addEventListener('focusout', e => { if (!nv.contains(e.relatedTarget)) hl.style.opacity = '0'; });""",
 steps=[("hover", "a:nth-of-type(2)"), ("wait", 300),
        ("expect", "Math.abs(T.tx(root.querySelector('.hl')) - root.querySelectorAll('a')[1].offsetLeft) < 1 && T.op(root.querySelector('.hl')) > 0.95"),
        ("hover", "a:nth-of-type(4)"), ("wait", 350),
        ("expect", "Math.abs(T.tx(root.querySelector('.hl')) - root.querySelectorAll('a')[3].offsetLeft) < 1")]),

dict(id="n04", name="Underline draw", src="",
 spec="underline grows from the left on hover (scaleX 0 -> 1) and leaves to the right; 220 ms ease-out",
 use="Inline navigation links and footer links.",
 avoid="Animating width or text-decoration (janky); thick underlines.",
 a11y="Also on :focus-visible.",
 html='<nav class="links" aria-label="Footer"><a href="#">Product</a><a href="#">Company</a><a href="#">Careers</a></nav>',
 css=""".n04 .links { display: flex; gap: 22px; }
.n04 .links a { position: relative; color: #EDEDED; text-decoration: none; font-weight: 600; padding: 4px 0; }
.n04 .links a::after { content: ''; position: absolute; left: 0; right: 0; bottom: 0; height: 2px; background: #A3E635;
  transform: scaleX(0); transform-origin: right; transition: transform var(--a-dur-3) var(--a-ease-out); }
.n04 .links a:hover::after, .n04 .links a:focus-visible::after { transform: scaleX(1); transform-origin: left; }""",
 js="root.querySelectorAll('a').forEach(a => a.addEventListener('click', e => e.preventDefault()));",
 steps=[("hover", "a:nth-of-type(2)"), ("wait", 350),
        ("expect", "new DOMMatrix(getComputedStyle(root.querySelectorAll('a')[1], '::after').transform).a > 0.99")]),

dict(id="n05", name="Accordion", src="",
 spec="panel height opens with grid-template-rows 0fr -> 1fr (no measuring), chevron rotates 180°; 300 ms ease-out",
 use="FAQs, settings groups, filters.",
 avoid="max-height hacks (wrong timing) or display:none toggles (no motion).",
 a11y="button with aria-expanded and aria-controls; content stays in the accessibility tree only when open (inert when closed).",
 html='<div class="ui-card acc"><button class="hd" aria-expanded="false" aria-controls="n05-panel">What is included? <svg class="ui-icon chev" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button><div class="bd" id="n05-panel" inert><div class="in"><p>All 104 animations, the motion tokens and the audit script.</p></div></div></div>',
 css=""".n05 .acc { width: 280px; padding: 6px 14px; }
.n05 .hd { width: 100%; display: flex; justify-content: space-between; align-items: center; background: none; border: 0; color: #EDEDED;
  font: 600 14px system-ui, sans-serif; padding: 10px 0; cursor: pointer; }
.n05 .chev { transition: transform var(--a-dur-4) var(--a-ease-out); }
.n05 .bd { display: grid; grid-template-rows: 0fr; transition: grid-template-rows var(--a-dur-4) var(--a-ease-out); }
.n05 .in { overflow: hidden; }
.n05 .in p { margin: 0; padding: 0 0 12px; color: #A1A1AA; font-size: 13px; }
.n05 .acc.open .bd { grid-template-rows: 1fr; }
.n05 .acc.open .chev { transform: rotate(180deg); }""",
 js="""const acc = root.querySelector('.acc'), hd = acc.querySelector('.hd'), bd = acc.querySelector('.bd');
hd.addEventListener('click', () => {
  const open = acc.classList.toggle('open');
  hd.setAttribute('aria-expanded', open);
  bd.inert = !open;
});""",
 steps=[("expect", "root.querySelector('.bd').getBoundingClientRect().height < 1"), ("click", ".hd"), ("wait", 450),
        ("expect", "root.querySelector('.bd').getBoundingClientRect().height > 20 && !root.querySelector('.bd').inert")]),

dict(id="n06", shot=2, name="Dropdown from its trigger", src="",
 spec="menu scales 0.96 -> 1 and fades from the corner touching the trigger (transform-origin top left); open 220 ms, close 160 ms",
 use="Menus, selects, account menus.",
 avoid="Menus that grow from their centre or slide in from far away.",
 a11y="aria-expanded on the trigger; Escape and outside click close; focus returns to the trigger.",
 html='<div class="dd"><button class="ui-btn dark trig" aria-expanded="false" aria-haspopup="menu">Options ▾</button><div class="ui-card menu" role="menu"><button role="menuitem">Rename</button><button role="menuitem">Duplicate</button><button role="menuitem">Archive</button></div></div>',
 css=""".n06 { place-items: start center; }
.n06 .dd { position: relative; margin-top: 6px; }
.n06 .menu { position: absolute; top: calc(100% + 6px); left: 0; min-width: 170px; padding: 6px; display: grid; transform-origin: top left;
  opacity: 0; transform: scale(.96) translateY(-4px); visibility: hidden; pointer-events: none;
  transition: opacity var(--a-dur-2) var(--a-ease-out), transform var(--a-dur-2) var(--a-ease-in), visibility 0s var(--a-dur-2); }
.n06 .dd.open .menu { opacity: 1; transform: none; visibility: visible; pointer-events: auto;
  transition: opacity var(--a-dur-2) var(--a-ease-out), transform var(--a-dur-3) var(--a-ease-out), visibility 0s; }
.n06 [role=menuitem] { text-align: left; background: none; border: 0; color: #EDEDED; font: 500 13px system-ui, sans-serif; padding: 8px 10px; border-radius: 7px; cursor: pointer; }
.n06 [role=menuitem]:hover, .n06 [role=menuitem]:focus-visible { background: #26272C; }""",
 js="""const dd = root.querySelector('.dd'), trig = dd.querySelector('.trig');
const set = open => { dd.classList.toggle('open', open); trig.setAttribute('aria-expanded', open); if (open) dd.querySelector('[role=menuitem]').focus(); };
trig.addEventListener('click', () => set(!dd.classList.contains('open')));
document.addEventListener('pointerdown', e => { if (!dd.contains(e.target)) set(false); });
dd.addEventListener('keydown', e => { if (e.key === 'Escape') { set(false); trig.focus(); } });""",
 steps=[("click", ".trig"), ("wait", 300), ("expect", "T.op(root.querySelector('.menu')) > 0.99 && document.activeElement.getAttribute('role') === 'menuitem'"),
        ("key", "Escape"), ("wait", 250), ("expect", "getComputedStyle(root.querySelector('.menu')).visibility === 'hidden' && document.activeElement === root.querySelector('.trig')")]),

dict(id="n07", name="Tooltip with smart delay", src="",
 spec="first tooltip waits 300 ms, then fades and rises 4 px (160 ms); moving to a neighbour within 300 ms shows its tooltip instantly",
 use="Icon buttons in toolbars.",
 avoid="Tooltips that flash on every pass of the pointer, or that make people wait again for each neighbour.",
 a11y="role=tooltip linked with aria-describedby; also shows on keyboard focus; Escape hides.",
 html='<div class="ui-card tb"><span class="tw"><button class="ui-btn dark ic" aria-describedby="n07-t1">B</button><span class="tip" role="tooltip" id="n07-t1">Bold</span></span><span class="tw"><button class="ui-btn dark ic" aria-describedby="n07-t2"><i>I</i></button><span class="tip" role="tooltip" id="n07-t2">Italic</span></span><span class="tw"><button class="ui-btn dark ic" aria-describedby="n07-t3"><u>U</u></button><span class="tip" role="tooltip" id="n07-t3">Underline</span></span></div>',
 css=""".n07 .tb { display: flex; gap: 6px; padding: 6px; margin-top: 40px; }
.n07 .tw { position: relative; display: inline-block; }
.n07 .ic { width: 36px; height: 36px; padding: 0; }
.n07 .tip { position: absolute; bottom: calc(100% + 8px); left: 50%; translate: -50% 0; white-space: nowrap; background: #F4F4F5; color: #111;
  font: 600 12px system-ui, sans-serif; padding: 5px 8px; border-radius: 6px; pointer-events: none; opacity: 0; transform: translateY(4px);
  transition: opacity var(--a-dur-2) var(--a-ease-out), transform var(--a-dur-2) var(--a-ease-out); }
.n07 .tw.show .tip { opacity: 1; transform: none; }
.n07 .tw.instant .tip { transition: none; }""",
 js="""let lastHide = 0, timer = null;
const all = [...root.querySelectorAll('.tw')];
const show = (w, instant) => { all.forEach(x => x !== w && x.classList.remove('show')); w.classList.toggle('instant', instant); w.classList.add('show'); };
all.forEach(w => {
  const enter = () => {
    clearTimeout(timer);
    const warm = all.some(x => x.classList.contains('show')) || performance.now() - lastHide < 300;
    if (warm) show(w, true); else timer = setTimeout(() => show(w, false), 300);
  };
  const leave = () => { clearTimeout(timer); if (w.classList.contains('show')) { w.classList.remove('show'); lastHide = performance.now(); } };
  w.addEventListener('pointerenter', enter); w.addEventListener('pointerleave', leave);
  w.addEventListener('focusin', enter); w.addEventListener('focusout', leave);
  w.addEventListener('keydown', e => { if (e.key === 'Escape') leave(); });
});""",
 steps=[("hover", ".tw:nth-of-type(1) button"), ("wait", 150), ("expect", "!root.querySelectorAll('.tw')[0].classList.contains('show')"),
        ("wait", 400), ("expect", "root.querySelectorAll('.tw')[0].classList.contains('show')"),
        ("hover", ".tw:nth-of-type(2) button"), ("wait", 40), ("expect", "root.querySelectorAll('.tw')[1].classList.contains('show')")]),

dict(id="n08", shot=2, name="Modal dialog", src="",
 spec="backdrop fades (220 ms); panel rises 8 px and scales 0.96 -> 1 (220 ms ease-out); closing is faster (160 ms ease-in)",
 use="Confirmations and short focused tasks.",
 avoid="Slow, bouncy modals; exits as slow as entrances.",
 a11y="role=dialog aria-modal; focus moves in and returns to the opener; Escape closes.",
 html='<button class="ui-btn open">Open dialog</button><div class="scrim" hidden><div class="ui-card dlg" role="dialog" aria-modal="true" aria-label="Invite teammates"><b>Invite teammates</b><div class="ui-muted">They get access to every project.</div><button class="ui-btn close">Done</button></div></div>',
 css=""".n08 .scrim { position: absolute; inset: 0; display: grid; place-items: center; background: rgba(0,0,0,.55); }
.n08 .scrim[hidden] { display: none; }
.n08 .dlg { width: 230px; display: grid; gap: 8px; }""",
 js="""const openB = root.querySelector('.open'), scrim = root.querySelector('.scrim'), dlg = root.querySelector('.dlg'), closeB = root.querySelector('.close');
const open = () => {
  scrim.hidden = false;
  scrim.animate([{ opacity: 0 }, { opacity: 1 }], { duration: Animate.ms('dur-3'), easing: Animate.ease('out') });
  dlg.animate([{ opacity: 0, transform: 'translateY(8px) scale(.96)' }, { opacity: 1, transform: 'none' }], { duration: Animate.ms('dur-3'), easing: Animate.ease('out') });
  closeB.focus();
};
const close = () => {
  const o = { duration: Animate.ms('dur-2'), easing: Animate.ease('in'), fill: 'forwards' };
  dlg.animate([{ opacity: 1, transform: 'none' }, { opacity: 0, transform: 'scale(.98)' }], o);
  scrim.animate([{ opacity: 1 }, { opacity: 0 }], o).onfinish = () => { scrim.hidden = true; scrim.getAnimations().forEach(a => a.cancel()); dlg.getAnimations().forEach(a => a.cancel()); openB.focus(); };
};
openB.addEventListener('click', open);
closeB.addEventListener('click', close);
scrim.addEventListener('keydown', e => { if (e.key === 'Escape') close(); });
scrim.addEventListener('click', e => { if (e.target === scrim) close(); });""",
 steps=[("click", ".open"), ("wait", 350), ("expect", "!root.querySelector('.scrim').hidden && T.op(root.querySelector('.dlg')) > 0.99"),
        ("key", "Escape"), ("wait", 300), ("expect", "root.querySelector('.scrim').hidden && document.activeElement === root.querySelector('.open')")]),

dict(id="n09", shot=4, name="Side drawer", src="",
 spec="panel slides in from the right edge (translateX 100% -> 0, 300 ms ease-out); closes in 220 ms ease-in",
 use="Filters, carts, details panels, mobile navigation.",
 avoid="Drawers that slide from the opposite side of their trigger.",
 a11y="Same rules as a dialog: focus in, Escape closes, focus back.",
 html='<button class="ui-btn open">Open filters</button><div class="shade" hidden><aside class="ui-card drw" role="dialog" aria-label="Filters"><b>Filters</b><label><input type="checkbox" checked> In stock</label><label><input type="checkbox"> On sale</label><button class="ui-btn close">Apply</button></aside></div>',
 css=""".n09 .shade { position: absolute; inset: 0; background: rgba(0,0,0,.45); }
.n09 .shade[hidden] { display: none; }
.n09 .drw { position: absolute; top: 8px; right: 8px; bottom: 8px; width: 180px; display: grid; align-content: start; gap: 10px; }
.n09 .drw label { font-size: 13px; display: flex; gap: 8px; }""",
 js="""const openB = root.querySelector('.open'), shade = root.querySelector('.shade'), drw = root.querySelector('.drw');
openB.addEventListener('click', () => {
  shade.hidden = false;
  shade.animate([{ opacity: 0 }, { opacity: 1 }], { duration: Animate.ms('dur-3') });
  drw.animate([{ transform: 'translateX(110%)' }, { transform: 'none' }], { duration: Animate.ms('dur-4'), easing: Animate.ease('out') });
  drw.querySelector('input').focus();
});
const close = () => {
  shade.animate([{ opacity: 1 }, { opacity: 0 }], { duration: Animate.ms('dur-3'), fill: 'forwards' });
  drw.animate([{ transform: 'none' }, { transform: 'translateX(110%)' }], { duration: Animate.ms('dur-3'), easing: Animate.ease('in'), fill: 'forwards' })
    .onfinish = () => { shade.hidden = true; shade.getAnimations().forEach(a => a.cancel()); drw.getAnimations().forEach(a => a.cancel()); openB.focus(); };
};
root.querySelector('.close').addEventListener('click', close);
shade.addEventListener('keydown', e => { if (e.key === 'Escape') close(); });""",
 steps=[("click", ".open"), ("wait", 60), ("expect", "T.tx(root.querySelector('.drw')) > 20", "motion"), ("wait", 400),
        ("expect", "Math.abs(T.tx(root.querySelector('.drw'))) < 0.5"), ("click", ".close"), ("wait", 350),
        ("expect", "root.querySelector('.shade').hidden")]),

dict(id="n10", shot=4, name="Bottom sheet, drag to dismiss", src="",
 spec="sheet rises from the bottom (300 ms ease-out) and follows the finger 1:1 when dragged down; release past 80 px dismisses (220 ms), otherwise it springs back",
 use="Mobile actions, share sheets, quick details.",
 avoid="Sheets that can only be closed with a button on touch devices.",
 a11y="A visible Close button and Escape also dismiss.",
 html='<button class="ui-btn open">Show sheet</button><div class="ui-card sheet" hidden><div class="grab" aria-hidden="true"></div><b>Share project</b><div class="ui-muted">Drag down to close</div><button class="ui-btn dark close">Close</button></div>',
 css=""".n10 .sheet { position: absolute; left: 8px; right: 8px; bottom: 0; border-radius: 16px 16px 0 0; display: grid; gap: 8px; padding-top: 8px; touch-action: none; }
.n10 .sheet[hidden] { display: none; }
.n10 .grab { width: 40px; height: 5px; border-radius: 3px; background: #3A3B40; margin: 0 auto 6px; }""",
 js="""const openB = root.querySelector('.open'), sheet = root.querySelector('.sheet');
const hide = from => {
  sheet.animate([{ transform: `translateY(${from}px)` }, { transform: 'translateY(110%)' }], { duration: Animate.ms('dur-3'), easing: Animate.ease('in'), fill: 'forwards' })
    .onfinish = () => { sheet.hidden = true; sheet.style.transform = ''; sheet.getAnimations().forEach(a => a.cancel()); openB.focus(); };
};
openB.addEventListener('click', () => {
  sheet.hidden = false;
  sheet.animate([{ transform: 'translateY(110%)' }, { transform: 'none' }], { duration: Animate.ms('dur-4'), easing: Animate.ease('out') });
  sheet.querySelector('.close').focus();
});
let y0 = null, dy = 0;
sheet.addEventListener('pointerdown', e => { if (e.target.closest('button')) return; y0 = e.clientY; dy = 0; sheet.setPointerCapture(e.pointerId); });
sheet.addEventListener('pointermove', e => { if (y0 === null) return; dy = Math.max(0, e.clientY - y0); sheet.style.transform = `translateY(${dy}px)`; });
const end = () => {
  if (y0 === null) return;
  y0 = null;
  if (dy > 80) { hide(dy); return; }
  sheet.style.transform = '';
  sheet.animate([{ transform: `translateY(${dy}px)` }, { transform: 'none' }], { duration: Animate.ms('dur-4'), easing: Animate.ease('spring') });
};
sheet.addEventListener('pointerup', end); sheet.addEventListener('pointercancel', end);
sheet.querySelector('.close').addEventListener('click', () => hide(0));
sheet.addEventListener('keydown', e => { if (e.key === 'Escape') hide(0); });""",
 steps=[("click", ".open"), ("wait", 400), ("drag", ".sheet b", 0, 40), ("wait", 500), ("expect", "!root.querySelector('.sheet').hidden"),
        ("drag", ".sheet b", 0, 140), ("wait", 400), ("expect", "root.querySelector('.sheet').hidden")]),

dict(id="n11", name="Sidebar collapse", src="",
 spec="sidebar width 180 -> 56 px (300 ms ease-out); labels fade out first (160 ms) so text never squashes",
 use="App shells with icon + label navigation.",
 avoid="Text that wraps or squeezes while the width animates.",
 a11y="Toggle has aria-expanded; collapsed items keep aria-labels.",
 html='<div class="shell"><nav class="ui-card side"><button class="tg" aria-expanded="true" aria-label="Collapse sidebar">⟨</button><a href="#" aria-label="Home"><span class="ico">⌂</span><span class="lb">Home</span></a><a href="#" aria-label="Projects"><span class="ico">▦</span><span class="lb">Projects</span></a><a href="#" aria-label="Settings"><span class="ico">⚙</span><span class="lb">Settings</span></a></nav></div>',
 css=""".n11 .side { width: 180px; padding: 8px; display: grid; gap: 4px; overflow: hidden; transition: width var(--a-dur-4) var(--a-ease-out); }
.n11 .side a { display: flex; align-items: center; gap: 10px; color: #EDEDED; text-decoration: none; padding: 8px; border-radius: 8px; white-space: nowrap; }
.n11 .side a:hover { background: #26272C; }
.n11 .ico { width: 20px; text-align: center; flex: none; }
.n11 .lb { transition: opacity var(--a-dur-2) var(--a-ease-out); }
.n11 .tg { justify-self: end; background: #26272C; color: #EDEDED; border: 0; border-radius: 7px; width: 30px; height: 30px; cursor: pointer;
  transition: transform var(--a-dur-4) var(--a-ease-out); }
.n11 .side.min { width: 56px; }
.n11 .side.min .lb { opacity: 0; }
.n11 .side.min .tg { transform: rotate(180deg); }""",
 js="""const side = root.querySelector('.side'), tg = root.querySelector('.tg');
tg.addEventListener('click', () => {
  const min = side.classList.toggle('min');
  tg.setAttribute('aria-expanded', !min);
  tg.setAttribute('aria-label', min ? 'Expand sidebar' : 'Collapse sidebar');
});
side.querySelectorAll('a').forEach(a => a.addEventListener('click', e => e.preventDefault()));""",
 steps=[("click", ".tg"), ("wait", 450), ("expect", "root.querySelector('.side').getBoundingClientRect().width < 60 && T.op(root.querySelector('.lb')) < 0.01")]),

dict(id="n12", name="Header that compacts on scroll", src="",
 spec="after 8 px of scroll the title scales to 0.85 from its left edge and a hairline shadow fades in (220 ms ease-out); transforms only, no layout change",
 use="Long pages and app screens with a large title.",
 avoid="Animating the header's height (content jumps under it).",
 a11y="No information is hidden; reduced motion makes the change instant.",
 html='<div class="ui-card sc"><header class="hdr"><b class="ttl">Inbox</b></header><div class="body"></div></div>',
 css=""".n12 .sc { width: 260px; height: 190px; overflow: auto; padding: 0; }
.n12 .hdr { position: sticky; top: 0; background: #17181B; padding: 12px 14px; z-index: 1; transition: box-shadow var(--a-dur-3) var(--a-ease-out); }
.n12 .ttl { display: inline-block; font-size: 22px; transform-origin: left center; transition: transform var(--a-dur-3) var(--a-ease-out); }
.n12 .hdr.compact { box-shadow: 0 1px 0 #2A2B30, 0 6px 14px rgba(0,0,0,.35); }
.n12 .hdr.compact .ttl { transform: scale(.85); }
.n12 .body { padding: 0 14px 14px; }""",
 js="""const sc = root.querySelector('.sc'), hdr = root.querySelector('.hdr'), body = root.querySelector('.body');
body.innerHTML = Array.from({ length: 12 }, (_, i) => `<div class="ui-row">Message ${i + 1}</div>`).join('');
sc.addEventListener('scroll', () => hdr.classList.toggle('compact', sc.scrollTop > 8), { passive: true });""",
 steps=[("eval", "root.querySelector('.sc').scrollTop = 120"), ("wait", 350),
        ("expect", "root.querySelector('.hdr').classList.contains('compact') && Math.abs(T.sx(root.querySelector('.ttl')) - 0.85) < 0.01")]),

dict(id="n13", name="Reading progress bar", src="",
 spec="a 3 px bar at the top scales with scroll position (scaleX = progress), updated once per frame; no transition so it never lags",
 use="Articles, docs, long forms.",
 avoid="Easing on a value that already tracks the finger: it feels late.",
 a11y="Decorative (aria-hidden); the page scroll is the real control.",
 html='<div class="ui-card sc"><div class="bar" aria-hidden="true"></div><div class="body"></div></div>',
 css=""".n13 .sc { position: relative; width: 260px; height: 190px; overflow: auto; padding: 0; }
.n13 .bar { position: sticky; top: 0; height: 3px; background: #A3E635; transform: scaleX(0); transform-origin: left; z-index: 1; }
.n13 .body { padding: 10px 14px; }""",
 js="""const sc = root.querySelector('.sc'), bar = root.querySelector('.bar');
root.querySelector('.body').innerHTML = Array.from({ length: 14 }, (_, i) => `<p class="ui-muted">Paragraph ${i + 1}. Scroll to read.</p>`).join('');
let raf = 0;
sc.addEventListener('scroll', () => {
  cancelAnimationFrame(raf);
  raf = requestAnimationFrame(() => {
    const max = sc.scrollHeight - sc.clientHeight;
    bar.style.transform = `scaleX(${max > 0 ? sc.scrollTop / max : 0})`;
  });
}, { passive: true });""",
 steps=[("eval", "const s = root.querySelector('.sc'); s.scrollTop = (s.scrollHeight - s.clientHeight) / 2"), ("wait", 150),
        ("expect", "Math.abs(T.sx(root.querySelector('.bar')) - 0.5) < 0.05")]),
]

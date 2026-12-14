ENTRIES = [
dict(id="t01", name="Floating toolbar on selection", src="Video 2 · 08/11",
 spec="when text is selected, a toolbar appears just above the selection's centre (anchor = selection bounds), scaling 0.96 -> 1 and fading in (160 ms); it hides when the selection collapses",
 use="Editors, comments, notes: format or comment right where someone has just selected.",
 avoid="Fixed toolbars far from the text; toolbars that cover the selection.",
 a11y="Toolbar is role=toolbar with labelled buttons; keyboard users get the same actions via shortcuts.",
 html='<div class="ui-card ft"><b>Project brief</b><p class="tx">QA signs off on Wednesday. Launch next Friday with the pricing page update.</p><div class="bar" role="toolbar" aria-label="Format" hidden><button aria-label="Bold"><b>B</b></button><button aria-label="Italic"><i>I</i></button><button aria-label="Link">🔗</button></div></div>',
 css=""".t01 .ft { position: relative; width: 290px; }
.t01 .tx { line-height: 1.6; margin: 8px 0 0; }
.t01 .bar { position: absolute; display: flex; gap: 2px; padding: 4px; background: #F4F4F5; border-radius: 9px; box-shadow: 0 8px 20px rgba(0,0,0,.4); translate: -50% -100%; transform-origin: bottom center; }
.t01 .bar[hidden] { display: none; }
.t01 .bar button { width: 30px; height: 28px; border: 0; border-radius: 6px; background: none; color: #111; cursor: pointer; }
.t01 .bar button:hover { background: #E4E4E7; }""",
 js="""const card = root.querySelector('.ft'), tx = root.querySelector('.tx'), bar = root.querySelector('.bar');
document.addEventListener('selectionchange', () => {
  const s = document.getSelection();
  const inside = s && s.rangeCount && !s.isCollapsed && tx.contains(s.anchorNode) && tx.contains(s.focusNode);
  if (!inside) { bar.hidden = true; return; }
  const r = s.getRangeAt(0).getBoundingClientRect(), c = card.getBoundingClientRect();
  bar.style.left = (r.left + r.width / 2 - c.left) + 'px';
  bar.style.top = (r.top - c.top - 8) + 'px';
  if (bar.hidden) {
    bar.hidden = false;
    bar.animate([{ opacity: 0, transform: 'scale(.96)' }, { opacity: 1, transform: 'none' }], { duration: Animate.ms('dur-2'), easing: Animate.ease('out') });
  }
});""",
 steps=[("eval", "const t = root.querySelector('.tx').firstChild, r = document.createRange(); r.setStart(t, 27); r.setEnd(t, 45); const s = document.getSelection(); s.removeAllRanges(); s.addRange(r);"),
        ("wait", 300),
        ("expect", "(() => { const b = root.querySelector('.bar'); if (b.hidden) return false; const br = b.getBoundingClientRect(), rr = document.getSelection().getRangeAt(0).getBoundingClientRect(); return br.bottom <= rr.top + 1 && Math.abs((br.left + br.width / 2) - (rr.left + rr.width / 2)) < 2 && T.op(b) > 0.99; })()"),
        ("eval", "document.getSelection().removeAllRanges()"), ("wait", 100), ("expect", "root.querySelector('.bar').hidden")]),

dict(id="t02", shot=1, name="Interruptible animation", src="Video 1 · 12/13",
 spec="if someone changes their mind halfway, the motion reverses from where it is right now (CSS transitions retarget from the current state) instead of finishing first and then jumping",
 use="Every open/close, show/hide and hover state. Prefer transitions (or springs) over fixed keyframes for anything a user can toggle quickly.",
 avoid="Keyframe animations that must finish before the next one starts ('waits, then jumps').",
 a11y="Fast, responsive toggles help everyone; reduced motion makes changes instant.",
 html='<div class="ui-card ia"><button class="ui-btn dark tg" aria-expanded="false">Menu</button><div class="clip"><nav class="pn"><a href="#">Projects</a><a href="#">Tasks</a><a href="#">Team</a></nav></div></div>',
 css=""".t02 .ia { width: 260px; display: grid; gap: 10px; }
.t02 .tg { justify-self: start; }
.t02 .clip { overflow: hidden; border-radius: 10px; }
.t02 .pn { display: grid; gap: 2px; background: #202125; padding: 6px; transform: translateX(-102%); transition: transform 600ms var(--a-ease-out); } /* motion-audit: ignore - long on purpose so you can interrupt it */
.t02 .pn a { color: #EDEDED; text-decoration: none; padding: 7px 9px; border-radius: 7px; }
.t02 .ia.open .pn { transform: none; }
@media (prefers-reduced-motion: reduce) { .t02 .pn { transition-duration: 1ms; } }""",
 js="""const ia = root.querySelector('.ia'), tg = root.querySelector('.tg');
tg.addEventListener('click', () => { const o = ia.classList.toggle('open'); tg.setAttribute('aria-expanded', o); });
root.querySelectorAll('.pn a').forEach(a => a.addEventListener('click', e => e.preventDefault()));""",
 steps=[("click", ".tg"), ("wait", 120), ("eval", "root._x = T.tx(root.querySelector('.pn'))"), ("click", ".tg"), ("wait", 60),
        ("expect", "(() => { const x = T.tx(root.querySelector('.pn')), W = root.querySelector('.pn').offsetWidth; return root._x > -W * 0.98 && x < root._x && x > -W * 1.02; })()", "motion"),
        ("wait", 700), ("expect", "T.tx(root.querySelector('.pn')) < -root.querySelector('.pn').offsetWidth * 0.99")]),

dict(id="t03", shot=2, name="Context menu from the pointer", src="",
 spec="right-click opens the menu with its corner at the pointer (transform-origin = that corner), scale 0.96 -> 1 + fade, 160 ms; flips to stay inside the area",
 use="File lists, canvases, tables with row actions.",
 avoid="Menus that animate from the centre of the screen.",
 a11y="Shift+F10 / the Menu key open it at the focused item; Escape closes; arrow keys move.",
 html='<div class="ca" tabindex="0" aria-label="Files area, press Shift F10 for actions"><span class="ui-muted">Right-click anywhere here</span><div class="ui-card cm" role="menu" hidden><button role="menuitem">Open</button><button role="menuitem">Rename</button><button role="menuitem">Delete</button></div></div>',
 css=""".t03 .ca { position: relative; width: 100%; height: 190px; border: 1px dashed #3A3B40; border-radius: 12px; display: grid; place-items: center; outline: none; }
.t03 .ca:focus-visible { border-color: #A3E635; }
.t03 .cm { position: absolute; padding: 5px; display: grid; min-width: 140px; }
.t03 .cm[hidden] { display: none; }
.t03 .cm button { text-align: left; background: none; border: 0; color: #EDEDED; font: 500 13px system-ui, sans-serif; padding: 7px 9px; border-radius: 6px; cursor: pointer; }
.t03 .cm button:hover, .t03 .cm button:focus-visible { background: #26272C; }""",
 js="""const ca = root.querySelector('.ca'), cm = root.querySelector('.cm');
const open = (x, y) => {
  cm.hidden = false;
  const W = ca.clientWidth, H = ca.clientHeight, w = cm.offsetWidth, h = cm.offsetHeight;
  const fx = x + w > W, fy = y + h > H;
  cm.style.left = (fx ? x - w : x) + 'px'; cm.style.top = (fy ? y - h : y) + 'px';
  cm.style.transformOrigin = `${fx ? 'right' : 'left'} ${fy ? 'bottom' : 'top'}`;
  cm.animate([{ opacity: 0, transform: 'scale(.96)' }, { opacity: 1, transform: 'none' }], { duration: Animate.ms('dur-2'), easing: Animate.ease('out') });
  cm.querySelector('button').focus();
};
ca.addEventListener('contextmenu', e => { e.preventDefault(); const r = ca.getBoundingClientRect(); open(e.clientX - r.left, e.clientY - r.top); });
ca.addEventListener('keydown', e => {
  if ((e.key === 'F10' && e.shiftKey) || e.key === 'ContextMenu') { e.preventDefault(); open(20, 20); }
  if (e.key === 'Escape') { cm.hidden = true; ca.focus(); }
  if (!cm.hidden && (e.key === 'ArrowDown' || e.key === 'ArrowUp')) {
    e.preventDefault();
    const its = [...cm.querySelectorAll('[role=menuitem]')], i = its.indexOf(document.activeElement);
    its[(i + (e.key === 'ArrowDown' ? 1 : its.length - 1)) % its.length].focus();
  }
});
document.addEventListener('pointerdown', e => { if (!cm.contains(e.target)) cm.hidden = true; });""",
 steps=[("rclick", ".ca"), ("wait", 250),
        ("expect", "!root.querySelector('.cm').hidden && T.op(root.querySelector('.cm')) > 0.99 && document.activeElement.getAttribute('role') === 'menuitem'"),
        ("key", "Escape"), ("expect", "root.querySelector('.cm').hidden && document.activeElement === root.querySelector('.ca')"),
        ("key", "Shift+F10"), ("wait", 200), ("expect", "!root.querySelector('.cm').hidden && document.activeElement.textContent === 'Open'"),
        ("key", "ArrowDown"), ("expect", "document.activeElement.textContent === 'Rename'"),
        ("key", "ArrowUp"), ("key", "ArrowUp"), ("expect", "document.activeElement.textContent === 'Delete'"),
        ("key", "Escape"), ("expect", "root.querySelector('.cm').hidden")]),

dict(id="t04", name="Command palette", src="",
 spec="the palette scales 0.98 -> 1 and fades in (220 ms); results reveal with a short stagger; the highlight slides between results as you arrow through (160 ms)",
 use="Power-user navigation (⌘K / Ctrl+K) in apps and docs.",
 avoid="Re-staggering results on every keystroke (it feels slow).",
 a11y="role=combobox + listbox; aria-activedescendant follows the highlight; Enter runs, Escape closes; the result is announced.",
 html='<div class="cp"><button class="ui-btn dark open">Search… <kbd>Ctrl K</kbd></button><div class="ui-card pal" hidden><input class="ui-input q" role="combobox" aria-expanded="true" aria-controls="t04-l" aria-label="Command" placeholder="Type a command"><div class="lw"><span class="hl" aria-hidden="true"></span><ul id="t04-l" role="listbox"></ul></div></div><p class="ui-muted res" aria-live="polite"></p></div>',
 css=""".t04 .cp { width: 290px; display: grid; gap: 8px; }
.t04 kbd { font: 600 11px ui-monospace, monospace; opacity: .7; margin-left: 8px; }
.t04 .pal { display: grid; gap: 8px; }
.t04 .pal[hidden] { display: none; }
.t04 .lw { position: relative; }
.t04 ul { list-style: none; margin: 0; padding: 0; position: relative; }
.t04 li { padding: 8px 10px; border-radius: 7px; font-size: 13px; cursor: pointer; }
.t04 li[hidden] { display: none; }
.t04 .hl { position: absolute; left: 0; right: 0; top: 0; height: 0; border-radius: 7px; background: #26272C; transition: transform var(--a-dur-2) var(--a-ease-out), height var(--a-dur-2) var(--a-ease-out); }""",
 js="""const openB = root.querySelector('.open'), pal = root.querySelector('.pal'), q = root.querySelector('.q'), ul = root.querySelector('ul'), hl = root.querySelector('.hl');
const cmds = ['Open settings', 'Settings: theme', 'New project', 'Invite teammate', 'Search docs', 'Sign out'];
ul.innerHTML = cmds.map((c, i) => `<li role="option" id="t04-o${i}">${c}</li>`).join('');
const items = [...ul.children];
let act = 0;
const vis = () => items.filter(li => !li.hidden);
const mark = () => {
  const v = vis(); act = Math.max(0, Math.min(act, v.length - 1));
  items.forEach(li => li.setAttribute('aria-selected', 'false'));
  const li = v[act]; if (!li) { hl.style.height = '0px'; return; }
  li.setAttribute('aria-selected', 'true'); q.setAttribute('aria-activedescendant', li.id);
  hl.style.height = li.offsetHeight + 'px'; hl.style.transform = `translateY(${li.offsetTop}px)`;
};
const open = () => {
  pal.hidden = false; q.value = ''; items.forEach(li => { li.hidden = false; }); act = 0;
  pal.animate([{ opacity: 0, transform: 'scale(.98)' }, { opacity: 1, transform: 'none' }], { duration: Animate.ms('dur-3'), easing: Animate.ease('out') });
  Animate.stagger(items, [{ opacity: 0, transform: 'translateY(4px)' }, { opacity: 1, transform: 'none' }], { duration: Animate.ms('dur-3'), gap: Animate.d(25) });
  q.focus(); mark();
};
openB.addEventListener('click', open);
document.addEventListener('keydown', e => { if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k' && root.contains(document.activeElement)) { e.preventDefault(); open(); } });
q.addEventListener('input', () => { const t = q.value.toLowerCase(); items.forEach(li => { li.hidden = !li.textContent.toLowerCase().includes(t); }); act = 0; mark(); });
q.addEventListener('keydown', e => {
  if (e.key === 'ArrowDown') { e.preventDefault(); act++; mark(); }
  if (e.key === 'ArrowUp') { e.preventDefault(); act--; mark(); }
  if (e.key === 'Enter') { e.preventDefault(); run(vis()[act]); }
  if (e.key === 'Escape') { pal.hidden = true; openB.focus(); }
});
const run = li => { if (!li) return; root.querySelector('.res').textContent = 'Ran: ' + li.textContent; pal.hidden = true; openB.focus(); };
ul.addEventListener('click', e => run(e.target.closest('li')));""",
 steps=[("click", ".open"), ("wait", 300), ("keys", "set"), ("wait", 100),
        ("expect", "[...root.querySelectorAll('li')].filter(l => !l.hidden).length === 2"),
        ("key", "ArrowDown"), ("wait", 250),
        ("expect", "(() => { const v = [...root.querySelectorAll('li')].filter(l => !l.hidden); return v[1].getAttribute('aria-selected') === 'true' && Math.abs(T.ty(root.querySelector('.hl')) - v[1].offsetTop) < 1; })()"),
        ("key", "Enter"), ("wait", 50), ("expect", "root.querySelector('.pal').hidden && root.querySelector('.res').textContent === 'Ran: Settings: theme'")]),

dict(id="t05", shot=2, name="Popover with arrow", src="",
 spec="popover appears below its trigger growing from the arrow tip (origin top centre), scale 0.95 -> 1 + fade, 220 ms ease-out; closes in 160 ms",
 use="Info explanations, small forms, previews tied to one control.",
 avoid="Popovers whose arrow points somewhere else than the trigger.",
 a11y="Trigger has aria-expanded/aria-controls; Escape and outside click close; focus returns.",
 html='<div class="po"><button class="ui-btn dark trig" aria-expanded="false" aria-controls="t05-p">What is a seat?</button><div class="ui-card pop" id="t05-p" role="dialog" aria-label="Seats"><span class="arrow" aria-hidden="true"></span>A seat is one person who can sign in. You can move seats between people at any time.</div></div>',
 css=""".t05 { place-items: start center; }
.t05 .po { position: relative; margin-top: 6px; }
.t05 .pop { position: absolute; top: calc(100% + 10px); left: 50%; width: 230px; margin-left: -115px; font-size: 13px; transform-origin: top center;
  opacity: 0; transform: scale(.95); visibility: hidden;
  transition: opacity var(--a-dur-2) var(--a-ease-in), transform var(--a-dur-2) var(--a-ease-in), visibility 0s var(--a-dur-2); }
.t05 .po.open .pop { opacity: 1; transform: none; visibility: visible; transition: opacity var(--a-dur-3) var(--a-ease-out), transform var(--a-dur-3) var(--a-ease-out), visibility 0s; }
.t05 .arrow { position: absolute; top: -6px; left: 50%; width: 12px; height: 12px; margin-left: -6px; background: #17181B; border-left: 1px solid #26272C; border-top: 1px solid #26272C; transform: rotate(45deg); }""",
 js="""const po = root.querySelector('.po'), trig = root.querySelector('.trig');
const set = o => { po.classList.toggle('open', o); trig.setAttribute('aria-expanded', o); };
trig.addEventListener('click', () => set(!po.classList.contains('open')));
document.addEventListener('pointerdown', e => { if (!po.contains(e.target)) set(false); });
po.addEventListener('keydown', e => { if (e.key === 'Escape') { set(false); trig.focus(); } });""",
 steps=[("click", ".trig"), ("wait", 300), ("expect", "T.op(root.querySelector('.pop')) > 0.99 && getComputedStyle(root.querySelector('.pop')).transformOrigin.startsWith('115px')"),
        ("key", "Escape"), ("wait", 250), ("expect", "getComputedStyle(root.querySelector('.pop')).visibility === 'hidden'")]),

dict(id="t06", name="Avatar stack spread", src="",
 spec="overlapping avatars spread apart on hover (each shifts by its index x 14 px, 220 ms ease-out, 20 ms stagger) and close again on leave",
 use="Team members, collaborators, attendees.",
 avoid="Spreading so far that the row reflows.",
 a11y="The group has a label listing names; each avatar has a title/name.",
 html='<div class="av" role="group" aria-label="Ana, Raj, Mei, Leo and Sam"><span style="--i:0;--c:#F97316">A</span><span style="--i:1;--c:#A855F7">R</span><span style="--i:2;--c:#22C55E">M</span><span style="--i:3;--c:#3B82F6">L</span><span style="--i:4;--c:#EF4444">S</span></div>',
 css=""".t06 .av { display: flex; padding: 10px; }
.t06 .av span { width: 40px; height: 40px; border-radius: 50%; background: var(--c); border: 3px solid #0E0F11; display: grid; place-items: center; font-weight: 800; margin-left: -12px;
  transition: transform var(--a-dur-3) var(--a-ease-out); transition-delay: calc(var(--i) * 20ms); }
.t06 .av span:first-child { margin-left: 0; }
.t06 .av:hover span, .t06 .av:focus-within span { transform: translateX(calc(var(--i) * 14px)); }""",
 js="",
 steps=[("hover", ".av"), ("wait", 450), ("expect", "Math.abs(T.tx(root.querySelectorAll('.av span')[4]) - 56) < 0.5 && T.tx(root.querySelectorAll('.av span')[0]) === 0")]),

dict(id="t07", shot=2, name="Rotating placeholder", src="",
 spec="while the search is empty and unfocused, example queries rotate every 2.5 s: the old one slides up and fades, the new one rises in (300 ms); it stops on focus",
 use="Search on landing pages: teaches what can be searched.",
 avoid="Rotating while someone is typing or reading; very short intervals.",
 a11y="The input keeps a constant aria-label; the rotating text is aria-hidden; no rotation with reduced motion.",
 html='<label class="rp"><input class="ui-input" aria-label="Search templates"><span class="ph" aria-hidden="true"><span>Try “invoice”</span></span></label>',
 css=""".t07 .rp { position: relative; display: block; width: 260px; }
.t07 .ph { position: absolute; left: 12px; top: 0; bottom: 0; display: grid; align-items: center; overflow: hidden; color: #6B6D74; pointer-events: none; }
.t07 .ph > span { grid-area: 1 / 1; white-space: nowrap; }
.t07 .rp:focus-within .ph, .t07 .rp.filled .ph { display: none; }""",
 js="""const inp = root.querySelector('input'), ph = root.querySelector('.ph'), lab = root.querySelector('.rp');
const tips = ['Try “invoice”', 'Try “pitch deck”', 'Try “weekly report”'];
let k = 0;
inp.addEventListener('input', () => lab.classList.toggle('filled', !!inp.value));
setInterval(() => {
  if (Animate.reduced() || inp.value || document.activeElement === inp || document.hidden) return;
  k = (k + 1) % tips.length;
  const old = ph.lastElementChild, nu = document.createElement('span');
  nu.textContent = tips[k]; ph.appendChild(nu);
  const o = { duration: Animate.ms('dur-4'), easing: Animate.ease('out') };
  nu.animate([{ transform: 'translateY(70%)', opacity: 0 }, { transform: 'none', opacity: 1 }], o);
  old.animate([{ transform: 'none', opacity: 1 }, { transform: 'translateY(-70%)', opacity: 0 }], { ...o, fill: 'forwards' }).onfinish = () => old.remove();
}, 2500);""",
 steps=[("eval", "root._t0 = root.querySelector('.ph').lastElementChild.textContent"), ("wait", 2900),
        ("expect", "root.querySelector('.ph').lastElementChild.textContent !== root._t0", "motion"),
        ("click", "input"), ("eval", "root._t = root.querySelector('.ph').textContent"), ("wait", 2600), ("expect", "root.querySelector('.ph').textContent === root._t")]),

dict(id="t08", name="Inline edit", src="",
 spec="clicking a title turns it into an input with the same font and size in the same place (no shift); the field outline fades in (160 ms); Enter saves with a brief green flash, Escape cancels",
 use="Renaming projects, files, boards in place.",
 avoid="Edit modals for a single field; inputs with a different font size that make the layout jump.",
 a11y="The title is a button 'Rename …'; the input has a label; the result is announced.",
 html='<div class="ui-card ie"><span class="ui-muted">Board</span><button class="ti" aria-label="Rename board Q3 plan">Q3 plan</button><input class="ed" aria-label="Board name" hidden><span class="live" aria-live="polite"></span></div>',
 css=""".t08 .ie { width: 270px; display: grid; gap: 4px; }
.t08 .ti, .t08 .ed { font: 800 22px system-ui, sans-serif; color: #EDEDED; padding: 4px 6px; margin: 0 -6px; border-radius: 7px; border: 1px solid transparent; text-align: left; background: none; }
.t08 .ti { cursor: text; } .t08 .ti:hover { background: #202125; }
.t08 .ed { outline: none; border-color: #A3E635; animation: t08f var(--a-dur-2) var(--a-ease-out); }
.t08 .ed[hidden], .t08 .ti[hidden] { display: none; }
@keyframes t08f { from { border-color: transparent; } }
.t08 .live { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }""",
 js="""const ti = root.querySelector('.ti'), ed = root.querySelector('.ed'), live = root.querySelector('.live');
ti.addEventListener('click', () => { ed.value = ti.textContent; ti.hidden = true; ed.hidden = false; ed.focus(); ed.select(); });
const done = (save, refocus) => {
  if (ed.hidden) return;
  if (save && ed.value.trim()) {
    ti.textContent = ed.value.trim(); ti.setAttribute('aria-label', 'Rename board ' + ti.textContent); live.textContent = 'Renamed to ' + ti.textContent;
    ti.animate([{ backgroundColor: 'rgba(74,222,128,.25)' }, { backgroundColor: 'rgba(0,0,0,0)' }], { duration: Animate.d(700) });
  }
  ed.hidden = true; ti.hidden = false;
  if (refocus) ti.focus(); // only on keyboard; a blur must not steal focus from where the user clicked
};
// preventDefault: otherwise the Enter keypress lands on the refocused button and reopens the editor
ed.addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); done(true, true); } if (e.key === 'Escape') done(false, true); });
ed.addEventListener('blur', () => done(true));""",
 steps=[("eval", "root._y = root.querySelector('.ti').getBoundingClientRect().top"), ("click", ".ti"), ("wait", 100),
        ("expect", "!root.querySelector('.ed').hidden && Math.abs(root.querySelector('.ed').getBoundingClientRect().top - root._y) < 2"),
        ("keys", "Q4 roadmap"), ("key", "Enter"), ("wait", 200), ("expect", "root.querySelector('.ti').textContent === 'Q4 roadmap' && root.querySelector('.ed').hidden")]),

dict(id="t09", name="Tags add and remove", src="",
 spec="a new tag pops in (scale 0.8 -> 1 with spring, 220 ms); a removed tag shrinks and fades (160 ms) while the others slide into its place (FLIP)",
 use="Tag inputs, filters, recipients, skills.",
 avoid="Tags that appear and disappear instantly, causing the row to reflow abruptly.",
 a11y="Each tag's remove button is labelled 'Remove design'; Backspace in the empty input removes the last tag.",
 html='<div class="ui-card tg"><div class="tags"><span class="tag">design<button aria-label="Remove design">×</button></span><span class="tag">ux<button aria-label="Remove ux">×</button></span><input class="ip" placeholder="Add tag" aria-label="Add tag"></div></div>',
 css=""".t09 .tg { width: 290px; }
.t09 .tags { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
.t09 .tag { display: inline-flex; align-items: center; gap: 4px; background: #26272C; border-radius: 999px; padding: 4px 6px 4px 10px; font-size: 13px; }
.t09 .tag button { background: none; border: 0; color: #A1A1AA; cursor: pointer; font-size: 14px; line-height: 1; }
.t09 .ip { flex: 1; min-width: 80px; background: none; border: 0; color: #EDEDED; font: inherit; outline: none; padding: 4px; }""",
 js="""const box = root.querySelector('.tags'), ip = root.querySelector('.ip');
const all = () => [...box.querySelectorAll('.tag'), ip];
const remove = tag => {
  tag.animate([{ opacity: 1, transform: 'none' }, { opacity: 0, transform: 'scale(.8)' }], { duration: Animate.ms('dur-2'), easing: Animate.ease('in'), fill: 'forwards' })
    .onfinish = () => Animate.flip(all().filter(x => x !== tag), () => tag.remove(), { duration: Animate.ms('dur-3') });
};
box.addEventListener('click', e => { const b = e.target.closest('.tag button'); if (b) { remove(b.closest('.tag')); ip.focus(); } });
ip.addEventListener('keydown', e => {
  if (e.key === 'Enter' && ip.value.trim()) {
    const t = document.createElement('span'); const v = ip.value.trim();
    t.className = 'tag'; t.innerHTML = `${v.replace(/[<>&]/g, '')}<button aria-label="Remove ${v.replace(/["<>&]/g, '')}">×</button>`;
    Animate.flip([ip], () => box.insertBefore(t, ip), { duration: Animate.ms('dur-3') });
    t.animate([{ transform: 'scale(.8)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: Animate.ms('dur-3'), easing: Animate.ease('spring') });
    ip.value = '';
  }
  if (e.key === 'Backspace' && !ip.value) { const ts = box.querySelectorAll('.tag'); if (ts.length) remove(ts[ts.length - 1]); }
});""",
 steps=[("type", ".ip", "motion"), ("key", "Enter"), ("wait", 350), ("expect", "root.querySelectorAll('.tag').length === 3 && root.querySelectorAll('.tag')[2].firstChild.textContent === 'motion'"),
        ("click", ".tag:first-child button"), ("wait", 500), ("expect", "root.querySelectorAll('.tag').length === 2 && root.querySelector('.tag').firstChild.textContent === 'ux'")]),

dict(id="t10", name="Selectable chips", src="",
 spec="a selected chip grows a check mark from zero width (grid column 0fr -> 1fr, 220 ms) and fills; the width change is part of the motion",
 use="Filters, preferences, multi-select options.",
 avoid="Chips that change width instantly so the row jumps.",
 a11y="Buttons with aria-pressed; the check is aria-hidden.",
 html='<div class="chips" role="group" aria-label="Interests"><button aria-pressed="false"><span class="ck" aria-hidden="true"><span>✓</span></span>Design</button><button aria-pressed="true"><span class="ck" aria-hidden="true"><span>✓</span></span>Motion</button><button aria-pressed="false"><span class="ck" aria-hidden="true"><span>✓</span></span>Code</button></div>',
 css=""".t10 .chips { display: flex; gap: 8px; flex-wrap: wrap; }
.t10 .chips button { display: inline-grid; grid-template-columns: 0fr auto; align-items: center; border: 1px solid #3A3B40; background: none; color: #EDEDED; border-radius: 999px; padding: 7px 13px;
  font: 600 13px system-ui, sans-serif; cursor: pointer; transition: grid-template-columns var(--a-dur-3) var(--a-ease-out), background-color var(--a-dur-3) var(--a-ease-out), color var(--a-dur-3) var(--a-ease-out); }
.t10 .ck { overflow: hidden; }
.t10 .ck span { display: inline-block; padding-right: 6px; }
.t10 .chips [aria-pressed=true] { grid-template-columns: 1fr auto; background: #F4F4F5; color: #111; border-color: #F4F4F5; }""",
 js="""root.querySelectorAll('.chips button').forEach(b => b.addEventListener('click', () => b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') !== 'true')));""",
 steps=[("eval", "root._w = root.querySelector('.chips button').offsetWidth"), ("click", ".chips button"), ("wait", 350),
        ("expect", "root.querySelector('.chips button').offsetWidth > root._w + 8 && root.querySelector('.ck').offsetWidth > 8")]),

dict(id="t11", name="Keyboard key press", src="",
 spec="on-screen keys press down 2 px and lose their bottom edge (100 ms) while the real key is held, and spring back on release",
 use="Shortcut hints, onboarding that teaches keyboard shortcuts, games.",
 avoid="Listening to keys globally when the hint is not in view.",
 a11y="Keys are <kbd> elements in readable text; the effect is decoration.",
 html='<div class="kk" tabindex="0" aria-label="Press K while this area is focused"><p class="ui-muted">Focus here, then press K</p><kbd data-k="control">Ctrl</kbd> + <kbd data-k="k">K</kbd></div>',
 css=""".t11 .kk { display: grid; justify-items: center; gap: 6px; padding: 14px; border-radius: 12px; outline: none; }
.t11 .kk:focus-visible { box-shadow: 0 0 0 2px #A3E635; }
.t11 kbd { display: inline-grid; place-items: center; min-width: 46px; height: 42px; padding: 0 10px; border-radius: 8px; background: #26272C; color: #EDEDED;
  font: 700 15px system-ui, sans-serif; box-shadow: 0 3px 0 #0A0A0B; transition: transform var(--a-dur-1) var(--a-ease-out), box-shadow var(--a-dur-1) var(--a-ease-out); }
.t11 kbd.down { transform: translateY(2px); box-shadow: 0 1px 0 #0A0A0B; }""",
 js="""const kk = root.querySelector('.kk');
const keyOf = e => e.key.toLowerCase();
kk.addEventListener('keydown', e => { const k = kk.querySelector(`[data-k="${keyOf(e)}"]`); if (k) k.classList.add('down'); });
kk.addEventListener('keyup', e => { const k = kk.querySelector(`[data-k="${keyOf(e)}"]`); if (k) k.classList.remove('down'); });
kk.addEventListener('blur', () => kk.querySelectorAll('kbd').forEach(k => k.classList.remove('down')));""",
 steps=[("focus", ".kk"), ("eval", "root.querySelector('.kk').dispatchEvent(new KeyboardEvent('keydown', { key: 'k', bubbles: true }))"), ("wait", 200),
        ("expect", "root.querySelector('[data-k=k]').classList.contains('down') && Math.abs(T.ty(root.querySelector('[data-k=k]')) - 2) < 0.1"),
        ("eval", "root.querySelector('.kk').dispatchEvent(new KeyboardEvent('keyup', { key: 'k', bubbles: true }))"), ("wait", 200),
        ("expect", "!root.querySelector('[data-k=k]').classList.contains('down')")]),

dict(id="t12", name="Pull to refresh", src="",
 spec="pulling down at the top moves the list at half the finger's speed (max 70 px) while the arrow rotates with the pull; past 60 px release starts a spinner, the new item slides in, the list returns",
 use="Feeds and inboxes in mobile web apps.",
 avoid="Pull to refresh as the only way to refresh (add a button too).",
 a11y="A Refresh button does the same; the new item is announced.",
 html='<div class="ui-card pr"><div class="ind" aria-hidden="true"><span class="ar">↓</span></div><div class="sc"><div class="lst"><div class="ui-row">Morning digest</div><div class="ui-row">Team update</div><div class="ui-row">Invoice paid</div></div></div><button class="ui-btn dark rf">Refresh</button><span class="live" aria-live="polite"></span></div>',
 css=""".t12 .pr { position: relative; width: 260px; display: grid; gap: 6px; overflow: hidden; }
.t12 .ind { position: absolute; top: 4px; left: 0; right: 0; display: grid; place-items: center; height: 28px; opacity: 0; }
.t12 .ar { display: inline-block; font-size: 18px; }
.t12 .ar.spin { animation: t12s .7s linear infinite; }
@keyframes t12s { to { rotate: 360deg; } }
.t12 .sc { touch-action: none; user-select: none; cursor: grab; }
.t12 .live { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }""",
 js="""const sc = root.querySelector('.sc'), lst = root.querySelector('.lst'), ind = root.querySelector('.ind'), ar = root.querySelector('.ar'), live = root.querySelector('.live');
let y0 = null, d = 0, busy = false, n = 1;
const back = () => { lst.animate([{ transform: `translateY(${d}px)` }, { transform: 'none' }], { duration: Animate.ms('dur-4'), easing: Animate.ease('out') }); lst.style.transform = ''; ind.style.opacity = '0'; ar.style.transform = ''; d = 0; };
const refresh = () => {
  busy = true; ar.textContent = '⟳'; ar.style.transform = ''; ar.classList.add('spin'); ind.style.opacity = '1';
  setTimeout(() => {
    const r = document.createElement('div'); r.className = 'ui-row'; r.textContent = 'New message ' + n++;
    Animate.height(lst, () => lst.prepend(r), { duration: Animate.ms('dur-3') });
    r.animate([{ backgroundColor: 'rgba(163,230,53,.25)' }, { backgroundColor: '#202125' }], { duration: Animate.d(900) });
    live.textContent = r.textContent + ' arrived';
    ar.classList.remove('spin'); ar.textContent = '↓'; busy = false; back();
  }, 800);
};
sc.addEventListener('pointerdown', e => { if (busy) return; y0 = e.clientY; sc.setPointerCapture(e.pointerId); });
sc.addEventListener('pointermove', e => {
  if (y0 === null) return;
  d = Math.max(0, Math.min(70, (e.clientY - y0) * 0.5));
  lst.style.transform = `translateY(${d}px)`; ind.style.opacity = String(Math.min(1, d / 40)); ar.style.transform = `rotate(${Math.min(180, d * 3)}deg)`;
});
const end = () => { if (y0 === null) return; y0 = null; if (d > 60) { lst.style.transform = `translateY(${d}px)`; refresh(); } else back(); };
sc.addEventListener('pointerup', end); sc.addEventListener('pointercancel', end);
root.querySelector('.rf').addEventListener('click', () => { if (!busy) refresh(); });""",
 steps=[("drag", ".sc", 0, 150), ("wait", 120), ("expect", "root.querySelector('.ar').classList.contains('spin')"), ("wait", 1300),
        ("expect", "root.querySelectorAll('.lst .ui-row').length === 4 && root.querySelector('.lst .ui-row').textContent === 'New message 1' && Math.abs(T.ty(root.querySelector('.lst'))) < 0.5")]),

dict(id="t13", name="Hover card preview", src="",
 spec="after a 400 ms hover the preview card grows from the link (origin top left, scale 0.96 -> 1 + fade, 220 ms); leaving starts a 150 ms grace period so the pointer can move into the card",
 use="User mentions, link previews, glossary terms.",
 avoid="Instant hover cards that flicker as the pointer crosses links.",
 a11y="Also opens on keyboard focus; the link still works without the card; Escape closes.",
 html='<p class="hc">Assigned to <a href="#" class="lk" aria-describedby="t13-c">@ana</a> for review.<span class="ui-card card" id="t13-c" role="tooltip"><b>Ana Ruiz</b><span class="ui-muted">Design lead · Lisbon</span></span></p>',
 css=""".t13 .hc { position: relative; font-size: 15px; }
.t13 .lk { color: #A3E635; font-weight: 700; text-decoration: none; }
.t13 .card { position: absolute; left: 70px; top: 28px; display: grid; gap: 2px; width: 200px; transform-origin: top left; opacity: 0; transform: scale(.96); visibility: hidden;
  transition: opacity var(--a-dur-2) var(--a-ease-in), transform var(--a-dur-2) var(--a-ease-in), visibility 0s var(--a-dur-2); }
.t13 .hc.show .card { opacity: 1; transform: none; visibility: visible; transition: opacity var(--a-dur-3) var(--a-ease-out), transform var(--a-dur-3) var(--a-ease-out), visibility 0s; }""",
 js="""const hc = root.querySelector('.hc'), lk = root.querySelector('.lk'), card = root.querySelector('.card');
let tIn = null, tOut = null;
const enter = () => { clearTimeout(tOut); if (!hc.classList.contains('show')) tIn = setTimeout(() => hc.classList.add('show'), 400); };
const leave = () => { clearTimeout(tIn); tOut = setTimeout(() => hc.classList.remove('show'), 150); };
[lk, card].forEach(el => { el.addEventListener('pointerenter', enter); el.addEventListener('pointerleave', leave); });
lk.addEventListener('focus', enter); lk.addEventListener('blur', leave);
lk.addEventListener('keydown', e => { if (e.key === 'Escape') hc.classList.remove('show'); });
lk.addEventListener('click', e => e.preventDefault());""",
 steps=[("hover", ".lk"), ("wait", 200), ("expect", "!root.querySelector('.hc').classList.contains('show')"), ("wait", 450),
        ("expect", "root.querySelector('.hc').classList.contains('show') && T.op(root.querySelector('.card')) > 0.99"),
        ("hover", ".card"), ("wait", 300), ("expect", "root.querySelector('.hc').classList.contains('show')")]),
]

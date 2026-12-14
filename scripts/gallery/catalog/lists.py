ENTRIES = [
dict(id="l01", name="Expanding card", src="Video 1 · 04/13",
 spec="the card grows from where it is (height animates, 300 ms ease-out) and its new rows fade up with a 40 ms stagger; nothing else on the page jumps",
 use="Task cards, order summaries, any card with 'more' inside it.",
 avoid="Opening details in a new view or modal, which makes people lose their place.",
 a11y="Card header is a button with aria-expanded; content is in the DOM order.",
 html='<div class="ui-card ec"><button class="top" aria-expanded="false"><span><b>Website redesign</b><span class="ui-muted"> 72% · 5 tasks</span></span><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span></button><div class="bar"><span></span></div><ul class="more" hidden><li>Wireframes</li><li>Design review</li><li>Copy pass</li><li>Dev handoff</li><li>Launch</li></ul></div>',
 css=""".l01 .ec { width: 270px; }
.l01 .top { width: 100%; display: flex; justify-content: space-between; align-items: center; background: none; border: 0; color: #EDEDED; font: inherit; padding: 0; cursor: pointer; text-align: left; }
.l01 .dots { display: flex; } .l01 .dots i { width: 16px; height: 16px; border-radius: 50%; margin-left: -5px; border: 2px solid #17181B; }
.l01 .dots i:nth-child(1) { background: #FB923C; } .l01 .dots i:nth-child(2) { background: #A3E635; } .l01 .dots i:nth-child(3) { background: #A855F7; }
.l01 .bar { height: 4px; background: #2A2B30; border-radius: 2px; margin-top: 10px; } .l01 .bar span { display: block; width: 72%; height: 100%; background: #F4F4F5; border-radius: 2px; }
.l01 .more { list-style: none; margin: 10px 0 0; padding: 0; display: grid; gap: 6px; }
.l01 .more[hidden] { display: none; }
.l01 .more li { background: #202125; border-radius: 8px; padding: 7px 10px; font-size: 13px; }""",
 js="""const card = root.querySelector('.ec'), top = root.querySelector('.top'), more = root.querySelector('.more');
top.addEventListener('click', () => {
  const open = more.hidden;
  Animate.height(card, () => { more.hidden = !open; });
  top.setAttribute('aria-expanded', open);
  if (open) Animate.stagger(more.children, [{ opacity: 0, transform: `translateY(${Animate.ms('rise')}px)` }, { opacity: 1, transform: 'none' }], { duration: Animate.ms('dur-3') });
});""",
 steps=[("eval", "root._h = root.querySelector('.ec').offsetHeight"), ("click", ".top"), ("wait", 40),
        ("expect", "T.running(root.querySelector('.ec'))", "motion"), ("wait", 500),
        ("expect", "root.querySelector('.ec').offsetHeight > root._h + 150 && !root.querySelector('.more').hidden")]),

dict(id="l02", name="Mouse spotlight", src="Video 1 · 06/13",
 spec="a soft radial light (160 px) follows the pointer across the card via --mx/--my; it fades in on hover (220 ms); fine pointers only",
 use="Feature cards and pricing tiers on dark marketing pages.",
 avoid="Bright spotlights that reduce text contrast; using it on dense app UI.",
 a11y="Pure decoration in a ::before layer; text contrast is unchanged.",
 html='<div class="ui-card spot"><b>Mobile app</b><div class="ui-muted">Sprint 14 · 8 tasks</div><div class="bar"><span></span></div></div>',
 css=""".l02 .spot { position: relative; width: 280px; overflow: hidden; isolation: isolate; }
.l02 .spot::before { content: ''; position: absolute; inset: 0; z-index: -1; opacity: 0; transition: opacity var(--a-dur-3) var(--a-ease-out);
  background: radial-gradient(160px circle at var(--mx, 50%) var(--my, 50%), rgba(255,255,255,.12), transparent 70%); }
@media (hover: hover) and (pointer: fine) { .l02 .spot:hover::before { opacity: 1; } }
.l02 .bar { height: 4px; background: #2A2B30; border-radius: 2px; margin-top: 18px; } .l02 .bar span { display: block; width: 60%; height: 100%; background: #F4F4F5; border-radius: 2px; }""",
 js="Animate.spotlight(root.querySelector('.spot'));",
 steps=[("move", ".spot", 0.8, 0.5), ("wait", 350),
        ("expect", "(() => { const s = root.querySelector('.spot'); return Math.abs(parseFloat(s.style.getPropertyValue('--mx')) - s.offsetWidth * 0.8) < 3 && parseFloat(getComputedStyle(s, '::before').opacity) > 0.99; })()")]),

dict(id="l03", name="Drag and drop reorder", src="Video 1 · 11/13",
 spec="the dragged item follows the pointer; the other items slide out of the way while you drag (FLIP, 220 ms); on drop the item settles into its slot (220 ms ease-out)",
 use="Reorderable lists: tasks, playlists, priorities.",
 avoid="Moving items only after the drop, so people cannot see where it will land.",
 a11y="Alt + Arrow Up/Down moves the focused item; the new position is announced.",
 html='<div class="ui-card dnd"><b>Today</b><ul class="lst"><li data-sort tabindex="0">Fix login<span aria-hidden="true">⠿</span></li><li data-sort tabindex="0">Standup<span aria-hidden="true">⠿</span></li><li data-sort tabindex="0">Review PR<span aria-hidden="true">⠿</span></li><li data-sort tabindex="0">Release notes<span aria-hidden="true">⠿</span></li><li data-sort tabindex="0">Plan sprint<span aria-hidden="true">⠿</span></li></ul><span class="live" aria-live="polite"></span></div>',
 css=""".l03 .dnd { width: 240px; }
.l03 .lst { list-style: none; margin: 8px 0 0; padding: 0; position: relative; }
.l03 [data-sort] { display: flex; justify-content: space-between; background: #202125; border-radius: 9px; padding: 9px 11px; margin-bottom: 6px;
  cursor: grab; touch-action: none; user-select: none; }
.l03 [data-sort] span { color: #6B6D74; }
.l03 [data-sort].is-dragging { position: relative; z-index: 2; cursor: grabbing; background: #2A2B30; box-shadow: 0 10px 24px rgba(0,0,0,.45); }
.l03 .live { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }""",
 js="""const live = root.querySelector('.live');
Animate.sortable(root.querySelector('.lst'), { onEnd(items) { live.textContent = 'Order: ' + items.map(i => i.firstChild.textContent).join(', '); } });""",
 steps=[("drag", "[data-sort]:first-child", 0, 100), ("wait", 400),
        ("expect", "[...root.querySelectorAll('[data-sort]')].map(i => i.firstChild.textContent).join(',') === 'Standup,Review PR,Fix login,Release notes,Plan sprint'"),
        ("expect", "[...root.querySelectorAll('[data-sort]')].every(i => !i.style.transform || i.style.transform === 'none' || i.style.transform === '')"),
        ("focus", "[data-sort]:nth-child(3)"), ("key", "Alt+ArrowUp"), ("wait", 400),
        ("expect", "root.querySelectorAll('[data-sort]')[1].firstChild.textContent === 'Fix login'")]),

dict(id="l04", name="Swipe actions", src="Video 2 · 06/11",
 spec="drag a row left: it follows the finger and reveals the action behind it; past 35% of the width it completes (slides out 220 ms ease-in, row collapses), otherwise it springs back (300 ms)",
 use="Inbox, notifications, task lists on touch screens.",
 avoid="Actions that appear all at once with no drag feedback; swipe as the only way to act.",
 a11y="Swipe is never the only way: each row has an Archive button that appears on hover and keyboard focus and runs the same slide-out; focus moves to the next row and the result is announced.",
 html='<div class="ui-card sw"><div class="hd"><b>Inbox</b><span class="ui-muted"><span class="cnt">3</span> unread</span></div><div class="row"><div class="act" aria-hidden="true">Archive</div><div class="ct" data-swipe-content><b>Sprint 14 planning</b><span class="ui-muted">Team · 9:41</span><button class="ab" aria-label="Archive Sprint 14 planning">Archive</button></div></div><div class="row"><div class="act" aria-hidden="true">Archive</div><div class="ct" data-swipe-content><b>Design review</b><span class="ui-muted">Design · 10:02</span><button class="ab" aria-label="Archive Design review">Archive</button></div></div><div class="row"><div class="act" aria-hidden="true">Archive</div><div class="ct" data-swipe-content><b>Invoice #208 paid</b><span class="ui-muted">Billing · 11:30</span><button class="ab" aria-label="Archive Invoice #208 paid">Archive</button></div></div><span class="live" aria-live="polite"></span></div>',
 css=""".l04 .sw { width: 280px; padding: 10px 0; }
.l04 .hd { display: flex; justify-content: space-between; padding: 0 14px 8px; }
.l04 .row { position: relative; overflow: hidden; }
.l04 .act { position: absolute; inset: 0; display: flex; align-items: center; justify-content: flex-end; padding-right: 16px; background: #2563EB; color: #fff; font-weight: 700; font-size: 13px; }
.l04 .ct { position: relative; display: grid; padding: 10px 14px; background: #17181B; touch-action: pan-y; user-select: none; cursor: grab; }
.l04 .ab { position: absolute; right: 10px; top: 50%; translate: 0 -50%; opacity: 0; border: 0; border-radius: 7px; padding: 5px 9px; background: #26272C; color: #EDEDED; font: 600 12px system-ui, sans-serif; cursor: pointer; transition: opacity var(--a-dur-2) var(--a-ease-out); }
.l04 .ab:focus-visible { opacity: 1; outline: 2px solid #A3E635; }
@media (hover: hover) and (pointer: fine) { .l04 .row:hover .ab { opacity: 1; } }
.l04 .live { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }""",
 js="""const cnt = root.querySelector('.cnt'), live = root.querySelector('.live');
const archive = r => {
  const next = r.nextElementSibling?.classList.contains('row') ? r.nextElementSibling : r.previousElementSibling?.classList.contains('row') ? r.previousElementSibling : null;
  const hadFocus = r.contains(document.activeElement);
  live.textContent = 'Archived ' + r.querySelector('b').textContent;
  Animate.collapse(r, () => { r.remove(); cnt.textContent = root.querySelectorAll('.row').length; if (hadFocus && next) next.querySelector('.ab').focus(); });
};
root.querySelectorAll('.row').forEach(row => {
  Animate.swipe(row, { threshold: 0.35, onAction: archive });
  // the same slide-out for keyboard and screen-reader users, who cannot swipe
  row.querySelector('.ab').addEventListener('click', () => {
    const w = row.getBoundingClientRect().width;
    row.querySelector('.ct').animate([{ transform: 'none' }, { transform: `translateX(${-w}px)` }], { duration: Animate.ms('dur-3'), easing: Animate.ease('in'), fill: 'forwards' })
      .onfinish = () => archive(row);
  });
});""",
 steps=[("drag", ".row:nth-of-type(2) .ct", -60, 0), ("wait", 450), ("expect", "root.querySelectorAll('.row').length === 3 && Math.abs(T.tx(root.querySelectorAll('.ct')[0])) < 0.5"),
        ("drag", ".row:nth-of-type(2) .ct", -200, 0), ("wait", 800), ("expect", "root.querySelectorAll('.row').length === 2 && root.querySelector('.cnt').textContent === '2'"),
        ("focus", ".row:nth-of-type(2) .ab"), ("key", "Enter"), ("wait", 800),
        ("expect", "root.querySelectorAll('.row').length === 1 && root.querySelector('.cnt').textContent === '1' && document.activeElement === root.querySelector('.ab') && root.querySelector('.live').textContent.startsWith('Archived')")]),

dict(id="l05", name="Elastic overscroll", src="Video 2 · 05/11",
 spec="pulling past the start or end of a list moves it with resistance (35% of the finger, max 64 px), then it springs back on release (480 ms spring)",
 use="Custom scroll areas and carousels that should feel physical (mobile web, embedded panels).",
 avoid="Overriding native overscroll on the whole page; resistance so weak it feels broken.",
 a11y="Scrolling itself is unchanged; the stretch is decoration and is skipped by keyboard scrolling.",
 html='<div class="ui-card os"><div class="hd"><b>Completed</b><span class="ui-muted">9 done</span></div><div class="sc"><div data-overscroll-inner></div></div></div>',
 css=""".l05 .os { width: 250px; padding: 10px; }
.l05 .hd { display: flex; justify-content: space-between; padding: 0 4px 8px; }
.l05 .sc { height: 170px; overflow: hidden; touch-action: none; user-select: none; cursor: grab; }
.l05 [data-overscroll-inner] .ui-row::before { content: '✓'; color: #A3E635; margin-right: 8px; }
.l05 [data-overscroll-inner] .ui-row { justify-content: flex-start; }""",
 js="""const inner = root.querySelector('[data-overscroll-inner]');
inner.innerHTML = ['Fix nav bug', 'Update pricing', 'QA checkout', 'Ship changelog', 'Release notes', 'Design sync', 'Close sprint'].map(t => `<div class="ui-row">${t}</div>`).join('') + '<div class="ui-muted" style="text-align:center;padding:6px">end of list</div>';
Animate.overscroll(root.querySelector('.sc'), { resistance: 0.35, max: 64 });""",
 steps=[("down", ".sc"), ("moveby", 0, 80), ("expect", "T.ty(root.querySelector('[data-overscroll-inner]')) > 20 && T.ty(root.querySelector('[data-overscroll-inner]')) <= 64"),
        ("up",), ("wait", 650), ("expect", "Math.abs(T.ty(root.querySelector('[data-overscroll-inner]'))) < 0.5")]),

dict(id="l06", name="Animated undo", src="Video 1 · 13/13",
 spec="a deleted row collapses away (220 ms) and a toast offers Undo; Undo puts the row back in the same spot, opening its height (220 ms ease-out)",
 use="Any delete that can be reversed. Better than a confirmation dialog.",
 avoid="Undo that re-adds the item at the bottom, or that appears without the item visibly leaving.",
 a11y="Toast is role=status; Undo is a real button; focus goes back to the list.",
 html='<div class="ui-card ud"><b>Today</b><div class="list"><div class="ui-row"><span>Hero copy</span><button class="del" aria-label="Delete Hero copy">🗑</button></div><div class="ui-row"><span>Blog post</span><button class="del" aria-label="Delete Blog post">🗑</button></div><div class="ui-row"><span>Analytics</span><button class="del" aria-label="Delete Analytics">🗑</button></div><div class="ui-row"><span>Bug triage</span><button class="del" aria-label="Delete Bug triage">🗑</button></div></div><div class="stack"></div></div>',
 css=""".l06 .ud { width: 250px; position: relative; }
.l06 .del { background: none; border: 0; cursor: pointer; filter: grayscale(1); opacity: .7; }
.l06 .stack { position: absolute; left: 10px; right: 10px; bottom: -6px; transform: translateY(100%); }""",
 js="""const list = root.querySelector('.list'), stack = root.querySelector('.stack');
list.addEventListener('click', e => {
  const b = e.target.closest('.del'); if (!b) return;
  const row = b.closest('.ui-row'), next = row.nextElementSibling;
  Animate.collapse(row, () => { row.remove(); row.getAnimations().forEach(a => a.cancel()); row.style.overflow = ''; });
  stack.innerHTML = '';
  const t = Animate.toast(stack, 'Task deleted <button class="undo">Undo</button>', { ms: 5000 });
  t.el.querySelector('.undo').addEventListener('click', () => {
    t.dismiss();
    if (row.isConnected) { row.getAnimations().forEach(a => a.cancel()); row.style.overflow = ''; return; }
    list.insertBefore(row, next && next.isConnected ? next : null);
    const h = row.getBoundingClientRect().height;
    row.style.overflow = 'hidden';
    row.animate([{ height: '0px', opacity: 0, marginTop: '0px', marginBottom: '0px', paddingTop: '0px', paddingBottom: '0px' }, { height: h + 'px', opacity: 1 }], // motion-audit: ignore - the undone row grows back into its old slot
      { duration: Animate.ms('dur-3'), easing: Animate.ease('out') }).onfinish = () => { row.style.overflow = ''; };
    row.querySelector('.del').focus();
  });
});""",
 steps=[("click", ".ui-row:nth-child(2) .del"), ("wait", 400), ("expect", "root.querySelectorAll('.list .ui-row').length === 3 && !!root.querySelector('.a-toast')"),
        ("click", ".undo"), ("wait", 400),
        ("expect", "[...root.querySelectorAll('.list .ui-row span')].map(s => s.textContent).join(',') === 'Hero copy,Blog post,Analytics,Bug triage'")]),

dict(id="l07", name="Selection stacking", src="Video 2 · 10/11",
 spec="dragging one of several selected files gathers all of them into a single stack under the pointer (300 ms ease-out, 4 px offsets, count badge); dropping on a folder sinks the stack into it, elsewhere they fly back",
 use="File managers, galleries, boards with multi-select.",
 avoid="Dragging one file while the others stay behind and silently move too.",
 a11y="Dragging is never the only way: a 'Move here' button on the folder runs the same gather for keyboard and screen-reader users, and the result is announced.",
 html='<div class="ui-card fs"><div class="hd"><b>Files</b><span class="ui-muted" aria-live="polite">3 selected</span></div><div class="grid"><div class="tile sel" style="--c:#7E22CE">FIG</div><div class="tile sel" style="--c:#BE123C">PDF</div><div class="tile sel" style="--c:#3F3F46">ZIP</div><div class="tile" style="--c:#2563EB">KEY</div><div class="tile" style="--c:#3F3F46">MD</div><div class="tile" style="--c:#EA580C">SVG</div></div><div class="folder"><span aria-hidden="true">📁</span><span><b>Archive</b><span class="ui-muted"> <span class="cnt">12</span> items</span></span><button class="mv" aria-label="Move selected files to Archive">Move here</button></div></div>',
 css=""".l07 .fs { width: 290px; user-select: none; }
.l07 .hd { display: flex; justify-content: space-between; margin-bottom: 8px; }
.l07 .grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; }
.l07 .tile { height: 48px; border-radius: 9px; background: var(--c); display: grid; place-items: center; font-weight: 800; font-size: 13px; color: #fff; touch-action: none; }
.l07 .tile.sel { outline: 2px solid #60A5FA; outline-offset: 2px; cursor: grab; }
.l07 .folder { margin-top: 10px; display: flex; gap: 10px; align-items: center; background: #202125; border-radius: 10px; padding: 10px; transition: background-color var(--a-dur-2), outline-color var(--a-dur-2); outline: 2px solid transparent; }
.l07 .folder.over { background: #1E293B; outline-color: #60A5FA; }
.l07 .mv { margin-left: auto; background: #2A2B30; color: #EDEDED; border: 0; border-radius: 7px; padding: 6px 9px; font: 600 12px system-ui, sans-serif; cursor: pointer; }
.l07 .mv[hidden] { display: none; }
.l07 .badge { position: absolute; top: -8px; right: -8px; width: 20px; height: 20px; border-radius: 50%; background: #2563EB; color: #fff; font-size: 11px; display: grid; place-items: center; }""",
 js="""const folder = root.querySelector('.folder'), cnt = root.querySelector('.cnt');
let drag = null;
const place = e => drag.sel.forEach((s, i) => {
  const r = drag.rects[i];
  s.style.transform = `translate(${e.clientX - (r.left + r.width / 2) + i * 4}px, ${e.clientY - (r.top + r.height / 2) + i * 4}px) rotate(${(i - 1) * 4}deg) scale(.85)`;
});
const inFolder = e => { const r = folder.getBoundingClientRect(); return e.clientX >= r.left && e.clientX <= r.right && e.clientY >= r.top && e.clientY <= r.bottom; };
const gather = sel => {
  const fr = folder.getBoundingClientRect();
  sel.forEach((s, i) => {
    const r = s.getBoundingClientRect();
    const t0 = s.style.transform || 'none'; // empty when moved with the button
    const a = s.animate([{ transform: t0, opacity: 1 },
      { transform: `${t0 === 'none' ? '' : t0} translate(${fr.left + 24 - (r.left + r.width / 2)}px, ${fr.top + fr.height / 2 - (r.top + r.height / 2)}px) scale(.2)`, opacity: 0 }],
      { duration: Animate.ms('dur-3'), easing: Animate.ease('in'), fill: 'forwards' });
    a.onfinish = () => s.remove();
  });
  Animate.count(cnt, parseInt(cnt.textContent, 10) + sel.length, { duration: Animate.ms('dur-4') });
  root.querySelector('.hd .ui-muted').textContent = `Moved ${sel.length} to Archive`;
  root.querySelector('.mv').hidden = true;
};
// keyboard and screen-reader path: the same flight without dragging
root.querySelector('.mv').addEventListener('click', () => { const sel = [...root.querySelectorAll('.tile.sel')]; if (sel.length) gather(sel); });
root.addEventListener('pointerdown', e => {
  const t = e.target.closest('.tile.sel'); if (!t) return;
  e.preventDefault(); root.setPointerCapture(e.pointerId);
  const sel = [...root.querySelectorAll('.tile.sel')];
  drag = { sel, rects: sel.map(s => s.getBoundingClientRect()) };
  sel.forEach((s, i) => { s.style.position = 'relative'; s.style.zIndex = 10 + i; s.style.transition = `transform ${Animate.ms('dur-4')}ms ${Animate.ease('out')}`; });
  const top = sel[sel.length - 1], b = document.createElement('span');
  b.className = 'badge'; b.textContent = sel.length; top.appendChild(b);
  place(e);
  setTimeout(() => drag && drag.sel.forEach(s => { s.style.transition = `transform ${Animate.ms('dur-1')}ms linear`; }), Animate.ms('dur-4'));
});
root.addEventListener('pointermove', e => { if (!drag) return; place(e); folder.classList.toggle('over', inFolder(e)); });
root.addEventListener('pointerup', e => {
  if (!drag) return;
  const { sel } = drag; drag = null;
  root.querySelectorAll('.badge').forEach(b => b.remove());
  folder.classList.remove('over');
  if (inFolder(e)) gather(sel);
  else {
    sel.forEach(s => { s.style.transition = `transform ${Animate.ms('dur-4')}ms ${Animate.ease('out')}`; s.style.transform = ''; });
  }
});""",
 steps=[("dragto", ".tile.sel", ".folder"), ("wait", 600),
        ("expect", "root.querySelectorAll('.tile').length === 3 && root.querySelector('.cnt').textContent === '15' && root.querySelector('.mv').hidden"),
        ("eval", "const t = root.querySelectorAll('.tile'); t[0].classList.add('sel'); t[1].classList.add('sel'); root.querySelector('.mv').hidden = false;"),
        ("focus", ".mv"), ("key", "Enter"), ("wait", 600),
        ("expect", "root.querySelectorAll('.tile').length === 1 && root.querySelector('.cnt').textContent === '17' && root.querySelector('.hd .ui-muted').textContent === 'Moved 2 to Archive'")]),

dict(id="l08", name="Empty state transition", src="Video 2 · 11/11",
 spec="when the last item is completed it collapses (200 ms), then the empty state rises 8 px and fades in (220 ms ease-out)",
 use="Task lists, inboxes, carts when they become empty.",
 avoid="The list blinking to an empty message with no transition.",
 a11y="Empty message is in an aria-live region; focus moves to its button.",
 html='<div class="ui-card es"><div class="hd"><b>Tasks</b><span class="pill">Incomplete</span></div><div class="list"><label class="ui-row item"><span><input type="checkbox"> Review launch checklist</span><span class="ui-muted">Today</span></label></div><div class="empty" hidden aria-live="polite"><span class="ok" aria-hidden="true">✓</span><b>You are all caught up</b><button class="ui-btn ghost reset">View completed tasks</button></div></div>',
 css=""".l08 .es { width: 280px; min-height: 150px; }
.l08 .hd { display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px; }
.l08 .pill { font-size: 11px; border: 1px solid #3A3B40; border-radius: 999px; padding: 3px 9px; }
.l08 .item { cursor: pointer; } .l08 .item input { margin-right: 8px; accent-color: #A3E635; }
.l08 .empty { display: grid; justify-items: center; gap: 6px; padding: 10px 0 4px; }
.l08 .empty[hidden] { display: none; }
.l08 .ok { width: 28px; height: 28px; border-radius: 50%; background: #A3E635; color: #111; display: grid; place-items: center; font-weight: 900; }""",
 js="""const list = root.querySelector('.list'), empty = root.querySelector('.empty');
list.addEventListener('change', e => {
  const row = e.target.closest('.item');
  Animate.collapse(row, () => {
    row.remove();
    empty.hidden = false;
    empty.animate([{ opacity: 0, transform: `translateY(${Animate.ms('rise')}px)` }, { opacity: 1, transform: 'none' }], { duration: Animate.ms('dur-3'), easing: Animate.ease('out') });
    empty.querySelector('button').focus();
  }, { duration: Animate.d(200) });
});
root.querySelector('.reset').addEventListener('click', () => {
  empty.hidden = true;
  list.innerHTML = '<label class="ui-row item"><span><input type="checkbox"> Review launch checklist</span><span class="ui-muted">Today</span></label>';
});""",
 steps=[("click", ".item input"), ("wait", 120), ("expect", "root.querySelector('.empty').hidden", "motion"), ("wait", 450),
        ("expect", "!root.querySelector('.empty').hidden && T.op(root.querySelector('.empty')) > 0.99 && !root.querySelector('.item')")]),

dict(id="l09", name="List enter stagger", src="",
 spec="new items fade in and rise 8 px, each 40 ms after the previous one; 300 ms ease-out each; at most ~8 items staggered",
 use="Search results, 'Load more', first render of a feed.",
 avoid="Staggering long lists (the last item waits seconds) or re-staggering on every filter.",
 a11y="Content is in the DOM immediately; reduced motion removes the stagger.",
 html='<div class="ui-card st"><div class="list"></div><button class="ui-btn dark more">Load more</button></div>',
 css=""".l09 .st { width: 250px; display: grid; gap: 4px; }
.l09 .list { max-height: 170px; overflow: auto; }""",
 js="""const list = root.querySelector('.list');
let n = 0;
const add = k => {
  const items = Array.from({ length: k }, () => { const d = document.createElement('div'); d.className = 'ui-row'; d.textContent = 'Result ' + (++n); list.appendChild(d); return d; });
  Animate.stagger(items, [{ opacity: 0, transform: `translateY(${Animate.ms('rise')}px)` }, { opacity: 1, transform: 'none' }]);
  root.dataset.n = n;
};
root.querySelector('.more').addEventListener('click', () => add(4));
add(2);""",
 steps=[("click", ".more"), ("wait", 60), ("expect", "T.op(root.querySelectorAll('.list .ui-row')[5]) < 0.5", "motion"), ("wait", 600),
        ("expect", "root.querySelectorAll('.list .ui-row').length === 6 && T.op(root.querySelectorAll('.list .ui-row')[5]) > 0.99")]),

dict(id="l10", name="Remove with collapse", src="",
 spec="a removed item fades and its height closes (220 ms ease-in-out), so the items below slide up instead of jumping",
 use="Dismissing notifications, removing cart items, clearing filters.",
 avoid="display:none removal that makes everything below teleport.",
 a11y="Focus moves to the next item's remove button.",
 html='<div class="ui-card rm"><div class="list"><div class="ui-row"><span>Notification A</span><button class="x" aria-label="Dismiss A">✕</button></div><div class="ui-row"><span>Notification B</span><button class="x" aria-label="Dismiss B">✕</button></div><div class="ui-row"><span>Notification C</span><button class="x" aria-label="Dismiss C">✕</button></div></div></div>',
 css=""".l10 .rm { width: 250px; }
.l10 .x { background: none; border: 0; color: #8B8D94; cursor: pointer; font-size: 13px; }""",
 js="""root.querySelector('.list').addEventListener('click', e => {
  const b = e.target.closest('.x'); if (!b) return;
  const row = b.closest('.ui-row'), next = row.nextElementSibling || row.previousElementSibling;
  Animate.collapse(row, () => row.remove());
  if (next) next.querySelector('.x').focus();
});""",
 steps=[("click", ".ui-row:first-child .x"), ("wait", 80), ("expect", "T.running(root.querySelector('.list'))", "motion"), ("wait", 350),
        ("expect", "root.querySelectorAll('.list .ui-row').length === 2 && root.querySelector('.list .ui-row span').textContent === 'Notification B'")]),

dict(id="l11", name="Card tilt", src="",
 spec="card rotates up to 6° toward the pointer in 3D (perspective 600 px, 220 ms ease-out) and settles flat on leave; fine pointers only",
 use="One hero card or product shot on a landing page.",
 avoid="Tilting cards with lots of text, or tilting more than ~8°.",
 a11y="Skipped with reduced motion and on touch.",
 html='<div class="ui-card tl"><b>Pro</b><div class="ui-muted">Everything in Free, plus unlimited projects.</div><div class="price">$12</div></div>',
 css=""".l11 .tl { width: 220px; height: 150px; display: grid; align-content: space-between; background: linear-gradient(140deg, #1F2937, #111827); }
.l11 .price { font: 800 34px system-ui, sans-serif; }""",
 js="Animate.tilt(root.querySelector('.tl'), { max: 6 });",
 steps=[("move", ".tl", 0.95, 0.1), ("wait", 350),
        ("expect", "(() => { const m = T.m(root.querySelector('.tl')); return !m.isIdentity && Math.abs(m.m13) > 0.01; })()", "motion"),
        ("move", ".tl", 1.3, 1.2), ("wait", 350), ("expect", "T.m(root.querySelector('.tl')).isIdentity")]),

dict(id="l12", name="Filter with FLIP", src="",
 spec="when a filter changes, remaining tiles glide to their new places (FLIP, 300 ms) and new ones fade/scale in from 0.92",
 use="Galleries, product grids, team directories with filter chips.",
 avoid="Grids that reflow instantly so people lose track of items they were looking at.",
 a11y="Chips are toggle buttons with aria-pressed; result count is announced.",
 html='<div class="ui-card fg"><div class="chips"><button aria-pressed="true" data-f="all">All</button><button aria-pressed="false" data-f="d">Design</button><button aria-pressed="false" data-f="c">Code</button></div><div class="grid"><i data-c="d">D1</i><i data-c="c">C1</i><i data-c="d">D2</i><i data-c="c">C2</i><i data-c="d">D3</i><i data-c="c">C3</i></div><span class="live" aria-live="polite"></span></div>',
 css=""".l12 .fg { width: 280px; }
.l12 .chips { display: flex; gap: 6px; margin-bottom: 10px; }
.l12 .chips button { border: 1px solid #3A3B40; background: none; color: #EDEDED; border-radius: 999px; padding: 5px 11px; font: 600 12px system-ui, sans-serif; cursor: pointer; }
.l12 .chips [aria-pressed=true] { background: #F4F4F5; color: #111; border-color: #F4F4F5; }
.l12 .grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; }
.l12 .grid i { font-style: normal; height: 44px; border-radius: 8px; display: grid; place-items: center; font-weight: 700; font-size: 12px; }
.l12 .grid i[hidden] { display: none; }
.l12 [data-c=d] { background: #7E22CE; } .l12 [data-c=c] { background: #0E7490; }
.l12 .live { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }""",
 js="""const tiles = [...root.querySelectorAll('.grid i')], chips = [...root.querySelectorAll('.chips button')], live = root.querySelector('.live');
chips.forEach(c => c.addEventListener('click', () => {
  chips.forEach(x => x.setAttribute('aria-pressed', x === c));
  const f = c.dataset.f, wasHidden = new Set(tiles.filter(t => t.hidden));
  Animate.flip(tiles.filter(t => !t.hidden), () => tiles.forEach(t => { t.hidden = !(f === 'all' || t.dataset.c === f); }));
  tiles.filter(t => !t.hidden && wasHidden.has(t)).forEach(t => t.animate([{ opacity: 0, transform: 'scale(.92)' }, { opacity: 1, transform: 'none' }], { duration: Animate.ms('dur-4'), easing: Animate.ease('out') }));
  live.textContent = tiles.filter(t => !t.hidden).length + ' results';
}));""",
 steps=[("click", "[data-f=d]"), ("wait", 40), ("expect", "T.running(root.querySelector('.grid'))", "motion"), ("wait", 400),
        ("expect", "[...root.querySelectorAll('.grid i')].filter(t => !t.hidden).length === 3 && [...root.querySelectorAll('.grid i')].filter(t => !t.hidden).every(t => t.dataset.c === 'd')"),
        ("click", "[data-f=all]"), ("wait", 450), ("expect", "[...root.querySelectorAll('.grid i')].every(t => !t.hidden)")]),

dict(id="l13", name="Move between columns", src="",
 spec="a card moved to another column glides there (FLIP across containers, 300 ms ease-out) while both columns reflow smoothly",
 use="Kanban boards, status changes, assigning items to groups.",
 avoid="Cards that vanish from one column and appear in another.",
 a11y="'Move to …' buttons give a keyboard path; the new column is announced.",
 html='<div class="kb"><div class="col ui-card" data-col="To do"><b>To do</b><div class="cards"><div class="kc"><span>Write brief</span><button aria-label="Move Write brief to Doing">→</button></div><div class="kc"><span>Book venue</span><button aria-label="Move Book venue to Doing">→</button></div></div></div><div class="col ui-card" data-col="Doing"><b>Doing</b><div class="cards"><div class="kc"><span>Design poster</span><button aria-label="Move Design poster to Done">→</button></div></div></div><div class="col ui-card" data-col="Done"><b>Done</b><div class="cards"></div></div><span class="live" aria-live="polite"></span></div>',
 css=""".l13 .kb { display: flex; gap: 8px; align-items: flex-start; }
.l13 .col { width: 104px; padding: 8px; min-height: 120px; }
.l13 .col b { font-size: 12px; }
.l13 .cards { display: grid; gap: 6px; margin-top: 6px; }
.l13 .kc { display: flex; justify-content: space-between; align-items: center; gap: 4px; background: #202125; border-radius: 8px; padding: 7px; font-size: 11px; }
.l13 .live { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
.l13 .kc:focus-visible { outline: 2px solid #A3E635; }
.l13 .kc button { background: #2A2B30; color: #EDEDED; border: 0; border-radius: 5px; cursor: pointer; padding: 2px 5px; }""",
 js="""const cols = [...root.querySelectorAll('.col')];
root.addEventListener('click', e => {
  const b = e.target.closest('.kc button'); if (!b) return;
  const card = b.closest('.kc'), ci = cols.indexOf(card.closest('.col'));
  if (ci >= cols.length - 1) return;
  const dest = cols[ci + 1];
  Animate.flip(root.querySelectorAll('.kc'), () => dest.querySelector('.cards').prepend(card));
  const nxt = cols[ci + 2];
  root.querySelector('.live').textContent = `Moved ${card.firstChild.textContent} to ${dest.dataset.col}`;
  if (nxt) { b.setAttribute('aria-label', `Move ${card.firstChild.textContent} to ${nxt.dataset.col}`); b.focus(); }
  else { b.remove(); card.tabIndex = -1; card.focus(); } // keep focus on the card when its button goes away
});""",
 steps=[("click", ".kc button"), ("wait", 40), ("expect", "T.running(root.querySelector('.kb'))", "motion"), ("wait", 400),
        ("expect", "root.querySelectorAll('.col')[1].querySelectorAll('.kc').length === 2 && root.querySelectorAll('.col')[1].querySelector('.kc span').textContent === 'Write brief' && root.querySelector('.live').textContent === 'Moved Write brief to Doing'"),
        ("key", "Enter"), ("wait", 400),
        ("expect", "root.querySelectorAll('.col')[2].querySelector('.kc span').textContent === 'Write brief' && document.activeElement === root.querySelectorAll('.col')[2].querySelector('.kc')")]),
]

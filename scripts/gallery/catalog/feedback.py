ENTRIES = [
dict(id="s01", name="Particle feedback", src="Video 2 · 09/11",
 spec="completing a task pops its checkbox (scale 1 -> 1.2 -> 1, spring) and sends a few particles outward that fade within 300 ms; the title gets a strike-through",
 use="Completing tasks, habits, goals: a tiny moment of celebration.",
 avoid="Particles on every click everywhere; particles that cover text.",
 a11y="Particles are decorative (aria-hidden) and skipped with reduced motion; the checkbox state is the real feedback.",
 html='<div class="ui-card pf"><label class="tk"><input type="checkbox"><span class="box" aria-hidden="true">✓</span><span><b class="ti">Ship homepage redesign</b><span class="ui-muted">Due today · Web</span></span></label></div>',
 css=""".s01 .pf { width: 270px; }
.s01 .tk { display: flex; gap: 12px; align-items: flex-start; cursor: pointer; }
.s01 .tk input { position: absolute; opacity: 0; width: 1px; height: 1px; }
.s01 .box { flex: none; width: 26px; height: 26px; border-radius: 8px; border: 2px solid #52525B; display: grid; place-items: center; color: transparent; font-weight: 900;
  transition: background-color var(--a-dur-2) var(--a-ease-out), border-color var(--a-dur-2) var(--a-ease-out), color var(--a-dur-2) var(--a-ease-out); }
.s01 .tk input:checked + .box { background: #A3E635; border-color: #A3E635; color: #111; }
.s01 .tk input:focus-visible + .box { outline: 2px solid #A3E635; outline-offset: 2px; }
.s01 .ti { display: block; text-decoration: line-through; text-decoration-color: transparent; transition: text-decoration-color var(--a-dur-3) var(--a-ease-out), color var(--a-dur-3) var(--a-ease-out); }
.s01 .tk input:checked ~ span .ti { text-decoration-color: #8B8D94; color: #8B8D94; }""",
 js="""const inp = root.querySelector('input'), box = root.querySelector('.box');
inp.addEventListener('change', () => {
  if (!inp.checked) return;
  box.animate([{ transform: 'scale(1)' }, { transform: 'scale(1.2)' }, { transform: 'scale(1)' }], { duration: Animate.ms('dur-4'), easing: Animate.ease('spring') });
  Animate.particles(box, { count: 10, distance: 30, duration: 300 });
});""",
 steps=[("click", ".tk"), ("wait", 40), ("expect", "root.querySelector('input').checked"), ("expect", "document.querySelectorAll('body > span[aria-hidden=true]').length > 0", "motion"),
        ("wait", 450), ("expect", "document.querySelectorAll('body > span[aria-hidden=true]').length === 0")]),

dict(id="s02", name="Skeleton to content", src="Video 2 · 03/11",
 spec="placeholders fade out while real content fades in, in the same place and same size (crossfade 300 ms); no layout shift",
 use="Any loading list, card grid or profile.",
 avoid="Skeletons that differ in size from the content (the page jumps) or content that pops in instantly.",
 a11y="aria-busy on the container while loading; skeleton is aria-hidden.",
 html='<div class="ui-card sk" aria-busy="true"><div class="hd"><b>Projects</b><span class="ui-muted">4 active</span></div><div class="layers"><div class="ske" aria-hidden="true"><i></i><i></i><i></i><i></i></div><div class="real"><div><b>Website redesign</b><span>12 tasks · 72%</span></div><div><b>Mobile app</b><span>8 tasks · 45%</span></div><div><b>Brand refresh</b><span>5 tasks · 90%</span></div><div><b>Q3 planning</b><span>9 tasks · 30%</span></div></div></div><button class="ui-btn dark go">Load</button></div>',
 css=""".s02 .sk { width: 290px; display: grid; gap: 8px; }
.s02 .hd { display: flex; justify-content: space-between; }
.s02 .layers { display: grid; }
.s02 .layers > div { grid-area: 1 / 1; display: grid; grid-template-columns: 1fr 1fr; gap: 8px; transition: opacity var(--a-dur-4) var(--a-ease-out); }
.s02 .ske i { height: 52px; border-radius: 10px; background: #232428; }
.s02 .real > div { height: 52px; border-radius: 10px; background: #202125; padding: 8px 10px; display: grid; font-size: 12px; }
.s02 .real span { color: #8B8D94; font-size: 11px; }
.s02 .real { opacity: 0; }
.s02 .sk.loaded .real { opacity: 1; } .s02 .sk.loaded .ske { opacity: 0; }""",
 js="""const sk = root.querySelector('.sk'), go = root.querySelector('.go');
go.addEventListener('click', () => {
  const loaded = sk.classList.toggle('loaded');
  sk.setAttribute('aria-busy', !loaded);
  go.textContent = loaded ? 'Reset' : 'Load';
});""",
 steps=[("eval", "root._h = root.querySelector('.layers').offsetHeight"), ("click", ".go"), ("wait", 450),
        ("expect", "T.op(root.querySelector('.real')) > 0.99 && T.op(root.querySelector('.ske')) < 0.01 && root.querySelector('.layers').offsetHeight === root._h")]),

dict(id="s03", name="Toast stack", src="",
 spec="toasts rise 8 px and fade in (220 ms); older ones stay stacked above; each leaves after 4 s by collapsing (160 ms); hover pauses the timer; max 3",
 use="Background results: saved, sent, copied, failed.",
 avoid="Toasts for errors that need action, or more than three at once.",
 a11y="role=status; pausing on hover and focus gives people time to read.",
 html='<div class="ui-card ts"><button class="ui-btn go">Send invite</button><div class="stack"></div></div>',
 css=""".s03 .ts { width: 280px; min-height: 190px; display: grid; align-content: start; gap: 4px; }""",
 js="""const stack = root.querySelector('.stack');
let n = 0;
root.querySelector('.go').addEventListener('click', () => {
  Animate.toast(stack, `Invite ${++n} sent <button>View</button>`, { ms: 4000 });
  const live = [...stack.children].filter(t => !t._leaving);
  if (live.length > 3) {   /* keep at most three: the oldest leaves */
    const old = live[0];
    old._leaving = true;
    Animate.collapse(old, () => old.remove(), { duration: Animate.ms('dur-2') });
  }
});""",
 steps=[("click", ".go"), ("click", ".go"), ("click", ".go"), ("click", ".go"), ("wait", 400),
        ("expect", "root.querySelectorAll('.a-toast').length === 3 && root.querySelector('.a-toast').textContent.startsWith('Invite 2')")]),

dict(id="s04", name="Badge pop", src="",
 spec="a notification badge appears from scale 0 with a spring (300 ms); each new count pops 1 -> 1.3 -> 1",
 use="Unread counts on bells, tabs, avatars.",
 avoid="Badges that pulse forever.",
 a11y="The button's label includes the count ('Notifications, 3 unread').",
 html='<div class="bg"><button class="bell ui-btn dark" aria-label="Notifications"><span aria-hidden="true">🔔</span><span class="bd a-tnum" hidden></span></button><button class="ui-btn add">New message</button></div>',
 css=""".s04 .bg { display: flex; gap: 14px; align-items: center; }
.s04 .bell { position: relative; width: 44px; height: 44px; padding: 0; font-size: 18px; }
.s04 .bd { position: absolute; top: -6px; right: -6px; min-width: 20px; height: 20px; padding: 0 5px; border-radius: 10px; background: #EF4444; color: #fff; font: 700 11px/20px system-ui, sans-serif; }
.s04 .bd[hidden] { display: none; }""",
 js="""const bd = root.querySelector('.bd'), bell = root.querySelector('.bell');
let n = 0;
root.querySelector('.add').addEventListener('click', () => {
  n++; bd.textContent = n; bell.setAttribute('aria-label', `Notifications, ${n} unread`);
  if (bd.hidden) { bd.hidden = false; bd.animate([{ transform: 'scale(.4)', opacity: 0 }, { transform: 'scale(1)', opacity: 1 }], { duration: Animate.ms('dur-4'), easing: Animate.ease('spring') }); }
  else bd.animate([{ transform: 'scale(1)' }, { transform: 'scale(1.3)' }, { transform: 'scale(1)' }], { duration: Animate.ms('dur-4'), easing: Animate.ease('out') });
});""",
 steps=[("click", ".add"), ("wait", 60), ("expect", "!root.querySelector('.bd').hidden"), ("expect", "T.sx(root.querySelector('.bd')) < 0.95", "motion"), ("wait", 350),
        ("click", ".add"), ("wait", 400), ("expect", "root.querySelector('.bd').textContent === '2' && root.querySelector('.bell').getAttribute('aria-label').includes('2 unread')")]),

dict(id="s05", name="Confetti for milestones", src="",
 spec="about 40 pieces burst up from the button, drift and fall with gravity, spin, and are gone within 1.4 s",
 use="Rare, big moments: first sale, launch, completed onboarding. Not routine actions.",
 avoid="Confetti on everyday saves; confetti that blocks clicks.",
 a11y="pointer-events: none; aria-hidden; skipped with reduced motion; the message itself is text.",
 html='<div class="cf"><button class="ui-btn go">Publish your first site</button><p class="msg ui-muted" role="status"></p></div>',
 css=""".s05 .cf { display: grid; justify-items: center; gap: 10px; }
.s05 .piece { position: absolute; width: 8px; height: 12px; border-radius: 2px; pointer-events: none; }""",
 js="""const go = root.querySelector('.go'), msg = root.querySelector('.msg');
go.addEventListener('click', () => {
  msg.textContent = 'Your site is live!';
  if (Animate.reduced()) return;
  const sr = root.getBoundingClientRect(), br = go.getBoundingClientRect();
  const x0 = br.left - sr.left + br.width / 2, y0 = br.top - sr.top;
  const colors = ['#A3E635', '#F43F5E', '#FACC15', '#60A5FA', '#C084FC'];
  for (let i = 0; i < 40; i++) {
    const p = document.createElement('span');
    p.className = 'piece'; p.setAttribute('aria-hidden', 'true');
    p.style.cssText = `left:${x0}px;top:${y0}px;background:${colors[i % 5]}`;
    root.appendChild(p);
    const vx = (Math.random() - .5) * 260, vy = -120 - Math.random() * 140, rot = (Math.random() - .5) * 720;
    p.animate([{ transform: 'translate(0,0) rotate(0)', opacity: 1 }, // motion-audit: ignore - confetti is decorative and rare
      { transform: `translate(${vx * .6}px, ${vy}px) rotate(${rot / 2}deg)`, opacity: 1, offset: .4 },
      { transform: `translate(${vx}px, ${vy + 230}px) rotate(${rot}deg)`, opacity: 0 }],
      { duration: 1000 + Math.random() * 400, easing: 'cubic-bezier(.2,.6,.4,1)' }).onfinish = () => p.remove();
  }
});""",
 steps=[("click", ".go"), ("wait", 80), ("expect", "root.querySelectorAll('.piece').length === 40", "motion"), ("wait", 1500),
        ("expect", "root.querySelectorAll('.piece').length === 0 && root.querySelector('.msg').textContent === 'Your site is live!'")]),

dict(id="s06", name="Top loading bar", src="",
 spec="a thin bar creeps to 80% while waiting (2 s ease-out, never 'finishing' on its own); on completion it runs to 100% (220 ms) and fades (300 ms)",
 use="Page and route loads in single-page apps.",
 avoid="Bars that reach 100% before the content is ready.",
 a11y="The page region gets aria-busy; the bar is decorative.",
 html='<div class="ui-card lb"><div class="bar" aria-hidden="true"></div><b>Dashboard</b><div class="btns"><button class="ui-btn dark st">Start load</button><button class="ui-btn dn">Done</button></div></div>',
 css=""".s06 .lb { position: relative; width: 270px; display: grid; gap: 12px; padding-top: 18px; overflow: hidden; }
.s06 .bar { position: absolute; top: 0; left: 0; right: 0; height: 3px; background: #A3E635; transform: scaleX(0); transform-origin: left; opacity: 0; }
.s06 .btns { display: flex; gap: 8px; }""",
 js="""const bar = root.querySelector('.bar'), card = root.querySelector('.lb');
let a = null;
root.querySelector('.st').addEventListener('click', () => {
  bar.getAnimations().forEach(x => x.cancel());
  bar.style.opacity = '1'; card.setAttribute('aria-busy', 'true');
  a = bar.animate([{ transform: 'scaleX(0)' }, { transform: 'scaleX(.8)' }], { duration: Animate.d(2000), easing: 'cubic-bezier(.1,.7,.2,1)', fill: 'forwards' });
});
root.querySelector('.dn').addEventListener('click', () => {
  if (!a) return;
  const now = getComputedStyle(bar).transform;
  bar.getAnimations().forEach(x => x.cancel());
  bar.style.transform = now; card.removeAttribute('aria-busy');
  bar.animate([{ transform: now }, { transform: 'scaleX(1)' }], { duration: Animate.ms('dur-3'), easing: Animate.ease('out'), fill: 'forwards' })
    .onfinish = () => bar.animate([{ opacity: 1 }, { opacity: 0 }], { duration: Animate.ms('dur-4'), fill: 'forwards' }).onfinish = () => { bar.getAnimations().forEach(x => x.cancel()); bar.style.opacity = '0'; bar.style.transform = ''; };
  a = null;
});""",
 steps=[("click", ".st"), ("wait", 400), ("expect", "T.sx(root.querySelector('.bar')) > 0.2 && T.sx(root.querySelector('.bar')) < 0.8", "motion"),
        ("click", ".dn"), ("wait", 120), ("expect", "T.sx(root.querySelector('.bar')) > 0.8", "motion"), ("wait", 600), ("expect", "T.op(root.querySelector('.bar')) < 0.01")]),

dict(id="s07", name="Typing indicator", src="",
 spec="three dots rise 3 px and brighten in turn (1.2 s loop, 160 ms offsets)",
 use="Chat and AI assistants while a reply is being written.",
 avoid="Showing it longer than the actual wait; spinners in chat bubbles.",
 a11y="Bubble has an accessible label 'Ana is typing'; the loop stops with reduced motion.",
 html='<div class="ui-card ty" role="status" aria-label="Ana is typing"><span class="a-loop"><i></i><i></i><i></i></span></div>',
 css=""".s07 .ty { border-radius: 18px 18px 18px 4px; padding: 12px 16px; }
.s07 .ty span { display: flex; gap: 5px; }
.s07 .ty i { width: 7px; height: 7px; border-radius: 50%; background: #8B8D94; animation: s07b 1.2s var(--a-ease-inout) infinite; }
.s07 .ty i:nth-child(2) { animation-delay: .16s; } .s07 .ty i:nth-child(3) { animation-delay: .32s; }
@keyframes s07b { 0%, 60%, 100% { transform: none; opacity: .5; } 30% { transform: translateY(-3px); opacity: 1; } }""",
 js="",
 steps=[("expect", "getComputedStyle(root.querySelector('.ty i')).animationName === 's07b' && getComputedStyle(root.querySelectorAll('.ty i')[2]).animationDelay === '0.32s'", "motion"), ("expect", "getComputedStyle(root.querySelector('.ty i')).animationName === 'none'", "reduced")]),

dict(id="s08", name="Skeleton shimmer", src="",
 spec="a soft highlight sweeps across placeholders every 1.4 s (background-position, linear); static grey with reduced motion",
 use="Loading states longer than ~300 ms.",
 avoid="Fast or high-contrast shimmers; shimmering for content that is already there.",
 a11y="aria-busy on the region; the loop is disabled with reduced motion.",
 html='<div class="ui-card sh" aria-busy="true" aria-label="Loading profile"><div class="row"><i class="av a-loop"></i><div class="lines"><i class="a-loop"></i><i class="a-loop short"></i></div></div><i class="a-loop blk"></i></div>',
 css=""".s08 .sh { width: 270px; display: grid; gap: 12px; }
.s08 .row { display: flex; gap: 12px; align-items: center; }
.s08 .lines { flex: 1; display: grid; gap: 8px; }
.s08 i { display: block; height: 10px; border-radius: 5px; background: linear-gradient(90deg, #232428 0%, #2E3035 40%, #232428 80%) 0 0 / 300% 100%;
  animation: s08s 1.4s linear infinite; }
.s08 .av { width: 40px; height: 40px; border-radius: 50%; } .s08 .short { width: 60%; } .s08 .blk { height: 60px; border-radius: 10px; }
@keyframes s08s { from { background-position: 100% 0; } to { background-position: -50% 0; } }""",
 js="",
 steps=[("expect", "getComputedStyle(root.querySelector('.sh i')).animationName === 's08s'", "motion"), ("expect", "getComputedStyle(root.querySelector('.sh i')).animationName === 'none'", "reduced")]),

dict(id="s09", shot=2, name="Inline banner", src="",
 spec="banner opens its height (grid rows 0fr -> 1fr, 300 ms) and its icon pops; dismiss closes it the same way (220 ms)",
 use="Page-level messages: 'Payment method expiring', 'Changes published'.",
 avoid="Banners that push content without animation, or that cover it as an overlay.",
 a11y="role=status for success (use role=alert for errors); Dismiss is a labelled button and focus returns to the trigger.",
 html='<div class="bn-wrap"><div class="bn"><div class="in"><div class="msg" role="status"><span class="ic" aria-hidden="true">✓</span><span>Changes published to production.</span><button class="x" aria-label="Dismiss">✕</button></div></div></div><button class="ui-btn dark show">Publish</button></div>',
 css=""".s09 .bn-wrap { width: 290px; display: grid; gap: 10px; }
.s09 .bn { display: grid; grid-template-rows: 0fr; transition: grid-template-rows var(--a-dur-4) var(--a-ease-out); }
.s09 .bn.open { grid-template-rows: 1fr; }
.s09 .in { overflow: hidden; }
.s09 .msg { display: flex; align-items: center; gap: 10px; background: #052E16; border: 1px solid #166534; color: #BBF7D0; border-radius: 10px; padding: 10px 12px; font-size: 13px; }
.s09 .ic { width: 20px; height: 20px; border-radius: 50%; background: #22C55E; color: #052E16; display: grid; place-items: center; font-weight: 900; font-size: 11px; flex: none; }
.s09 .x { margin-left: auto; background: none; border: 0; color: #BBF7D0; cursor: pointer; }""",
 js="""const bn = root.querySelector('.bn'), ic = root.querySelector('.ic');
bn.querySelector('.in').inert = true;
root.querySelector('.show').addEventListener('click', () => {
  bn.classList.add('open'); bn.querySelector('.in').inert = false;
  ic.animate([{ transform: 'scale(.4)' }, { transform: 'scale(1)' }], { duration: Animate.ms('dur-4'), easing: Animate.ease('spring'), delay: Animate.d(80), fill: 'backwards' });
});
root.querySelector('.x').addEventListener('click', () => { bn.classList.remove('open'); bn.querySelector('.in').inert = true; root.querySelector('.show').focus(); });""",
 steps=[("click", ".show"), ("wait", 450), ("expect", "root.querySelector('.bn').getBoundingClientRect().height > 30"),
        ("click", ".x"), ("wait", 450), ("expect", "root.querySelector('.bn').getBoundingClientRect().height < 1")]),

dict(id="s10", name="Optimistic update with rollback", src="",
 spec="the change shows instantly; if the server rejects it, the old value comes back with a small shake (±3 px, 240 ms) and an inline error fades in",
 use="Renames, likes, toggles, reorders: anything that usually succeeds.",
 avoid="Spinners for actions that succeed 99% of the time; silent rollbacks.",
 a11y="The error is role=alert and says what happened.",
 html='<div class="ui-card op"><span class="ui-muted">Project name</span><b class="nm">Atlas</b><button class="ui-btn dark go">Rename to “Orion” (server will fail)</button><span class="err" role="alert"></span></div>',
 css=""".s10 .op { width: 280px; display: grid; gap: 8px; }
.s10 .nm { font-size: 22px; display: inline-block; justify-self: start; }
.s10 .err { color: #F87171; font-size: 12px; min-height: 16px; opacity: 0; transition: opacity var(--a-dur-3) var(--a-ease-out); }
.s10 .err.on { opacity: 1; }""",
 js="""const nm = root.querySelector('.nm'), err = root.querySelector('.err');
root.querySelector('.go').addEventListener('click', () => {
  const old = nm.textContent;
  nm.textContent = 'Orion'; err.classList.remove('on'); err.textContent = '';
  setTimeout(() => {   /* simulated server rejection */
    nm.textContent = old;
    if (!Animate.reduced()) nm.animate([{ transform: 'none' }, { transform: 'translateX(-3px)' }, { transform: 'translateX(3px)' }, { transform: 'translateX(-2px)' }, { transform: 'none' }], { duration: 240 });
    err.textContent = 'Could not rename: you are offline. Your change was undone.'; err.classList.add('on');
  }, 600);
});""",
 steps=[("click", ".go"), ("wait", 100), ("expect", "root.querySelector('.nm').textContent === 'Orion'"), ("wait", 900),
        ("expect", "root.querySelector('.nm').textContent === 'Atlas' && T.op(root.querySelector('.err')) > 0.99")]),

dict(id="s11", name="Connection status pill", src="",
 spec="pill width animates between 'Online' and 'Reconnecting…' (FLIP of the width, 300 ms) while the label crossfades and the colour changes",
 use="Collaboration apps, editors, dashboards that depend on a live connection.",
 avoid="Full-screen offline overlays for brief drops.",
 a11y="role=status announces the change once.",
 html='<div class="cs"><span class="pill" role="status"><i class="dot"></i><span class="lb">Online</span></span><button class="ui-btn dark go">Toggle connection</button></div>',
 css=""".s11 .cs { display: grid; justify-items: center; gap: 14px; }
.s11 .pill { display: inline-flex; align-items: center; gap: 8px; padding: 7px 12px; border-radius: 999px; background: #052E16; color: #86EFAC; font: 600 13px system-ui, sans-serif; overflow: hidden;
  transition: background-color var(--a-dur-3) var(--a-ease-out), color var(--a-dur-3) var(--a-ease-out); }
.s11 .dot { width: 8px; height: 8px; border-radius: 50%; background: currentColor; }
.s11 .pill.off { background: #422006; color: #FCD34D; }
.s11 .pill.off .dot { animation: s11p 1s ease-in-out infinite; }
@keyframes s11p { 50% { opacity: .3; } }
@media (prefers-reduced-motion: reduce) { .s11 .pill.off .dot { animation: none; } }""",
 js="""const pill = root.querySelector('.pill'), lb = root.querySelector('.lb');
root.querySelector('.go').addEventListener('click', () => {
  const w0 = pill.offsetWidth, off = !pill.classList.contains('off');
  pill.classList.toggle('off', off);
  lb.textContent = off ? 'Reconnecting…' : 'Online';
  const w1 = pill.offsetWidth;
  pill.animate([{ width: w0 + 'px' }, { width: w1 + 'px' }], { duration: Animate.ms('dur-4'), easing: Animate.ease('out') }); // motion-audit: ignore - one small pill, once per status change
  lb.animate([{ opacity: 0 }, { opacity: 1 }], { duration: Animate.ms('dur-3') });
});""",
 steps=[("eval", "root._w = root.querySelector('.pill').offsetWidth"), ("click", ".go"), ("wait", 60),
        ("expect", "T.running(root.querySelector('.pill'))", "motion"),
        ("wait", 400), ("expect", "root.querySelector('.pill').classList.contains('off') && root.querySelector('.pill').offsetWidth > root._w + 20")]),

dict(id="s12", name="Achievement pop", src="",
 spec="the badge springs in from scale 0.6 (300 ms spring) while a glow ring expands and fades behind it (480 ms)",
 use="Streaks, levels, unlocked features.",
 avoid="Long celebrations that block the next action.",
 a11y="The achievement name is text in a role=status region.",
 html='<div class="ac"><div class="bdg" hidden><span class="ring" aria-hidden="true"></span><span class="medal" aria-hidden="true">★</span></div><p class="t" role="status"></p><button class="ui-btn go">Finish lesson 7</button></div>',
 css=""".s12 .ac { display: grid; justify-items: center; gap: 8px; }
.s12 .bdg { position: relative; width: 64px; height: 64px; display: grid; place-items: center; }
.s12 .bdg[hidden] { display: none; }
.s12 .medal { position: relative; width: 64px; height: 64px; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #FDE68A, #F59E0B); color: #78350F; display: grid; place-items: center; font-size: 30px; }
.s12 .ring { position: absolute; inset: 0; border-radius: 50%; box-shadow: 0 0 0 6px rgba(250,204,21,.6); }
.s12 .t { margin: 0; min-height: 20px; font-weight: 700; }""",
 js="""const bdg = root.querySelector('.bdg'), t = root.querySelector('.t');
root.querySelector('.go').addEventListener('click', () => {
  bdg.hidden = false; t.textContent = '7-day streak!';
  bdg.querySelector('.medal').animate([{ transform: 'scale(.6)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: Animate.ms('dur-4'), easing: Animate.ease('spring') });
  bdg.querySelector('.ring').animate([{ transform: 'scale(1)', opacity: 1 }, { transform: 'scale(1.8)', opacity: 0 }], { duration: Animate.ms('dur-5'), easing: Animate.ease('out'), fill: 'forwards' });
});""",
 steps=[("click", ".go"), ("wait", 600), ("expect", "!root.querySelector('.bdg').hidden && T.op(root.querySelector('.medal')) > 0.99 && T.op(root.querySelector('.ring')) < 0.01")]),

dict(id="s13", name="Upload list item", src="",
 spec="a file row's progress fills (scaleX), then the bar fades and the size label is replaced by '✓ Done' (220 ms); the row never changes height",
 use="Attachment lists, media libraries.",
 avoid="Rows that resize when the progress bar goes away.",
 a11y="Each row has role=progressbar during upload and a text status after.",
 html='<div class="ui-card ul"><div class="item"><span class="ft">PDF</span><div class="mid"><b>Q3 report.pdf</b><span class="track" role="progressbar" aria-label="Uploading Q3 report.pdf"><i></i></span></div><span class="st ui-muted">2.4 MB</span></div><button class="ui-btn dark go">Upload</button></div>',
 css=""".s13 .ul { width: 280px; display: grid; gap: 10px; }
.s13 .item { display: flex; align-items: center; gap: 10px; }
.s13 .ft { width: 36px; height: 36px; border-radius: 8px; background: #BE123C; display: grid; place-items: center; font: 800 10px system-ui, sans-serif; }
.s13 .mid { flex: 1; display: grid; gap: 6px; }
.s13 .track { height: 4px; border-radius: 2px; background: #2A2B30; overflow: hidden; transition: opacity var(--a-dur-3) var(--a-ease-out); }
.s13 .track i { display: block; height: 100%; background: #A3E635; transform: scaleX(0); transform-origin: left; }
.s13 .item.done .track { opacity: 0; }
.s13 .item.done .st { color: #4ADE80; }""",
 js="""const item = root.querySelector('.item'), bar = item.querySelector('.track i'), st = item.querySelector('.st');
root.querySelector('.go').addEventListener('click', () => {
  item.classList.remove('done'); st.textContent = '0%';
  const a = bar.animate([{ transform: 'scaleX(0)' }, { transform: 'scaleX(1)' }], { duration: Animate.d(1000), easing: 'cubic-bezier(.3,.6,.4,1)', fill: 'forwards' });
  const tick = () => { if (a.playState !== 'running') return; st.textContent = Math.round(a.effect.getComputedTiming().progress * 100) + '%'; requestAnimationFrame(tick); };
  requestAnimationFrame(tick);
  a.onfinish = () => { item.classList.add('done'); st.textContent = '✓ Done'; st.animate([{ opacity: 0 }, { opacity: 1 }], { duration: Animate.ms('dur-3') }); };
});""",
 steps=[("eval", "root._h = root.querySelector('.item').offsetHeight"), ("click", ".go"), ("wait", 1400),
        ("expect", "root.querySelector('.item').classList.contains('done') && root.querySelector('.st').textContent === '✓ Done' && root.querySelector('.item').offsetHeight === root._h")]),
]

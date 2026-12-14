ENTRIES = [
dict(id="f01", name="Live input feedback", src="Video 2 · 04/11",
 spec="each requirement ticks the moment it is met (icon pops 0.6 -> 1 with spring, 220 ms); a 4-segment strength bar fills segment by segment (scaleX, 220 ms ease-out)",
 use="Passwords, usernames, any field with rules.",
 avoid="Showing the rules only as errors after submit.",
 a11y="Requirements are a list linked with aria-describedby; their state is text ('met'), not colour only.",
 html='<div class="ui-card pw"><label class="ui-muted" for="f01-in">New password</label><input id="f01-in" class="ui-input" type="password" aria-describedby="f01-req" autocomplete="new-password"><div class="seg" aria-hidden="true"><i></i><i></i><i></i><i></i></div><div class="ui-muted">Strength (estimate): <b class="lvl">–</b></div><ul id="f01-req" class="req"><li data-r="len"><span class="ic"></span>12+ characters</li><li data-r="num"><span class="ic"></span>Contains a number</li><li data-r="sym"><span class="ic"></span>Contains a symbol</li></ul></div>',
 css=""".f01 .pw { width: 270px; display: grid; gap: 7px; }
.f01 .seg { display: grid; grid-template-columns: repeat(4, 1fr); gap: 4px; }
.f01 .seg i { height: 4px; border-radius: 2px; background: #2A2B30; position: relative; overflow: hidden; }
.f01 .seg i::after { content: ''; position: absolute; inset: 0; background: var(--sc, #A3E635); transform: scaleX(0); transform-origin: left; transition: transform var(--a-dur-3) var(--a-ease-out); }
.f01 .seg i.on::after { transform: scaleX(1); }
.f01 .req { list-style: none; margin: 0; padding: 0; display: grid; gap: 4px; font-size: 13px; color: #8B8D94; }
.f01 .req li { display: flex; align-items: center; gap: 8px; transition: color var(--a-dur-3) var(--a-ease-out); }
.f01 .ic { width: 16px; height: 16px; border-radius: 50%; border: 2px solid #3A3B40; display: grid; place-items: center; font-size: 10px; color: #111; }
.f01 li.met { color: #EDEDED; }
.f01 li.met .ic { background: #4ADE80; border-color: #4ADE80; }
.f01 li.met .ic::after { content: '✓'; font-weight: 900; }""",
 js="""const inp = root.querySelector('input'), segs = root.querySelectorAll('.seg i'), lvl = root.querySelector('.lvl');
const rules = { len: v => v.length >= 12, num: v => /[0-9]/.test(v), sym: v => /[^A-Za-z0-9]/.test(v) };
const names = ['–', 'Weak', 'Fair', 'Good', 'Strong'], colors = ['#F87171', '#F87171', '#FBBF24', '#A3E635', '#4ADE80'];
inp.addEventListener('input', () => {
  const v = inp.value;
  let met = 0;
  root.querySelectorAll('.req li').forEach(li => {
    const ok = rules[li.dataset.r](v), was = li.classList.contains('met');
    li.classList.toggle('met', ok);
    li.setAttribute('aria-label', li.textContent + (ok ? ', met' : ', not met'));
    if (ok) met++;
    if (ok && !was) li.querySelector('.ic').animate([{ transform: 'scale(.6)' }, { transform: 'scale(1)' }], { duration: Animate.ms('dur-3'), easing: Animate.ease('spring') });
  });
  const score = v ? met + (v.length >= 16 ? 1 : 0) : 0;
  segs.forEach((s, k) => { s.classList.toggle('on', k < score); s.style.setProperty('--sc', colors[score]); });
  lvl.textContent = names[score];
});""",
 steps=[("type", "input", "abc1"), ("wait", 300), ("expect", "root.querySelector('[data-r=num]').classList.contains('met') && !root.querySelector('[data-r=len]').classList.contains('met') && root.querySelector('.lvl').textContent === 'Weak'"),
        ("keys", "defghijk!"), ("wait", 350), ("expect", "root.querySelectorAll('.req li.met').length === 3 && root.querySelector('.lvl').textContent === 'Good'"),
        ("expect", "new DOMMatrix(getComputedStyle(root.querySelectorAll('.seg i')[2], '::after').transform).a > 0.99")]),

dict(id="f02", name="Floating label", src="",
 spec="label sits inside the empty field and moves up and shrinks to 0.8 when the field is focused or filled (220 ms ease-out)",
 use="Compact forms where space is tight.",
 avoid="Placeholder-only labels that disappear while typing.",
 a11y="A real <label for>; the placeholder is a single space only to drive :placeholder-shown.",
 html='<div class="fl"><input id="f02-in" class="ui-input" placeholder=" " autocomplete="name"><label for="f02-in">Full name</label></div>',
 css=""".f02 .fl { position: relative; width: 250px; }
.f02 .fl input { padding: 20px 12px 8px; }
.f02 .fl label { position: absolute; left: 12px; top: 14px; color: #8B8D94; pointer-events: none; transform-origin: left top;
  transition: transform var(--a-dur-3) var(--a-ease-out), color var(--a-dur-3) var(--a-ease-out); }
.f02 .fl input:focus + label, .f02 .fl input:not(:placeholder-shown) + label { transform: translateY(-9px) scale(.8); color: #A3E635; }""",
 js="",
 steps=[("type", "input", "Ana"), ("wait", 350), ("expect", "Math.abs(T.sx(root.querySelector('label')) - 0.8) < 0.01")]),

dict(id="f03", name="Error shake and message", src="",
 spec="on an invalid submit the field shakes horizontally (±4 px, 3 cycles, 300 ms) and the message opens below it (grid rows 0fr -> 1fr, 220 ms)",
 use="Submit-time errors on short forms (login, coupon code).",
 avoid="Big or repeated shakes; shaking without saying what is wrong.",
 a11y="aria-invalid and an aria-describedby message with role=alert; reduced motion removes the shake.",
 html='<form class="ui-card ef" novalidate><label class="ui-muted" for="f03-in">Coupon code</label><input id="f03-in" class="ui-input" aria-describedby="f03-msg"><div class="msg"><div><p id="f03-msg" role="alert"></p></div></div><button class="ui-btn">Apply</button></form>',
 css=""".f03 .ef { width: 250px; display: grid; gap: 7px; }
.f03 .msg { display: grid; grid-template-rows: 0fr; transition: grid-template-rows var(--a-dur-3) var(--a-ease-out); }
.f03 .msg > div { overflow: hidden; }
.f03 .msg p { margin: 0; color: #F87171; font-size: 12px; }
.f03 .ef.bad .msg { grid-template-rows: 1fr; }
.f03 .ef.bad input { border-color: #F87171; }""",
 js="""const f = root.querySelector('form'), inp = f.querySelector('input'), p = f.querySelector('p');
f.addEventListener('submit', e => {
  e.preventDefault();
  const bad = inp.value.trim().toUpperCase() !== 'SAVE10';
  f.classList.toggle('bad', bad);
  inp.setAttribute('aria-invalid', bad);
  p.textContent = bad ? 'That code is not valid. Try SAVE10.' : '';
  if (bad && !Animate.reduced()) inp.animate([{ transform: 'none' }, { transform: 'translateX(-4px)' }, { transform: 'translateX(4px)' }, { transform: 'translateX(-3px)' }, { transform: 'translateX(3px)' }, { transform: 'translateX(-2px)' }, { transform: 'none' }], { duration: 300, easing: 'ease-in-out' });
});""",
 steps=[("click", "button"), ("wait", 60), ("expect", "T.running(root.querySelector('input'))", "motion"), ("wait", 350),
        ("expect", "root.querySelector('.msg').getBoundingClientRect().height > 10 && root.querySelector('input').getAttribute('aria-invalid') === 'true'")]),

dict(id="f04", name="Valid check in the field", src="",
 spec="when the value becomes valid, a check scales in at the right edge of the field (0.5 -> 1 with spring, 220 ms); it fades out if the value becomes invalid",
 use="Email, phone, username availability.",
 avoid="Green ticks on every keystroke before the value could be complete.",
 a11y="Validity is also stated in aria-describedby text.",
 html='<div class="vf"><label class="ui-muted" for="f04-in">Email</label><div class="wrap"><input id="f04-in" class="ui-input" type="email" aria-describedby="f04-st" autocomplete="email"><span class="ck" aria-hidden="true">✓</span></div><span id="f04-st" class="ui-muted st"></span></div>',
 css=""".f04 .vf { width: 250px; display: grid; gap: 6px; }
.f04 .wrap { position: relative; }
.f04 .ck { position: absolute; right: 10px; top: 50%; width: 20px; height: 20px; margin-top: -10px; border-radius: 50%; background: #4ADE80; color: #111;
  display: grid; place-items: center; font-size: 11px; font-weight: 900; opacity: 0; transform: scale(.5);
  transition: opacity var(--a-dur-2) var(--a-ease-out), transform var(--a-dur-3) var(--a-ease-spring); }
.f04 .wrap.ok .ck { opacity: 1; transform: none; }""",
 js="""const inp = root.querySelector('input'), wrap = root.querySelector('.wrap'), st = root.querySelector('.st');
inp.addEventListener('input', () => {
  const ok = /^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(inp.value);
  wrap.classList.toggle('ok', ok);
  st.textContent = ok ? 'Looks good' : '';
});""",
 steps=[("type", "input", "ana@site.co"), ("wait", 350), ("expect", "T.op(root.querySelector('.ck')) > 0.99 && Math.abs(T.sx(root.querySelector('.ck')) - 1) < 0.01")]),

dict(id="f05", name="Show / hide password", src="",
 spec="the eye icon crossfades to the crossed eye with a quarter turn (220 ms ease-out) while the field switches type",
 use="Password fields on every sign-in and sign-up.",
 avoid="Moving the caret or resetting the cursor position when toggling.",
 a11y="Button has aria-pressed and a label that says what it will do.",
 html='<div class="pv"><input class="ui-input" type="password" value="correct horse" aria-label="Password"><button class="eye" aria-pressed="false" aria-label="Show password"><svg class="ui-icon o" viewBox="0 0 24 24"><path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg><svg class="ui-icon c" viewBox="0 0 24 24"><path d="M3 3l18 18M10.6 5.1A10 10 0 0 1 12 5c6 0 10 7 10 7a17 17 0 0 1-3.2 3.9M6.1 6.1A17 17 0 0 0 2 12s4 7 10 7a9.7 9.7 0 0 0 4.4-1"/></svg></button></div>',
 css=""".f05 .pv { position: relative; width: 250px; }
.f05 .pv input { padding-right: 42px; }
.f05 .eye { position: absolute; right: 6px; top: 50%; translate: 0 -50%; width: 30px; height: 30px; display: grid; place-items: center; background: none; border: 0; color: #A1A1AA; cursor: pointer; }
.f05 .eye svg { grid-area: 1 / 1; transition: opacity var(--a-dur-3) var(--a-ease-out), transform var(--a-dur-3) var(--a-ease-out); }
.f05 .eye .c { opacity: 0; transform: rotate(-90deg) scale(.7); }
.f05 .eye[aria-pressed=true] .o { opacity: 0; transform: rotate(90deg) scale(.7); }
.f05 .eye[aria-pressed=true] .c { opacity: 1; transform: none; }""",
 js="""const inp = root.querySelector('input'), eye = root.querySelector('.eye');
eye.addEventListener('click', () => {
  const show = inp.type === 'password';
  inp.type = show ? 'text' : 'password';
  eye.setAttribute('aria-pressed', show);
  eye.setAttribute('aria-label', show ? 'Hide password' : 'Show password');
});""",
 steps=[("click", ".eye"), ("wait", 350), ("expect", "root.querySelector('input').type === 'text' && T.op(root.querySelector('.eye .c')) > 0.99")]),

dict(id="f06", name="Character counter", src="",
 spec="counter turns amber at 90% of the limit with a small pop (scale 1.15 -> 1, 220 ms) and red at the limit",
 use="Bios, tweets, SMS, titles with limits.",
 avoid="Counters that only appear after the limit is broken.",
 a11y="Counter is linked by aria-describedby; it is announced politely only near the limit.",
 html='<div class="cc"><label class="ui-muted" for="f06-in">Short bio</label><textarea id="f06-in" class="ui-input" maxlength="60" rows="3" aria-describedby="f06-c"></textarea><span id="f06-c" class="n a-tnum">0 / 60</span></div>',
 css=""".f06 .cc { width: 260px; display: grid; gap: 6px; }
.f06 textarea { resize: none; }
.f06 .n { justify-self: end; font-size: 12px; color: #8B8D94; transition: color var(--a-dur-3) var(--a-ease-out); }
.f06 .n.warn { color: #FBBF24; } .f06 .n.full { color: #F87171; }""",
 js="""const ta = root.querySelector('textarea'), n = root.querySelector('.n'), max = 60;
ta.addEventListener('input', () => {
  const k = ta.value.length, warn = k >= max * 0.9, wasWarn = n.classList.contains('warn') || n.classList.contains('full');
  n.textContent = `${k} / ${max}`;
  n.classList.toggle('full', k >= max);
  n.classList.toggle('warn', warn && k < max);
  n.setAttribute('aria-live', warn ? 'polite' : 'off');
  if (warn && !wasWarn) n.animate([{ transform: 'scale(1.15)' }, { transform: 'scale(1)' }], { duration: Animate.ms('dur-3'), easing: Animate.ease('spring') });
});""",
 steps=[("type", "textarea", "x" * 56), ("wait", 300), ("expect", "root.querySelector('.n').classList.contains('warn') && root.querySelector('.n').textContent === '56 / 60'"),
        ("keys", "yyyy"), ("wait", 200), ("expect", "root.querySelector('.n').classList.contains('full')")]),

dict(id="f07", name="One-time code input", src="",
 spec="each box pops (scale 1.06 -> 1, 160 ms) when filled and focus jumps to the next; when all six are filled they turn green one after another (40 ms stagger)",
 use="2FA and email verification codes.",
 avoid="Six inputs that do not accept paste or that trap Backspace.",
 a11y="One group label; each box has aria-label 'Digit n of 6'; paste fills all; Backspace moves back.",
 html='<div class="otp" role="group" aria-label="Verification code"></div>',
 css=""".f07 .otp { display: flex; gap: 8px; }
.f07 .otp input { width: 38px; height: 46px; text-align: center; font: 800 20px system-ui, sans-serif; background: #17181B; color: #EDEDED; border: 1px solid #3A3B40; border-radius: 9px; outline: none;
  transition: border-color var(--a-dur-2) var(--a-ease-out), background-color var(--a-dur-3) var(--a-ease-out); }
.f07 .otp input:focus { border-color: #A3E635; }
.f07 .otp.ok input { border-color: #4ADE80; background: #052E16; }""",
 js="""const box = root.querySelector('.otp');
box.innerHTML = Array.from({ length: 6 }, (_, i) => `<input inputmode="numeric" maxlength="1" aria-label="Digit ${i + 1} of 6">`).join('');
const ins = [...box.querySelectorAll('input')];
const check = () => {
  const full = ins.every(i => i.value);
  if (full && !box.classList.contains('ok')) { box.classList.add('ok'); Animate.stagger(ins, [{ transform: 'scale(1.06)' }, { transform: 'none' }], { duration: Animate.ms('dur-2') }); }
  if (!full) box.classList.remove('ok');
};
ins.forEach((inp, k) => {
  inp.addEventListener('input', () => {
    inp.value = inp.value.replace(/\\D/g, '').slice(-1);
    if (!inp.value) return check();
    inp.animate([{ transform: 'scale(1.06)' }, { transform: 'none' }], { duration: Animate.ms('dur-2'), easing: Animate.ease('out') });
    if (ins[k + 1]) ins[k + 1].focus();
    check();
  });
  inp.addEventListener('keydown', e => { if (e.key === 'Backspace' && !inp.value && ins[k - 1]) { ins[k - 1].focus(); ins[k - 1].value = ''; check(); } });
  inp.addEventListener('paste', e => {
    const d = (e.clipboardData.getData('text') || '').replace(/\\D/g, '').slice(0, 6);
    if (!d) return;
    e.preventDefault();
    [...d].forEach((c, j) => { if (ins[j]) ins[j].value = c; });
    (ins[d.length] || ins[5]).focus(); check();
  });
});""",
 steps=[("type", "input", "123456"), ("wait", 400), ("expect", "[...root.querySelectorAll('.otp input')].map(i => i.value).join('') === '123456' && root.querySelector('.otp').classList.contains('ok')"),
        ("key", "Backspace"), ("key", "Backspace"), ("wait", 100), ("expect", "!root.querySelector('.otp').classList.contains('ok')")]),

dict(id="f08", name="Autosave status", src="",
 spec="'Saving…' with a pulsing dot appears while typing; 600 ms after the last key it crossfades to '✓ Saved' (220 ms); one fixed-width slot so nothing shifts",
 use="Editors, settings pages, notes: anything that saves without a button.",
 avoid="A toast on every save.",
 a11y="Status is role=status; only 'Saved' is announced.",
 html='<div class="ui-card as"><div class="hd"><b>Notes</b><span class="st" role="status"><span class="s1"><i class="dot a-loop"></i>Saving…</span><span class="s2">✓ Saved</span></span></div><textarea class="ui-input" rows="4" aria-label="Notes">Launch plan</textarea></div>',
 css=""".f08 .as { width: 270px; display: grid; gap: 8px; }
.f08 .hd { display: flex; justify-content: space-between; align-items: center; }
.f08 .st { display: inline-grid; font-size: 12px; color: #8B8D94; }
.f08 .st > span { grid-area: 1 / 1; display: flex; align-items: center; gap: 6px; justify-self: end; opacity: 0; transition: opacity var(--a-dur-3) var(--a-ease-out); }
.f08 .st.saving .s1, .f08 .st.saved .s2 { opacity: 1; }
.f08 .s2 { color: #4ADE80; }
.f08 .dot { width: 6px; height: 6px; border-radius: 50%; background: #FBBF24; animation: f08p 1s ease-in-out infinite; }
@keyframes f08p { 50% { opacity: .3; } }
.f08 textarea { resize: none; }""",
 js="""const ta = root.querySelector('textarea'), st = root.querySelector('.st');
let t = null;
ta.addEventListener('input', () => {
  st.className = 'st saving';
  clearTimeout(t);
  t = setTimeout(() => { st.className = 'st saved'; }, 600);
});""",
 steps=[("type", "textarea", " v2"), ("wait", 250), ("expect", "root.querySelector('.st').classList.contains('saving')"), ("wait", 900),
        ("expect", "root.querySelector('.st').classList.contains('saved') && T.op(root.querySelector('.s2')) > 0.99")]),

dict(id="f09", name="Search that expands", src="",
 spec="search field grows from 150 to 250 px when focused (300 ms ease-out) and shrinks back when empty and blurred",
 use="Headers where search is secondary but always available.",
 avoid="Collapsing while the field still has text.",
 a11y="It is always a real, focusable input with a label.",
 html='<form class="sr" role="search"><svg class="ui-icon" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/></svg><input class="ui-input" placeholder="Search" aria-label="Search"></form>',
 css=""".f09 .sr { position: relative; }
.f09 .sr svg { position: absolute; left: 10px; top: 50%; translate: 0 -50%; color: #8B8D94; }
.f09 .sr input { width: 150px; padding-left: 34px; border-radius: 999px; transition: width var(--a-dur-4) var(--a-ease-out); }
.f09 .sr input:focus, .f09 .sr input:not(:placeholder-shown) { width: 250px; }""",
 js="root.querySelector('form').addEventListener('submit', e => e.preventDefault());",
 steps=[("click", "input"), ("wait", 450), ("expect", "root.querySelector('input').getBoundingClientRect().width > 245")]),

dict(id="f10", name="Slider value bubble", src="",
 spec="a bubble above the thumb shows the value and follows it; while dragging it grows (scale 1 -> 1.15, 160 ms) and settles on release",
 use="Price ranges, volume, any range where the exact value matters.",
 avoid="Hiding the value until release.",
 a11y="Native <input type=range> keeps keyboard and screen-reader support; aria-valuetext adds units.",
 html='<div class="rg"><output class="bub">50</output><input type="range" min="0" max="100" value="50" aria-label="Budget" aria-valuetext="50 percent"></div>',
 css=""".f10 .rg { position: relative; width: 250px; padding-top: 34px; }
.f10 input { width: 100%; accent-color: #A3E635; }
.f10 .bub { position: absolute; top: 0; left: 0; translate: -50% 0; background: #F4F4F5; color: #111; font: 700 12px system-ui, sans-serif; padding: 4px 8px; border-radius: 6px;
  transition: transform var(--a-dur-2) var(--a-ease-out); }
.f10 .rg.drag .bub { transform: scale(1.15); }""",
 js="""const rg = root.querySelector('.rg'), r = root.querySelector('input'), bub = root.querySelector('.bub');
const place = () => {
  const p = (r.value - r.min) / (r.max - r.min), thumb = 16;
  bub.style.left = `calc(${p * 100}% + ${(0.5 - p) * thumb}px)`;
  bub.textContent = r.value;
  r.setAttribute('aria-valuetext', r.value + ' percent');
};
r.addEventListener('input', place);
r.addEventListener('pointerdown', () => rg.classList.add('drag'));
['pointerup', 'blur'].forEach(t => r.addEventListener(t, () => rg.classList.remove('drag')));
place();""",
 steps=[("eval", "const r = root.querySelector('input'); r.value = 80; r.dispatchEvent(new Event('input'))"), ("wait", 100),
        ("expect", "root.querySelector('.bub').textContent === '80' && root.querySelector('.bub').getBoundingClientRect().left > root.querySelector('.rg').getBoundingClientRect().left + 150")]),

dict(id="f11", name="Stepper with direction", src="",
 spec="+ makes the new number rise from below, − makes it drop from above (220 ms ease-out); the old number leaves the opposite way",
 use="Quantities in carts, guests, seats.",
 avoid="The same animation for up and down.",
 a11y="The value is in an aria-live output; buttons have labels and disabled states at limits.",
 html='<div class="ui-card stp"><button class="ui-btn dark mi" aria-label="Decrease">−</button><output class="val a-tnum" aria-live="polite"><span>1</span></output><button class="ui-btn dark pl" aria-label="Increase">+</button></div>',
 css=""".f11 .stp { display: flex; align-items: center; gap: 12px; padding: 8px; }
.f11 .stp button { width: 36px; height: 36px; padding: 0; font-size: 18px; }
.f11 .val { display: inline-grid; width: 34px; height: 30px; overflow: hidden; place-items: center; font: 800 22px system-ui, sans-serif; }
.f11 .val span { grid-area: 1 / 1; }""",
 js="""const out = root.querySelector('.val');
let v = 1;
const set = d => {
  const nv = Math.max(0, Math.min(9, v + d)); if (nv === v) return; v = nv;
  const old = out.lastElementChild, nu = document.createElement('span'); nu.textContent = v; out.appendChild(nu);
  const o = { duration: Animate.ms('dur-3'), easing: Animate.ease('out') }, y = d > 0 ? 100 : -100;
  nu.animate([{ transform: `translateY(${y}%)`, opacity: 0 }, { transform: 'none', opacity: 1 }], o);
  old.animate([{ transform: 'none', opacity: 1 }, { transform: `translateY(${-y}%)`, opacity: 0 }], { ...o, fill: 'forwards' }).onfinish = () => old.remove();
  root.querySelector('.mi').disabled = v === 0; root.querySelector('.pl').disabled = v === 9;
};
root.querySelector('.pl').addEventListener('click', () => set(1));
root.querySelector('.mi').addEventListener('click', () => set(-1));""",
 steps=[("click", ".pl"), ("wait", 30), ("expect", "T.ty(root.querySelector('.val').lastElementChild) > 2", "motion"), ("wait", 350),
        ("click", ".mi"), ("wait", 30), ("expect", "T.ty(root.querySelector('.val').lastElementChild) < -2", "motion"), ("wait", 350),
        ("expect", "root.querySelector('.val').textContent === '1'")]),

dict(id="f12", name="Checkbox draw", src="",
 spec="box fills (160 ms) and the check mark draws itself (stroke-dashoffset 18 -> 0, 220 ms ease-out, 60 ms delay)",
 use="Custom checkboxes in lists and settings.",
 avoid="Custom checkboxes that drop the native input (no keyboard, no forms).",
 a11y="A real <input type=checkbox> is the control; the drawing is aria-hidden.",
 html='<label class="cb"><input type="checkbox"><span class="box" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M3.5 8.5l3 3 6-7"/></svg></span>Email me product updates</label>',
 css=""".f12 .cb { display: flex; align-items: center; gap: 10px; cursor: pointer; }
.f12 .cb input { position: absolute; opacity: 0; width: 1px; height: 1px; }
.f12 .box { width: 20px; height: 20px; border-radius: 6px; border: 2px solid #52525B; display: grid; place-items: center;
  transition: background-color var(--a-dur-2) var(--a-ease-out), border-color var(--a-dur-2) var(--a-ease-out); }
.f12 .box svg { width: 14px; height: 14px; fill: none; stroke: #111; stroke-width: 2.4; stroke-linecap: round; stroke-linejoin: round;
  stroke-dasharray: 18; stroke-dashoffset: 18; transition: stroke-dashoffset var(--a-dur-3) var(--a-ease-out) 60ms; }
.f12 .cb input:checked + .box { background: #A3E635; border-color: #A3E635; }
.f12 .cb input:checked + .box svg { stroke-dashoffset: 0; }
.f12 .cb input:focus-visible + .box { outline: 2px solid #A3E635; outline-offset: 2px; }""",
 js="",
 steps=[("click", ".cb"), ("wait", 400), ("expect", "root.querySelector('input').checked && parseFloat(getComputedStyle(root.querySelector('.box svg')).strokeDashoffset) < 0.5")]),

dict(id="f13", name="Drop zone and upload", src="",
 spec="dragging a file over the zone tints it and lifts the icon 4 px (160 ms); the upload bar fills (scaleX), then the row turns into '✓ Uploaded' (220 ms)",
 use="File and image uploads.",
 avoid="A drop zone that gives no feedback until the drop.",
 a11y="The zone is a real button, so it works without drag and drop. In production its click opens a hidden <input type=file>; here it simulates an upload. Progress has role=progressbar.",
 html='<div class="ui-card dz"><button class="zone"><span class="ico" aria-hidden="true">⬆</span><span>Drop files or <u>browse</u></span></button><div class="row" hidden><span class="nm">brief.pdf</span><span class="track" role="progressbar" aria-label="Upload progress" aria-valuemin="0" aria-valuemax="100"><i></i></span><span class="done">✓ Uploaded</span></div></div>',
 css=""".f13 .dz { width: 270px; display: grid; gap: 8px; }
.f13 .zone { display: grid; justify-items: center; gap: 6px; padding: 18px; border: 2px dashed #3A3B40; border-radius: 12px; background: none; color: #EDEDED; font: inherit; cursor: pointer;
  transition: background-color var(--a-dur-2) var(--a-ease-out), border-color var(--a-dur-2) var(--a-ease-out); }
.f13 .ico { font-size: 20px; transition: transform var(--a-dur-2) var(--a-ease-out); }
.f13 .zone.over { background: rgba(163,230,53,.08); border-color: #A3E635; }
.f13 .zone.over .ico { transform: translateY(-4px); }
.f13 .row { display: grid; grid-template-columns: auto 1fr; align-items: center; gap: 10px; font-size: 13px; }
.f13 .row[hidden] { display: none; }
.f13 .track { height: 6px; border-radius: 3px; background: #2A2B30; overflow: hidden; }
.f13 .track i { display: block; height: 100%; background: #A3E635; transform: scaleX(0); transform-origin: left; }
.f13 .done { grid-column: 2; grid-row: 1; justify-self: end; color: #4ADE80; font-weight: 700; opacity: 0; transition: opacity var(--a-dur-3) var(--a-ease-out); }
.f13 .row.ok .track { opacity: 0; transition: opacity var(--a-dur-2) var(--a-ease-out); }
.f13 .row.ok .done { opacity: 1; }""",
 js="""const zone = root.querySelector('.zone'), row = root.querySelector('.row'), bar = row.querySelector('.track i'), tr = row.querySelector('.track');
['dragenter', 'dragover'].forEach(t => zone.addEventListener(t, e => { e.preventDefault(); zone.classList.add('over'); }));
['dragleave', 'drop'].forEach(t => zone.addEventListener(t, e => { e.preventDefault(); zone.classList.remove('over'); if (t === 'drop') upload(); }));
const upload = () => {
  row.hidden = false; row.classList.remove('ok');
  const a = bar.animate([{ transform: 'scaleX(0)' }, { transform: 'scaleX(1)' }], { duration: Animate.d(1200), easing: 'cubic-bezier(.3,.6,.4,1)', fill: 'forwards' });
  a.onfinish = () => { row.classList.add('ok'); tr.setAttribute('aria-valuenow', 100); };
};
zone.addEventListener('click', upload);""",
 steps=[("eval", "root.querySelector('.zone').dispatchEvent(new Event('dragenter', { bubbles: true, cancelable: true }))"), ("wait", 250),
        ("expect", "root.querySelector('.zone').classList.contains('over') && T.ty(root.querySelector('.ico')) < -3"),
        ("eval", "root.querySelector('.zone').dispatchEvent(new Event('dragleave', { bubbles: true, cancelable: true }))"),
        ("click", ".zone"), ("wait", 1500), ("expect", "root.querySelector('.row').classList.contains('ok') && T.op(root.querySelector('.done')) > 0.99")]),
]

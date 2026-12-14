/* Animate helpers: small, dependency-free motion utilities.
   Every helper reads the CSS tokens in animate.css, respects prefers-reduced-motion,
   and starts from the element's current state, so a new action interrupts and retargets. */
(function () {
  const rootEl = document.documentElement;
  const mqReduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  const mqFine = window.matchMedia('(hover: hover) and (pointer: fine)');

  const A = {
    reduced: () => mqReduce.matches,
    finePointer: () => mqFine.matches,
    /* token readers: A.ms('dur-3') -> 220, A.ease('out') -> 'cubic-bezier(...)' */
    ms(name) { return parseFloat(getComputedStyle(rootEl).getPropertyValue('--a-' + name)) || 0; },
    ease(name) { return getComputedStyle(rootEl).getPropertyValue('--a-ease-' + name).trim() || 'ease'; },
    /* an exact duration in ms that still collapses to 1 ms with reduced motion */
    d(ms) { return A.reduced() ? 1 : ms; },

    /* FLIP: measure, change the DOM, then animate each element from where it was. */
    flip(elements, mutate, opts = {}) {
      const els = Array.from(elements);
      const first = new Map(els.map(e => [e, e.getBoundingClientRect()]));
      els.forEach(e => e.getAnimations().forEach(a => a.cancel()));
      mutate();
      const duration = opts.duration ?? A.ms('dur-4');
      const easing = opts.easing ?? A.ease('out');
      els.forEach(e => {
        const f = first.get(e), l = e.getBoundingClientRect();
        const dx = f.left - l.left, dy = f.top - l.top;
        if (!dx && !dy) return;
        e.animate([{ transform: `translate(${dx}px, ${dy}px)` }, { transform: 'none' }], { duration, easing });
      });
    },

    /* Animate an element's height across a DOM/state change (accordions, expanding cards). */
    height(el, mutate, opts = {}) {
      const h0 = el.getBoundingClientRect().height;
      el.getAnimations().forEach(a => a.cancel());
      mutate();
      const h1 = el.getBoundingClientRect().height;
      if (h0 === h1) return null;
      const prev = el.style.overflow;
      el.style.overflow = 'hidden';
      const anim = el.animate([{ height: h0 + 'px' }, { height: h1 + 'px' }], // motion-audit: ignore - this helper exists to animate height
        { duration: opts.duration ?? A.ms('dur-4'), easing: opts.easing ?? A.ease('out') });
      anim.onfinish = anim.oncancel = () => { el.style.overflow = prev; };
      return anim;
    },

    /* Collapse an element (height, margin, opacity to 0), then run done(). */
    collapse(el, done, opts = {}) {
      const h = el.getBoundingClientRect().height;
      const cs = getComputedStyle(el);
      el.style.overflow = 'hidden';
      const anim = el.animate([ // motion-audit: ignore - collapsing a removed row needs height
        { height: h + 'px', opacity: 1, marginTop: cs.marginTop, marginBottom: cs.marginBottom, paddingTop: cs.paddingTop, paddingBottom: cs.paddingBottom },
        { height: '0px', opacity: 0, marginTop: '0px', marginBottom: '0px', paddingTop: '0px', paddingBottom: '0px' }],
        { duration: opts.duration ?? A.ms('dur-3'), easing: opts.easing ?? A.ease('inout'), fill: 'forwards' });
      anim.onfinish = () => { done && done(); };
      return anim;
    },

    /* Count a number from its current value to `to`. Interruptible; tabular figures expected. */
    count(el, to, opts = {}) {
      const { decimals = 0, prefix = '', suffix = '' } = opts;
      let duration = opts.duration ?? 700;
      if (A.reduced()) duration = 0;
      const from = el._aVal ?? (parseFloat(String(el.textContent).replace(/[^0-9.-]/g, '')) || 0);
      cancelAnimationFrame(el._aRaf);
      const fmt = v => prefix + v.toLocaleString('en-US', { minimumFractionDigits: decimals, maximumFractionDigits: decimals }) + suffix;
      const t0 = performance.now();
      const step = now => {
        const p = duration ? Math.min(1, (now - t0) / duration) : 1;
        const e = 1 - Math.pow(1 - p, 3);
        el._aVal = from + (to - from) * e;
        el.textContent = fmt(el._aVal);
        if (p < 1) el._aRaf = requestAnimationFrame(step);
        else { el._aVal = to; el.textContent = fmt(to); }
      };
      el._aRaf = requestAnimationFrame(step);
    },

    /* Animate a list of elements in with a stagger. */
    stagger(els, keyframes, opts = {}) {
      const gap = opts.gap ?? A.ms('stagger');
      return Array.from(els).map((e, i) => e.animate(keyframes, {
        duration: opts.duration ?? A.ms('dur-4'), easing: opts.easing ?? A.ease('out'),
        delay: i * gap, fill: 'backwards' }));
    },

    /* Decorative burst from an element's centre. Skipped with reduced motion. */
    particles(el, opts = {}) {
      if (A.reduced()) return;
      const { count = 10, colors = ['#A3E635', '#22C55E', '#FACC15'], distance = 28, duration = 300 } = opts;
      const r = el.getBoundingClientRect();
      const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
      for (let i = 0; i < count; i++) {
        const p = document.createElement('span');
        p.setAttribute('aria-hidden', 'true');
        p.style.cssText = `position:fixed;left:${cx - 3}px;top:${cy - 3}px;width:6px;height:6px;border-radius:50%;pointer-events:none;z-index:9999;background:${colors[i % colors.length]}`;
        document.body.appendChild(p);
        const ang = (i / count) * Math.PI * 2 + Math.random() * 0.5;
        const d = distance * (0.7 + Math.random() * 0.6);
        p.animate([{ transform: 'translate(0,0) scale(1)', opacity: 1 },
          { transform: `translate(${Math.cos(ang) * d}px, ${Math.sin(ang) * d}px) scale(.4)`, opacity: 0 }],
          { duration, easing: A.ease('out') }).onfinish = () => p.remove();
      }
    },

    /* Hold to confirm: press and hold `ms`; releasing early cancels. Works with pointer and Space/Enter. */
    hold(btn, opts = {}) {
      const ms = opts.ms ?? 1200;
      const fill = btn.querySelector('[data-hold-fill]');
      let anim = null, timer = null, done = false;
      const start = e => {
        if (done || timer) return;
        if (e.type === 'keydown' && e.key !== ' ' && e.key !== 'Enter') return;
        if (e.type === 'keydown') e.preventDefault();
        if (e.repeat) return;
        anim = fill && fill.animate([{ transform: 'scaleX(0)' }, { transform: 'scaleX(1)' }],
          { duration: ms, easing: 'linear', fill: 'forwards' });  // a time rule, not decoration: kept with reduced motion
        opts.onStart && opts.onStart();
        timer = setTimeout(() => { done = true; timer = null; opts.onConfirm && opts.onConfirm(); }, ms);
      };
      const cancel = () => {
        if (!timer) return;
        clearTimeout(timer); timer = null;
        if (anim) { anim.reverse(); anim.playbackRate = 4; }
        opts.onCancel && opts.onCancel();
      };
      btn.addEventListener('pointerdown', start);
      btn.addEventListener('keydown', start);
      ['pointerup', 'pointerleave', 'pointercancel', 'keyup', 'blur'].forEach(t => btn.addEventListener(t, cancel));
      return { reset() { done = false; anim && anim.cancel(); } };
    },

    /* Swipe a row left to reveal an action; past the threshold it completes, otherwise it snaps back. */
    swipe(row, opts = {}) {
      const content = row.querySelector('[data-swipe-content]');
      const threshold = opts.threshold ?? 0.35;
      let x0 = null, dx = 0;
      content.addEventListener('pointerdown', e => {
        if (e.target.closest('button, a, input, select, textarea')) return; // let controls inside the row get their click
        x0 = e.clientX; dx = 0; content.setPointerCapture(e.pointerId);
        content.getAnimations().forEach(a => a.cancel());
        content.style.transition = 'none';
      });
      content.addEventListener('pointermove', e => {
        if (x0 === null) return;
        dx = Math.min(0, e.clientX - x0);
        content.style.transform = `translateX(${dx}px)`;
      });
      const end = () => {
        if (x0 === null) return;
        x0 = null;
        const w = row.getBoundingClientRect().width;
        content.style.transition = '';
        if (-dx > w * threshold) {
          const a = content.animate([{ transform: `translateX(${dx}px)` }, { transform: `translateX(${-w}px)` }],
            { duration: A.ms('dur-3'), easing: A.ease('in'), fill: 'forwards' });
          a.onfinish = () => opts.onAction && opts.onAction(row);
        } else {
          content.style.transform = '';
          content.animate([{ transform: `translateX(${dx}px)` }, { transform: 'none' }],
            { duration: A.ms('dur-4'), easing: A.ease('spring') });
        }
      };
      content.addEventListener('pointerup', end);
      content.addEventListener('pointercancel', end);
    },

    /* Elastic overscroll: dragging past the start or end of a scroller moves with resistance, then springs back. */
    overscroll(scroller, opts = {}) {
      const inner = scroller.querySelector('[data-overscroll-inner]');
      const k = opts.resistance ?? 0.35, max = opts.max ?? 64;
      let y0 = null, off = 0;
      const atTop = () => scroller.scrollTop <= 0;
      const atEnd = () => Math.ceil(scroller.scrollTop + scroller.clientHeight) >= scroller.scrollHeight;
      const release = () => {
        if (!off) return;
        inner.animate([{ transform: `translateY(${off}px)` }, { transform: 'none' }],
          { duration: A.ms('dur-5'), easing: A.ease('spring') });
        inner.style.transform = ''; off = 0;
      };
      scroller.addEventListener('pointerdown', e => { y0 = e.clientY; scroller.setPointerCapture(e.pointerId); });
      scroller.addEventListener('pointermove', e => {
        if (y0 === null) return;
        const d = e.clientY - y0;
        if ((d > 0 && atTop()) || (d < 0 && atEnd())) {
          off = Math.max(-max, Math.min(max, d * k));
          inner.style.transform = `translateY(${off}px)`;
        } else { scroller.scrollTop -= e.movementY; }
      });
      ['pointerup', 'pointercancel'].forEach(t => scroller.addEventListener(t, () => { y0 = null; release(); }));
      let wheelTimer = null;
      scroller.addEventListener('wheel', e => {
        if ((e.deltaY < 0 && atTop()) || (e.deltaY > 0 && atEnd())) {
          off = Math.max(-max, Math.min(max, off - e.deltaY * k * 0.3));
          inner.style.transform = `translateY(${off}px)`;
          clearTimeout(wheelTimer); wheelTimer = setTimeout(release, 120);
        }
      }, { passive: true });
    },

    /* Toast: slides up into a stack; auto-dismisses; hover pauses. Returns { el, dismiss }. */
    toast(stack, html, opts = {}) {
      const t = document.createElement('div');
      t.className = opts.className || 'a-toast';
      t.setAttribute('role', 'status');
      t.innerHTML = html;
      stack.appendChild(t);
      t.animate([{ opacity: 0, transform: `translateY(${A.ms('rise')}px) scale(.98)` }, { opacity: 1, transform: 'none' }],
        { duration: A.ms('dur-3'), easing: A.ease('out') });
      let timer = null;
      const dismiss = () => {
        clearTimeout(timer);
        if (!t.isConnected || t._leaving) return;
        t._leaving = true;
        A.collapse(t, () => t.remove(), { duration: A.ms('dur-2') });
      };
      const arm = () => { timer = setTimeout(dismiss, opts.ms ?? 4000); };
      // hover or keyboard focus pauses the timer, so people have time to read and reach Undo
      t.addEventListener('pointerenter', () => clearTimeout(timer));
      t.addEventListener('pointerleave', () => { if (!t.contains(document.activeElement)) arm(); });
      t.addEventListener('focusin', () => clearTimeout(timer));
      t.addEventListener('focusout', e => { if (!t.contains(e.relatedTarget)) arm(); });
      arm();
      return { el: t, dismiss };
    },

    /* Circular reveal of a new look from an origin element's centre (theme switch). */
    circleReveal(el, apply, originEl, opts = {}) {
      if (A.reduced()) { apply(el); return; }
      const parent = el.parentElement;
      if (getComputedStyle(parent).position === 'static') parent.style.position = 'relative';
      const clone = el.cloneNode(true);
      clone.setAttribute('aria-hidden', 'true');
      Object.assign(clone.style, { position: 'absolute', left: el.offsetLeft + 'px', top: el.offsetTop + 'px',
        width: el.offsetWidth + 'px', height: el.offsetHeight + 'px', margin: '0', pointerEvents: 'none' });
      apply(clone);
      parent.appendChild(clone);
      const er = el.getBoundingClientRect(), orr = originEl.getBoundingClientRect();
      const x = orr.left + orr.width / 2 - er.left, y = orr.top + orr.height / 2 - er.top;
      const r = Math.hypot(Math.max(x, er.width - x), Math.max(y, er.height - y));
      const a = clone.animate([{ clipPath: `circle(0px at ${x}px ${y}px)` }, { clipPath: `circle(${r}px at ${x}px ${y}px)` }],
        { duration: opts.duration ?? A.ms('dur-5'), easing: A.ease('inout') });
      a.onfinish = () => { apply(el); clone.remove(); };
      return a;
    },

    /* Magnetic: the element leans toward the pointer, at most `max` px. Fine pointers only. */
    magnetic(el, opts = {}) {
      if (!A.finePointer()) return;
      const max = opts.max ?? 10, zone = opts.zone || el.parentElement;
      el.style.transition = `transform ${A.ms('dur-4')}ms ${A.ease('out')}`;
      zone.addEventListener('pointermove', e => {
        if (A.reduced()) return;
        const r = el.getBoundingClientRect();
        const dx = e.clientX - (r.left + r.width / 2), dy = e.clientY - (r.top + r.height / 2);
        const d = Math.hypot(dx, dy) || 1, k = Math.min(1, d / 120);
        el.style.transform = `translate(${(dx / d) * max * k}px, ${(dy / d) * max * k}px)`;
      });
      zone.addEventListener('pointerleave', () => { el.style.transform = ''; });
    },

    /* Spotlight: sets --mx/--my on the element so CSS can draw a light under the pointer. Fine pointers only. */
    spotlight(el) {
      if (!A.finePointer()) return;
      el.addEventListener('pointermove', e => {
        const r = el.getBoundingClientRect();
        el.style.setProperty('--mx', (e.clientX - r.left) + 'px');
        el.style.setProperty('--my', (e.clientY - r.top) + 'px');
      });
    },

    /* Tilt: small 3D rotation toward the pointer, at most `max` degrees. Fine pointers only. */
    tilt(el, opts = {}) {
      if (!A.finePointer()) return;
      const max = opts.max ?? 6;
      el.style.transition = `transform ${A.ms('dur-3')}ms ${A.ease('out')}`;
      el.addEventListener('pointermove', e => {
        if (A.reduced()) return;
        const r = el.getBoundingClientRect();
        const px = (e.clientX - r.left) / r.width - 0.5, py = (e.clientY - r.top) / r.height - 0.5;
        el.style.transform = `perspective(600px) rotateX(${-py * max * 2}deg) rotateY(${px * max * 2}deg)`;
      });
      el.addEventListener('pointerleave', () => { el.style.transform = ''; });
    },

    /* Sortable list: drag an item; the others move out of the way while you drag. Alt+Arrow keys also move. */
    sortable(list, opts = {}) {
      const items = () => Array.from(list.querySelectorAll('[data-sort]'));
      list.addEventListener('pointerdown', e => {
        const item = e.target.closest('[data-sort]');
        if (!item || !list.contains(item)) return;
        e.preventDefault();
        item.setPointerCapture(e.pointerId);
        if (getComputedStyle(list).position === 'static') list.style.position = 'relative';
        /* layout positions (offsetTop) ignore running transforms, so the drop index never flickers */
        const yIn = ev => ev.clientY - list.getBoundingClientRect().top - list.clientTop + list.scrollTop;
        const grab = yIn(e) - item.offsetTop;
        item.classList.add('is-dragging');
        const move = ev => {
          const all = items(), others = all.filter(i => i !== item), y = yIn(ev);
          let idx = others.findIndex(o => y < o.offsetTop + o.offsetHeight / 2);
          if (idx === -1) idx = others.length;
          if (idx !== all.indexOf(item)) A.flip(others, () => list.insertBefore(item, others[idx] || null), { duration: A.ms('dur-3') });
          item.style.transform = `translateY(${y - grab - item.offsetTop}px)`;
        };
        const up = () => {
          item.removeEventListener('pointermove', move);
          item.removeEventListener('pointerup', up);
          item.removeEventListener('pointercancel', up);
          const t = item.style.transform || 'none';
          item.style.transform = '';
          item.classList.remove('is-dragging');
          item.animate([{ transform: t }, { transform: 'none' }], { duration: A.ms('dur-3'), easing: A.ease('out') });
          opts.onEnd && opts.onEnd(items());
        };
        item.addEventListener('pointermove', move);
        item.addEventListener('pointerup', up);
        item.addEventListener('pointercancel', up);
      });
      list.addEventListener('keydown', e => {
        const item = e.target.closest('[data-sort]');
        if (!item || !e.altKey || (e.key !== 'ArrowUp' && e.key !== 'ArrowDown')) return;
        e.preventDefault();
        const all = items(), i = all.indexOf(item), j = e.key === 'ArrowUp' ? i - 1 : i + 1;
        if (j < 0 || j >= all.length) return;
        A.flip(all, () => list.insertBefore(item, e.key === 'ArrowUp' ? all[j] : all[j].nextSibling));
        item.focus();
        opts.onEnd && opts.onEnd(items());
      });
    },

    /* Watch elements enter the viewport once; calls fn(el). */
    inView(els, fn, opts = {}) {
      const io = new IntersectionObserver(entries => entries.forEach(en => {
        if (en.isIntersecting) { io.unobserve(en.target); fn(en.target); }
      }), { root: opts.root || null, threshold: opts.threshold ?? 0.2 });
      Array.from(els).forEach(e => io.observe(e));
      return io;
    },
  };

  window.Animate = A;
})();

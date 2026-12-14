# Tokens

All motion values live in `assets/animate.css` as CSS custom properties. Components read them; nothing hard-codes a duration.
Retune the whole product by editing this one block.

```css
:root {
  --a-dur-1: 100ms;   /* press, hover colour */
  --a-dur-2: 160ms;   /* small state changes, exits */
  --a-dur-3: 220ms;   /* default UI transition */
  --a-dur-4: 300ms;   /* icon morphs, panels */
  --a-dur-5: 480ms;   /* large surfaces, page-level, theme reveal */
  --a-ease-out: cubic-bezier(.22, 1, .36, 1);
  --a-ease-in: cubic-bezier(.55, 0, 1, .45);
  --a-ease-inout: cubic-bezier(.65, 0, .35, 1);
  --a-ease-spring: cubic-bezier(.34, 1.56, .64, 1);
  --a-press: .96;  --a-lift: -2px;  --a-rise: 8px;  --a-stagger: 40ms;
}
@media (prefers-reduced-motion: reduce) {
  :root { --a-dur-1: 1ms; --a-dur-2: 1ms; --a-dur-3: 1ms; --a-dur-4: 1ms; --a-dur-5: 1ms;
          --a-press: 1; --a-lift: 0px; --a-rise: 0px; --a-stagger: 0ms; }
  .a-loop, .a-loop *, .a-loop::before, .a-loop::after, .a-loop *::before, .a-loop *::after { animation: none !important; }
}
```

## Using them

CSS:
```css
.menu { transition: opacity var(--a-dur-3) var(--a-ease-out), transform var(--a-dur-3) var(--a-ease-out); }
.menu.leaving { transition-duration: var(--a-dur-2); transition-timing-function: var(--a-ease-in); }
```

JavaScript (Web Animations API) through the helpers, which read the same variables:
```js
el.animate(keyframes, { duration: Animate.ms('dur-3'), easing: Animate.ease('out') });
el.animate(keyframes, { duration: Animate.d(1200) });   // a one-off length that still drops to 1 ms with reduced motion
```
`Animate.ms()` expects the token in milliseconds (`220ms`, not `0.22s`).

## Utilities

| Class | Does |
|---|---|
| `.a-tnum` | `font-variant-numeric: tabular-nums` so changing numbers do not shift |
| `.a-press` | press scale on `:active` (100 ms in, spring back out) |
| `.a-focus` | visible `:focus-visible` outline |
| `.a-loop` | marks a decorative loop (pulse, shimmer, marquee, typing dots) so reduced motion stops it, including on `::before` / `::after` |

## Why 1 ms and not 0

A CSS transition whose duration and delay are both 0 never starts, so `transitionend` never fires and code waiting for it (removing an element after it fades) never runs.
1 ms is instant to the eye but still fires the events and resolves `animation.finished`.

## Retuning

- A calmer product (enterprise, data-heavy): multiply durations by 0.8 and use `--a-ease-out` for the spring.
- A playful product (consumer, games): keep durations, raise the spring overshoot (`cubic-bezier(.34, 1.8, .64, 1)`), `--a-press: .94`.
- Never go above about 500 ms for anything the user waits on.

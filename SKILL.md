---
name: animate
description: Add UI motion and microinteractions that make a website or app feel alive - button press, tab indicators, counters, FLIP lists, drag, swipe, toasts, skeletons, theme reveal and 104 tested patterns. Use when building or polishing any UI, or for "animate", "microinteraction", "make it feel alive/premium/smooth", "transition", "hover effect", "motion design", or a motion audit.
---

# Animate

104 tested motion patterns, one token set and a small helper library. The idea comes from two
"Microinteractions" videos (13 + 11 patterns, all 24 included): **same design, only motion changes.**
The layout and colours stay; motion explains what happened, where things came from and where they went.

Code is plain HTML / CSS / JS (works in any web stack). For React (Motion), SwiftUI, Jetpack Compose
and Flutter, map each pattern with `references/frameworks.md`.

## The 12 rules

1. **Motion explains a change.** Every animation answers "what happened?" (pressed, moved, added, removed, saved). No change, no motion.
2. **Fast.** Press 100 ms · small change 160 ms · default 220 ms · panels/icons 300 ms · large surfaces 480 ms. Over 500 ms only for page-level or decorative motion.
3. **Ease out to enter, ease in to leave, and leaving is faster** (about 160 ms vs 220 ms). Never `linear` for UI (fine for spinners and marquees).
4. **Transform and opacity only** where possible. For height use `grid-template-rows: 0fr → 1fr` or the `Animate.height` helper; never `transition: all`.
5. **Start from where it is.** Things grow from their trigger (card from its slot, theme from the toggle, menu from its button, image from its thumbnail). Keeps people oriented.
6. **Direction has meaning.** Forward slides in from the right, back from the left; numbers going up roll up; a removed item leaves the way it would be thrown out.
7. **Interruptible.** A new input retargets from the current state - never wait, never jump. CSS transitions and WAAPI do this when you change the target; don't queue animations.
8. **No layout shift.** Skeletons keep the content's exact bounds; numbers use `tabular-nums`; badges and icons reserve their space.
9. **Others make room.** When one item moves (drag, remove, filter, sort), the rest slide with FLIP instead of jumping.
10. **Show undo by reversing.** An undone delete goes back into the exact slot it left.
11. **Reduced motion is a requirement.** Under `prefers-reduced-motion: reduce` every duration becomes 1 ms, distances become 0, decorative loops stop (a spinner that is the only sign of progress keeps turning), decorative effects (particles, confetti, parallax, tilt) are skipped. The state change itself must still happen.
12. **Pointer-only effects stay pointer-only.** Magnetic, spotlight, tilt, parallax and hover-preview run only under `(hover: hover) and (pointer: fine)`. Every hover reveal has a `:focus-visible` twin.

Frequency rule: the more often a person uses something, the less it should move. A button pressed 100 times a day gets a 100 ms scale; a once-a-week milestone may get confetti.

## Workflow

1. **Audit what exists.** `python3 scripts/motion_audit.py <src dir>` finds `transition: all`, slow UI motion, layout-property animation, linear UI easing, scale(0) pops, removed focus outlines and missing reduced-motion handling. Fix errors first.
2. **Find the moments.** List the state changes in the screen (press, open, add, remove, load, save, error, navigate, sort, switch theme). Each one is a candidate; skip changes that happen constantly.
3. **Pick patterns.** Look up each moment in `references/catalog.md` (one line per pattern, 104 rows, grouped in 8 categories). Open the category file for the full tested code.
4. **Implement with the tokens.** Copy `assets/animate.css` (tokens + reduced motion) and, if a pattern uses `Animate.*`, `assets/animate.js`. Use `var(--a-dur-3)` / `Animate.ms('dur-3')`, never raw numbers, so one file tunes the whole product. Rename the demo class prefix (`.p01`, `.n02`…) to your component's class.
5. **Verify.** Run the audit again. Then check by hand or in Playwright: (a) the end state is right, (b) clicking again mid-animation retargets smoothly, (c) keyboard works and focus is visible, (d) with reduced motion the state still changes, (e) nothing shifts layout. `scripts/gallery/` has the harness used to test all 104 patterns.

When the user asks to "make it feel alive" without specifics: do steps 1-2, then add at most one pattern per kind of moment (one press style, one enter style, one remove style…) and reuse it everywhere. Consistency is what makes motion feel designed.

## Tokens (assets/animate.css)

| Token | Value | Use |
|---|---|---|
| `--a-dur-1` | 100ms | press, hover colour |
| `--a-dur-2` | 160ms | small state change, exits |
| `--a-dur-3` | 220ms | default UI transition |
| `--a-dur-4` | 300ms | icon morph, panels, drawers |
| `--a-dur-5` | 480ms | large surfaces, theme reveal |
| `--a-ease-out` | cubic-bezier(.22,1,.36,1) | entering, moving |
| `--a-ease-in` | cubic-bezier(.55,0,1,.45) | leaving |
| `--a-ease-inout` | cubic-bezier(.65,0,.35,1) | on-screen A to B |
| `--a-ease-spring` | cubic-bezier(.34,1.56,.64,1) | release, pop, small overshoot |
| `--a-press` / `--a-lift` / `--a-rise` / `--a-stagger` | .96 / -2px / 8px / 40ms | press scale, hover lift, enter distance, list stagger |

Reduced motion overrides all of these in one media query. Full notes: `references/tokens.md`.

## Helper library (assets/animate.js, no dependencies, about 17 KB)

`Animate.reduced()` · `finePointer()` · `ms(name)` · `ease(name)` · `d(ms)` (1 ms when reduced) ·
`flip(els, mutate)` · `height(el, mutate)` · `collapse(el, done)` · `count(el, to)` · `stagger(els, keyframes)` ·
`particles(el)` · `hold(btn, {ms, onConfirm})` · `swipe(row, {onAction})` · `overscroll(scroller)` · `toast(stack, html)` ·
`circleReveal(el, apply, originEl)` · `magnetic(el)` · `spotlight(el)` · `tilt(el)` · `sortable(list)` · `inView(els, fn)`.
Each one respects reduced motion, and the pointer effects (magnetic, spotlight, tilt) do nothing on touch screens. Each helper has a one-line contract comment in `assets/animate.js`; the catalog shows it in use.

## Files

- `references/catalog.md` - index of all 104 patterns (id, name, what it does, file). Start here.
- `references/catalog-<category>.md` - full spec, use / avoid / accessibility notes and tested HTML + CSS + JS for each pattern. Categories: press, nav, data, lists, forms, feedback, reveal, power.
- `references/principles.md` - the rules in depth, and the table of the 24 patterns from the two videos.
- `references/tokens.md` - token reference and how to retune.
- `references/frameworks.md` - React + Motion, SwiftUI, Jetpack Compose and Flutter equivalents.
- `assets/animate.css`, `assets/animate.js` - tokens and helpers to copy into a project.
- `assets/kit.css` - the neutral demo styles used by the catalog (`.ui-card`, `.ui-btn`…); replace with the project's own.
- `assets/gallery.html` - all 104 live demos in one offline page. Open it to show a user the options.
- `scripts/motion_audit.py` - the audit (`--strict` fails on warnings, `--json` for tools; silence a line with `motion-audit: ignore`). `scripts/test_motion_audit.py` is its self-check.
- `scripts/gallery/` - rebuilds the gallery from the catalog and replays every pattern in Chromium (needs `pip install playwright && playwright install chromium`).

## Don'ts

- Don't animate on page load just to show off; first paint should be calm (one hero entrance at most).
- Don't block input while something animates.
- Don't animate focus rings, text reflow or scroll position the user didn't ask for.
- Don't loop anything forever except true "in progress" indicators; mark decorative loops `.a-loop` so reduced motion stops them.
- Don't add a library for what CSS transitions or `element.animate()` already do.

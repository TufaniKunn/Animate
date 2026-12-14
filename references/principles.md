# Motion principles

The source: two short videos, "13 Microinteractions for a better website" and "11 More Microinteractions".
Each shows the same screen twice, without and with motion. Their shared message: **same design, only motion changes.**
Motion here is not decoration. It tells people what happened, where something came from and where it went.

## The 24 patterns from the videos

All 24 are in the catalog with tested code. "What the video shows" summarises each clip, including the numbers it prints on screen (0.96, 10 px, ±45° · 300 ms, 220 ms, 1.2 s, 200 + 220 ms).

| Video · clip | Pattern | id | What the video shows |
|---|---|---|---|
| Video 1 · 01/13 | Button press | p01 | Press scales to 0.96 |
| Video 1 · 02/13 | Tab indicator | n01 | Position and width animate together |
| Video 1 · 03/13 | Number counter | d01 | Digits roll; tabular-nums |
| Video 1 · 04/13 | Expanding card | l01 | Card grows from where it is, so people keep their place |
| Video 1 · 05/13 | Magnetic button | p02 | Leans 10 px toward the pointer (max 10 px), desktop only |
| Video 1 · 06/13 | Mouse spotlight | l02 | Light follows the pointer |
| Video 1 · 07/13 | Icon morphing (menu to close) | p04 | Icon lines rotate ±45° in 300 ms |
| Video 1 · 08/13 | Expanding icon button | p03 | Expands on hover and :focus-visible |
| Video 1 · 09/13 | Slide direction | n02 | Forward enters from the right, back from the left |
| Video 1 · 10/13 | Animated sorting | d03 | Rows move to their new order |
| Video 1 · 11/13 | Drag and drop reorder | l03 | Other items move out of the way while dragging |
| Video 1 · 12/13 | Interruptible animation | t02 | Without: waits, then jumps. With: retargets from the current state |
| Video 1 · 13/13 | Animated undo | l06 | Shows it leave, then come back to the same spot |
| Video 2 · 01/11 | Theme switch reveal | r01 | New theme spreads from the toggle's centre |
| Video 2 · 02/11 | Progress steps | d02 | Fill, then the next node (220 ms) |
| Video 2 · 03/11 | Skeleton to content | s02 | Same bounds, no layout shift |
| Video 2 · 04/11 | Live input feedback | f01 | Requirements tick as you type |
| Video 2 · 05/11 | Elastic overscroll | l05 | Resistance, then release |
| Video 2 · 06/11 | Swipe actions | l04 | Drag, reveal, snap |
| Video 2 · 07/11 | Hold to confirm | p05 | Hold 1.2 s; early release cancels |
| Video 2 · 08/11 | Floating toolbar on selection | t01 | Anchored to the selection bounds |
| Video 2 · 09/11 | Particle feedback | s01 | Decorative, fades in 300 ms |
| Video 2 · 10/11 | Selection stacking | l07 | Selected items gather into one stack |
| Video 2 · 11/11 | Empty state transition | l08 | Collapse 200 ms, then rise 220 ms |

## Rules in depth

### 1. Motion explains a change
Before adding an animation, name the change it explains: pressed, opened, moved, added, removed, saved, failed, loading.
If there is no change, there is no animation. This one rule removes most bad motion (bouncing logos, idle wiggles, scroll-jacking).

### 2. Durations
| Moment | Duration | Token |
|---|---|---|
| Press feedback, hover colour | 100 ms | `--a-dur-1` |
| Small state change; anything leaving | 160 ms | `--a-dur-2` |
| Default: menus, tabs, list moves, chips | 220 ms | `--a-dur-3` |
| Icon morph, drawer, panel, modal | 300 ms | `--a-dur-4` |
| Large surface, theme reveal, page | 480 ms | `--a-dur-5` |

Bigger distance or bigger surface = a little longer. Something used many times a day = shorter.
Long motion (over 500 ms) is for decoration that does not block anything (confetti, count-up on a landing page).

### 3. Easing
- **Ease out** (`--a-ease-out`) for things that enter or move: they start fast (responsive) and settle softly.
- **Ease in** (`--a-ease-in`) for things that leave: they accelerate away and get out of the way.
- **Ease in-out** for something that travels on screen from A to B and stays visible.
- **Spring** (`--a-ease-spring`, a small overshoot) for release and pop: a button coming back up, a badge appearing, a chip being selected.
- **Linear** only for continuous things: spinners, marquees, progress tied to time.

### 4. What to animate
Transform (translate, scale, rotate) and opacity are cheap: the browser moves pixels without re-running layout.
Width, height, top, left, margin and padding re-run layout every frame and stutter on big pages.
- Height of an accordion or card: `display: grid; grid-template-rows: 0fr` → `1fr`, with the child `overflow: hidden`. Or measure and use `Animate.height`.
- Position change caused by layout (sort, filter, remove, reorder): FLIP. Measure first, change the DOM, then animate from the old position with a transform. `Animate.flip` does this.
- Never `transition: all`. It animates properties you did not plan (padding on hover, colour on theme change) and makes motion hard to reason about.

### 5. Origin
Things should come from where they belong. A menu scales from its button (`transform-origin` at the trigger). A card expands in its own slot. A theme spreads from the toggle. A lightbox grows from the thumbnail. A toast enters from the edge it lives on. People keep their place because the eye follows one object.

### 6. Direction
Spatial direction carries meaning. Forward in a flow = new content from the right. Back = from the left. Higher number = digits roll up. Stack direction = the same as where the next item goes. Swipe left to delete = the row leaves to the left.

### 7. Interruptible motion
A new input mid-animation must retarget from the current visual state. Do not wait for the first animation to finish, and do not jump to its end.
- CSS transitions are interruptible by default: change the class again and they reverse from where they are.
- With `element.animate()`, read the current value (`getComputedStyle`) before starting a new animation, then cancel the old one (this is what `Animate.count` and `Animate.flip` do).
- Never chain with `setTimeout` for visual state; use `finished` promises or `onfinish`.

### 8. No layout shift
- Skeleton placeholders have the exact bounds of the content that replaces them, so only the fill changes.
- Numbers use `font-variant-numeric: tabular-nums` so changing digits do not shake the row.
- Badges, check marks and icons reserve their space (or grow it as part of the motion, e.g. grid column `0fr → 1fr`).

### 9. Others make room
When one item moves, its neighbours move too: when you drag a row, the others slide out of the way; when you remove a card, the rest close the gap; when you filter, the survivors glide into their new places. Never let the rest of the list jump.

### 10. Undo by reversing
Undo is best understood when the removed item comes back the way it left, into the same slot. Show the item leaving (so the person knows what was removed), keep a short undo window in a toast, and on undo grow it back in place.

### 11. Reduced motion
`prefers-reduced-motion: reduce` is set by people who get dizzy or distracted by motion. Respect it fully:
- Durations become 1 ms (not 0, so `transitionend` and `finished` still fire), distances become 0.
- Decorative loops stop (mark them `.a-loop`). A spinner that is the only sign of progress keeps turning, because a frozen spinner looks broken. Decorative effects (particles, confetti, parallax, tilt, marquee) are skipped.
- The state change itself still happens instantly: the menu still opens, the item is still removed, the number still updates. Test this.
`assets/animate.css` does all of this with one media query, and every helper in `animate.js` checks it.

### 12. Input type and keyboard
- Pointer effects (magnetic, spotlight, tilt, parallax, hover cards) need a mouse: gate them with `@media (hover: hover) and (pointer: fine)` or `Animate.finePointer()`.
- Every hover reveal also opens with `:focus-visible` or `:focus-within`.
- Gestures need a keyboard path: hold to confirm accepts holding Space or Enter; drag to reorder accepts Alt+Arrow; swipe actions also have a visible menu or button.
- Announce results that are not visible to screen readers (`aria-live="polite"`): "Copied", "Renamed to Q4 roadmap", "3 new messages".

## Making a product "feel alive" (without making it noisy)

1. Press: every button gets the same press scale (p01). That alone changes how an app feels.
2. Navigation: tab indicator that slides (n01), direction-aware page or step transitions (n02).
3. Lists: FLIP on add, remove, sort and filter (l10, l12, d03), undo that returns the item (l06).
4. Data: numbers that count instead of jumping (d01), charts that draw in once when first seen (d07, d08).
5. Feedback: skeleton to content without shift (s02), toasts that stack (s03), success states that confirm (p10).
6. One moment of delight, used rarely: theme reveal (r01) or particles on a like (p12) or confetti on a milestone (s05).
Pick one style for each kind of moment and reuse it everywhere. Consistency is what makes motion feel designed.

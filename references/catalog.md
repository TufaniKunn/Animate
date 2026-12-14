# Catalog index

104 patterns in 8 categories. ★ = from the two source videos.
Open `catalog-<category>.md` for the full spec and tested code. Live demos: `assets/gallery.html`.

## Press & tap - `catalog-press.md`

| id | pattern | what it does |
|---|---|---|
| p01 | Button press ★ | press: scale 1 -> 0.96 in 100 ms ease-out; release: back to 1 in 220 ms with a small spring overshoot |
| p02 | Magnetic button ★ | button leans toward the pointer inside its zone, max offset 10 px, 300 ms ease-out; desktop (fine pointer) only |
| p03 | Expanding icon button ★ | icon-only button reveals its label on hover and :focus-visible; grid column 0fr -> 1fr + label fade, 300 ms ease-out |
| p04 | Icon morphing (menu to close) ★ | three bars: outer bars translate to centre and rotate +45° / -45°, middle bar fades; 300 ms ease-out |
| p05 | Hold to confirm ★ | press and hold 1.2 s; a fill sweeps left to right (linear); releasing early reverses the fill at 4x speed and cancels |
| p06 | Ripple from the click point | circle grows from the exact pointer position to 2x the button size while fading out; 480 ms ease-out |
| p07 | Hover lift | card rises 2 px and its shadow deepens on hover; 220 ms ease-out; hover devices only |
| p08 | Arrow nudge | arrow inside a link moves 4 px right on hover and focus; 220 ms ease-out |
| p09 | Loading button (width stays fixed) | label lifts 4 px and fades (160 ms) while a spinner scales in (220 ms); label and spinner share one grid cell, so the width never changes |
| p10 | Success check draw | button turns green and a check mark draws itself (stroke-dashoffset 24 -> 0, 300 ms ease-out, 80 ms delay) |
| p11 | Toggle switch | thumb slides 22 px with a small spring (300 ms); track colour fades (220 ms) |
| p12 | Like with pop and burst | heart scales 1 -> 1.3 -> 1 with spring (300 ms), fills red, 8 particles burst and fade (300 ms), count rolls up |
| p13 | Copy to clipboard | 'Copy link' slides up and out while '✓ Copied' slides up into place (220 ms); both share one grid cell; reverts after 1.6 s |

## Navigation - `catalog-nav.md`

| id | pattern | what it does |
|---|---|---|
| n01 | Tab indicator ★ | one highlight slides from the old tab to the new one; position and width animate together, 300 ms ease-out |
| n02 | Slide direction ★ | going forward, the new step slides in from the right (24 px) while the old one leaves left; going back, the reverse; 300 ms ease-out |
| n03 | Hover highlight that follows | one shared highlight glides between nav items under the pointer (position + width, 220 ms); first entry appears in place without sliding |
| n04 | Underline draw | underline grows from the left on hover (scaleX 0 -> 1) and leaves to the right; 220 ms ease-out |
| n05 | Accordion | panel height opens with grid-template-rows 0fr -> 1fr (no measuring), chevron rotates 180°; 300 ms ease-out |
| n06 | Dropdown from its trigger | menu scales 0.96 -> 1 and fades from the corner touching the trigger (transform-origin top left); open 220 ms, close 160 ms |
| n07 | Tooltip with smart delay | first tooltip waits 300 ms, then fades and rises 4 px (160 ms); moving to a neighbour within 300 ms shows its tooltip instantly |
| n08 | Modal dialog | backdrop fades (220 ms); panel rises 8 px and scales 0.96 -> 1 (220 ms ease-out); closing is faster (160 ms ease-in) |
| n09 | Side drawer | panel slides in from the right edge (translateX 100% -> 0, 300 ms ease-out); closes in 220 ms ease-in |
| n10 | Bottom sheet, drag to dismiss | sheet rises from the bottom (300 ms ease-out) and follows the finger 1:1 when dragged down; release past 80 px dismisses (220 ms), otherwise it springs back |
| n11 | Sidebar collapse | sidebar width 180 -> 56 px (300 ms ease-out); labels fade out first (160 ms) so text never squashes |
| n12 | Header that compacts on scroll | after 8 px of scroll the title scales to 0.85 from its left edge and a hairline shadow fades in (220 ms ease-out); transforms only, no layout change |
| n13 | Reading progress bar | a 3 px bar at the top scales with scroll position (scaleX = progress), updated once per frame; no transition so it never lags |

## Numbers & data - `catalog-data.md`

| id | pattern | what it does |
|---|---|---|
| d01 | Number counter ★ | value counts from the current number to the new one (700 ms, ease-out cubic) with tabular figures, so digits never jiggle; a new value retargets mid-count |
| d02 | Progress steps ★ | on Next: current node fills with a check, the connector fills top to bottom (220 ms), then the next node lights up; one continuous motion |
| d03 | Animated sorting ★ | when rows change order, each row slides from its old position to its new one (FLIP, 300 ms ease-out) instead of the list snapping |
| d04 | Odometer digits | each digit is a vertical strip 0-9 that rolls to its new value (translateY, 480 ms ease-out); unchanged digits stay still |
| d05 | Progress bar | fill moves with transform scaleX (not width) to the new value, 480 ms ease-out; a new value retargets from the current fill |
| d06 | Progress ring | SVG circle stroke-dashoffset moves to the new value (480 ms ease-out) while the centre number counts with it |
| d07 | Line chart draw | the line draws itself left to right (pathLength 1, stroke-dashoffset 1 -> 0, 800 ms ease-in-out) when the chart appears |
| d08 | Bar chart grow | bars grow from the baseline (scaleY 0 -> 1, origin bottom) with a 40 ms stagger; 480 ms ease-out each |
| d09 | Value change flash | when a live value changes, its background flashes green (up) or red (down) and fades over 600 ms; an arrow shows the direction |
| d10 | Countdown digits | the outgoing number slides up and fades while the incoming one rises from below (220 ms ease-out); only the changed digits move |
| d11 | Live status pulse | a ring expands from the status dot (scale 1 -> 2.4) and fades, every 1.6 s; it stops with reduced motion |
| d12 | Delta badge | after a metric updates, its change badge slides in from 6 px left and fades in (220 ms ease-out, 120 ms after the number starts) |
| d13 | New row highlight | a new row opens its height (220 ms) and starts with a soft accent background that fades over 1.2 s |

## Lists & cards - `catalog-lists.md`

| id | pattern | what it does |
|---|---|---|
| l01 | Expanding card ★ | the card grows from where it is (height animates, 300 ms ease-out) and its new rows fade up with a 40 ms stagger; nothing else on the page jumps |
| l02 | Mouse spotlight ★ | a soft radial light (160 px) follows the pointer across the card via --mx/--my; it fades in on hover (220 ms); fine pointers only |
| l03 | Drag and drop reorder ★ | the dragged item follows the pointer; the other items slide out of the way while you drag (FLIP, 220 ms); on drop the item settles into its slot (220 ms ease-out) |
| l04 | Swipe actions ★ | drag a row left: it follows the finger and reveals the action behind it; past 35% of the width it completes (slides out 220 ms ease-in, row collapses), otherwise it springs back (300 ms) |
| l05 | Elastic overscroll ★ | pulling past the start or end of a list moves it with resistance (35% of the finger, max 64 px), then it springs back on release (480 ms spring) |
| l06 | Animated undo ★ | a deleted row collapses away (220 ms) and a toast offers Undo; Undo puts the row back in the same spot, opening its height (220 ms ease-out) |
| l07 | Selection stacking ★ | dragging one of several selected files gathers all of them into a single stack under the pointer (300 ms ease-out, 4 px offsets, count badge); dropping on a folder sinks the stack into it, elsewhere they fly back |
| l08 | Empty state transition ★ | when the last item is completed it collapses (200 ms), then the empty state rises 8 px and fades in (220 ms ease-out) |
| l09 | List enter stagger | new items fade in and rise 8 px, each 40 ms after the previous one; 300 ms ease-out each; at most ~8 items staggered |
| l10 | Remove with collapse | a removed item fades and its height closes (220 ms ease-in-out), so the items below slide up instead of jumping |
| l11 | Card tilt | card rotates up to 6° toward the pointer in 3D (perspective 600 px, 220 ms ease-out) and settles flat on leave; fine pointers only |
| l12 | Filter with FLIP | when a filter changes, remaining tiles glide to their new places (FLIP, 300 ms) and new ones fade/scale in from 0.92 |
| l13 | Move between columns | a card moved to another column glides there (FLIP across containers, 300 ms ease-out) while both columns reflow smoothly |

## Forms & input - `catalog-forms.md`

| id | pattern | what it does |
|---|---|---|
| f01 | Live input feedback ★ | each requirement ticks the moment it is met (icon pops 0.6 -> 1 with spring, 220 ms); a 4-segment strength bar fills segment by segment (scaleX, 220 ms ease-out) |
| f02 | Floating label | label sits inside the empty field and moves up and shrinks to 0.8 when the field is focused or filled (220 ms ease-out) |
| f03 | Error shake and message | on an invalid submit the field shakes horizontally (±4 px, 3 cycles, 300 ms) and the message opens below it (grid rows 0fr -> 1fr, 220 ms) |
| f04 | Valid check in the field | when the value becomes valid, a check scales in at the right edge of the field (0.5 -> 1 with spring, 220 ms); it fades out if the value becomes invalid |
| f05 | Show / hide password | the eye icon crossfades to the crossed eye with a quarter turn (220 ms ease-out) while the field switches type |
| f06 | Character counter | counter turns amber at 90% of the limit with a small pop (scale 1.15 -> 1, 220 ms) and red at the limit |
| f07 | One-time code input | each box pops (scale 1.06 -> 1, 160 ms) when filled and focus jumps to the next; when all six are filled they turn green one after another (40 ms stagger) |
| f08 | Autosave status | 'Saving…' with a pulsing dot appears while typing; 600 ms after the last key it crossfades to '✓ Saved' (220 ms); one fixed-width slot so nothing shifts |
| f09 | Search that expands | search field grows from 150 to 250 px when focused (300 ms ease-out) and shrinks back when empty and blurred |
| f10 | Slider value bubble | a bubble above the thumb shows the value and follows it; while dragging it grows (scale 1 -> 1.15, 160 ms) and settles on release |
| f11 | Stepper with direction | + makes the new number rise from below, − makes it drop from above (220 ms ease-out); the old number leaves the opposite way |
| f12 | Checkbox draw | box fills (160 ms) and the check mark draws itself (stroke-dashoffset 18 -> 0, 220 ms ease-out, 60 ms delay) |
| f13 | Drop zone and upload | dragging a file over the zone tints it and lifts the icon 4 px (160 ms); the upload bar fills (scaleX), then the row turns into '✓ Uploaded' (220 ms) |

## Feedback & status - `catalog-feedback.md`

| id | pattern | what it does |
|---|---|---|
| s01 | Particle feedback ★ | completing a task pops its checkbox (scale 1 -> 1.2 -> 1, spring) and sends a few particles outward that fade within 300 ms; the title gets a strike-through |
| s02 | Skeleton to content ★ | placeholders fade out while real content fades in, in the same place and same size (crossfade 300 ms); no layout shift |
| s03 | Toast stack | toasts rise 8 px and fade in (220 ms); older ones stay stacked above; each leaves after 4 s by collapsing (160 ms); hover pauses the timer; max 3 |
| s04 | Badge pop | a notification badge appears from scale 0 with a spring (300 ms); each new count pops 1 -> 1.3 -> 1 |
| s05 | Confetti for milestones | about 40 pieces burst up from the button, drift and fall with gravity, spin, and are gone within 1.4 s |
| s06 | Top loading bar | a thin bar creeps to 80% while waiting (2 s ease-out, never 'finishing' on its own); on completion it runs to 100% (220 ms) and fades (300 ms) |
| s07 | Typing indicator | three dots rise 3 px and brighten in turn (1.2 s loop, 160 ms offsets) |
| s08 | Skeleton shimmer | a soft highlight sweeps across placeholders every 1.4 s (background-position, linear); static grey with reduced motion |
| s09 | Inline banner | banner opens its height (grid rows 0fr -> 1fr, 300 ms) and its icon pops; dismiss closes it the same way (220 ms) |
| s10 | Optimistic update with rollback | the change shows instantly; if the server rejects it, the old value comes back with a small shake (±3 px, 240 ms) and an inline error fades in |
| s11 | Connection status pill | pill width animates between 'Online' and 'Reconnecting…' (FLIP of the width, 300 ms) while the label crossfades and the colour changes |
| s12 | Achievement pop | the badge springs in from scale 0.6 (300 ms spring) while a glow ring expands and fades behind it (480 ms) |
| s13 | Upload list item | a file row's progress fills (scaleX), then the bar fades and the size label is replaced by '✓ Done' (220 ms); the row never changes height |

## Theme, page & reveal - `catalog-reveal.md`

| id | pattern | what it does |
|---|---|---|
| r01 | Theme switch reveal ★ | the new theme spreads as a circle from the exact spot that was clicked (origin = toggle centre), clip-path circle 0 -> full, 480 ms ease-in-out |
| r02 | Sun to moon icon | the sun rotates -90° and shrinks out while the moon rotates in from 90° and scales up (300 ms ease-out), stacked in one cell |
| r03 | Scroll reveal | sections fade in and rise 8 px once, when 20% visible (IntersectionObserver, 300 ms ease-out); content is only hidden after the script has run |
| r04 | Headline words rise | each word of a headline rises from 100% below a clip line and fades in, 60 ms apart (480 ms ease-out per word) |
| r05 | Image blur-up | a tiny blurred preview shows instantly; when the full image loads it fades in over it (480 ms) and the blur layer is removed |
| r06 | View crossfade | switching views fades the old one out (160 ms) and the new one in while rising 8 px (220 ms ease-out), in the same place |
| r07 | Image zoom from thumbnail | the thumbnail grows into the large view from its own position (FLIP: translate + scale, 300 ms ease-out) over a fading backdrop; closing shrinks it back to the thumbnail |
| r08 | Logo marquee | a row of logos scrolls left forever (two copies, translateX 0 -> -50%, 20 s linear); hover pauses it; reduced motion shows a static row |
| r09 | Pointer parallax | three layers shift with the pointer by 4, 10 and 18 px (front moves most), 300 ms ease-out; flat on touch and reduced motion |
| r10 | Animated focus border | when the field is focused, a conic gradient border rotates around it (3 s linear loop) and fades in (220 ms) |
| r11 | Stats count up in view | when the stats block becomes visible, each number counts up from 0 (900 ms, ease-out cubic), once |
| r12 | Carousel with direction | slides move as one track (translateX by whole slides, 300 ms ease-out); the active dot stretches into a pill (width 8 -> 20 px) |
| r13 | Back to top | the button fades in and rises 8 px after 120 px of scrolling (220 ms); clicking scrolls smoothly to the top (instant with reduced motion) |

## Text & power tools - `catalog-power.md`

| id | pattern | what it does |
|---|---|---|
| t01 | Floating toolbar on selection ★ | when text is selected, a toolbar appears just above the selection's centre (anchor = selection bounds), scaling 0.96 -> 1 and fading in (160 ms); it hides when the selection collapses |
| t02 | Interruptible animation ★ | if someone changes their mind halfway, the motion reverses from where it is right now (CSS transitions retarget from the current state) instead of finishing first and then jumping |
| t03 | Context menu from the pointer | right-click opens the menu with its corner at the pointer (transform-origin = that corner), scale 0.96 -> 1 + fade, 160 ms; flips to stay inside the area |
| t04 | Command palette | the palette scales 0.98 -> 1 and fades in (220 ms); results reveal with a short stagger; the highlight slides between results as you arrow through (160 ms) |
| t05 | Popover with arrow | popover appears below its trigger growing from the arrow tip (origin top centre), scale 0.95 -> 1 + fade, 220 ms ease-out; closes in 160 ms |
| t06 | Avatar stack spread | overlapping avatars spread apart on hover (each shifts by its index x 14 px, 220 ms ease-out, 20 ms stagger) and close again on leave |
| t07 | Rotating placeholder | while the search is empty and unfocused, example queries rotate every 2.5 s: the old one slides up and fades, the new one rises in (300 ms); it stops on focus |
| t08 | Inline edit | clicking a title turns it into an input with the same font and size in the same place (no shift); the field outline fades in (160 ms); Enter saves with a brief green flash, Escape cancels |
| t09 | Tags add and remove | a new tag pops in (scale 0.8 -> 1 with spring, 220 ms); a removed tag shrinks and fades (160 ms) while the others slide into its place (FLIP) |
| t10 | Selectable chips | a selected chip grows a check mark from zero width (grid column 0fr -> 1fr, 220 ms) and fills; the width change is part of the motion |
| t11 | Keyboard key press | on-screen keys press down 2 px and lose their bottom edge (100 ms) while the real key is held, and spring back on release |
| t12 | Pull to refresh | pulling down at the top moves the list at half the finger's speed (max 70 px) while the arrow rotates with the pull; past 60 px release starts a spinner, the new item slides in, the list returns |
| t13 | Hover card preview | after a 400 ms hover the preview card grows from the link (origin top left, scale 0.96 -> 1 + fade, 220 ms); leaving starts a 150 ms grace period so the pointer can move into the card |

# Using the patterns in other stacks

The catalog code is plain HTML, CSS and JavaScript, so it drops into any web framework (React, Vue, Svelte, Angular, Astro, plain sites):
keep the CSS, and run the JS in the component's mount hook (`useEffect`, `onMounted`, `onMount`, `ngAfterViewInit`) with `root` set to the component's element.
The rules, tokens and durations are the same on every platform; only the API changes.

How checked: the React (Motion) names below were checked against the Motion docs (motion.dev) in December 2026.
The SwiftUI, Jetpack Compose and Flutter names are standard APIs but were **not** re-checked against current docs for this skill; confirm them for your SDK version.

## Concept map

| Concept | Web (this skill) | React + Motion | SwiftUI | Jetpack Compose | Flutter |
|---|---|---|---|---|---|
| Tokens | CSS variables in `animate.css` | a `transition` object exported from one file | `Animation` constants in an extension | `AnimationSpec` vals in one object | `Duration` / `Curve` constants |
| Press | `.a-press` / `:active` scale .96 | `whileTap={{ scale: 0.96 }}` | `.scaleEffect(pressed ? 0.96 : 1)` via a `ButtonStyle` | `Modifier.graphicsLayer { scaleX/scaleY }` from `animateFloatAsState` | `AnimatedScale` |
| Enter / exit | WAAPI keyframes; collapse for exit | `AnimatePresence` + `initial` / `animate` / `exit` (each child needs a `key`) | `.transition(...)` inside `withAnimation` | `AnimatedVisibility` | `AnimatedSwitcher` |
| Layout change (FLIP) | `Animate.flip` | `layout` prop | automatic inside `withAnimation` | `Modifier.animateItem()` in lazy lists, `animateContentSize()` | `AnimatedList`, `ImplicitlyAnimatedWidget`s |
| Shared element (tab indicator, image zoom) | measure + transform | `layoutId` | `matchedGeometryEffect` | `SharedTransitionLayout` | `Hero` |
| Height expand | `grid-template-rows 0fr→1fr` or `Animate.height` | `layout` or `animate={{ height: "auto" }}` | automatic with `withAnimation` | `animateContentSize()` | `AnimatedSize` |
| Spring | `--a-ease-spring` | `transition={{ type: "spring", bounce: 0.3, visualDuration: 0.3 }}` | `.spring(response:dampingFraction:)` / `.bouncy` | `spring(dampingRatio, stiffness)` | `SpringSimulation` / `Curves.easeOutBack` |
| Count up | `Animate.count` | `animate()` on a motion value + `useTransform` | `.contentTransition(.numericText())` | `animateIntAsState` | `TweenAnimationBuilder<int>` |
| Reduced motion | `prefers-reduced-motion` in `animate.css` | `<MotionConfig reducedMotion="user">` (turns off transform and layout animation, keeps opacity) or `useReducedMotion()` | `@Environment(\.accessibilityReduceMotion)` | read the system animator duration scale | `MediaQuery.disableAnimationsOf(context)` |
| Pointer-only effects | `(hover: hover) and (pointer: fine)` | same media query or `Animate.finePointer()` | `.onHover` (iPad pointer, macOS) | `Modifier.hoverable` | `MouseRegion` |

## React + Motion example (pattern n01, tab indicator)

```jsx
import { motion, MotionConfig } from "motion/react";

const ease = [0.22, 1, 0.36, 1];   // --a-ease-out

export function Tabs({ tabs, active, onChange }) {
  return (
    <MotionConfig reducedMotion="user">
      <div role="tablist" className="tabs">
        {tabs.map(t => (
          <button key={t} role="tab" aria-selected={t === active} onClick={() => onChange(t)} className="tab">
            {t === active && (
              <motion.span layoutId="tab-indicator" className="indicator"
                transition={{ duration: 0.22, ease }} />
            )}
            <span className="label">{t}</span>
          </button>
        ))}
      </div>
    </MotionConfig>
  );
}
```
`layoutId` moves one indicator between tabs, animating position and width together (the rule from the video), and it retargets if the user clicks again mid-move.
Keep the arrow-key handling from the catalog version.

## Rules that change per platform

- iOS and Android have their own system springs and navigation transitions. Use the platform's push / sheet / back animations for navigation and apply this skill to the content inside screens.
- Touch screens have no hover: every hover pattern needs a tap or focus equivalent, and pointer-only effects (magnetic, spotlight, tilt, parallax) are skipped.
- Haptics are part of motion on phones: a light impact on press-and-hold completion, success on confirm. Never haptics on scroll.

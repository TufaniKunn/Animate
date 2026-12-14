# Animate

**104 tested microinteractions that make a website or app feel alive.**
Same design, only motion changes.

Animate is a Claude skill: rules, tokens, a tiny helper library and 104 copy-paste motion patterns (HTML / CSS / JS) built from two "Microinteractions" videos (13 + 11 patterns, all included) and extended to 104.

## What's inside

| | |
|---|---|
| **104 patterns** | 8 categories × 13: press & buttons, navigation, numbers & data, lists & cards, forms & input, feedback & status, theme & reveal, text & power tools |
| **12 motion rules** | fast, ease out to enter and ease in to leave, transform/opacity only, origin-aware, interruptible, no layout shift, reduced motion, pointer-only effects |
| **Motion tokens** | one CSS file of durations, easing curves and distances, with reduced-motion handling built in |
| **Helper library** | `animate.js`, no dependencies: FLIP, height, collapse, count, stagger, hold, swipe, toast, sortable, magnetic, spotlight, tilt, circle reveal… |
| **Motion audit** | `motion_audit.py` finds `transition: all`, slow UI motion, layout-property animation, linear easing, removed focus outlines and missing reduced-motion handling |
| **Live gallery** | `assets/gallery.html`: all 104 demos in one offline page |

## Install

**Claude Code**
```bash
unzip animate.zip -d ~/.claude/skills/
```

**Claude.ai**: upload `animate.zip` under Settings → Capabilities → Skills (if your plan or organization allows it).

Then ask things like *"make this dashboard feel alive"*, *"add a tab indicator"* or *"audit the motion in ./src"*.

## Use without Claude

```html
<link rel="stylesheet" href="assets/animate.css">
<script src="assets/animate.js"></script>
```
Pick a pattern in `references/catalog.md`, copy its HTML, CSS and JS from `references/catalog-<category>.md`, and rename the demo classes to your own.

Audit a project:
```bash
python3 scripts/motion_audit.py ./src          # --strict fails on warnings, --json for tools
```

## Structure

```
animate/
├── SKILL.md                    rules, tokens, workflow
├── references/
│   ├── catalog.md              index of all 104 patterns
│   ├── catalog-<category>.md   spec, use / avoid / accessibility, tested code
│   ├── principles.md           rules in depth + the 24 video patterns
│   ├── tokens.md
│   └── frameworks.md           React (Motion), SwiftUI, Compose, Flutter mapping
├── assets/                     animate.css, animate.js, kit.css, gallery.html
└── scripts/
    ├── motion_audit.py  +  test_motion_audit.py
    └── gallery/                rebuild the gallery and replay every pattern in Chromium
```

## Tested

Every pattern ran in headless Chromium (Playwright) with a real mouse and keyboard:
**104/104 passed with normal motion and 104/104 with `prefers-reduced-motion: reduce`.** The tests fail on any console error or layout bug.

```bash
pip install playwright && playwright install chromium
cd scripts/gallery && python3 test_gallery.py ../../assets/gallery.html [--reduced]
```

Not tested: Safari, Firefox, real touch devices and screen readers. Check those in the browsers you support.

## License

MIT License

Copyright (c) 2026 Sahil Shaikh

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

#!/usr/bin/env python3
"""motion_audit.py - find common motion mistakes in CSS / HTML / JS / JSX / TS / Vue / Svelte files.

Usage:
  python3 motion_audit.py PATH [PATH ...] [--strict] [--json]

Levels:  error = breaks accessibility or is always wrong
         warn  = usually wrong, check it
         info  = worth a look
Exit code: 1 if any error (or any warn with --strict), else 0.
Silence one line with a comment containing:  motion-audit: ignore
"""
import argparse, json, os, re, sys

EXTS = {".css", ".scss", ".sass", ".less", ".html", ".htm", ".js", ".mjs", ".cjs", ".jsx", ".ts", ".tsx", ".vue", ".svelte"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", ".nuxt", "out", "coverage", "vendor"}
LAYOUT = r"(?:width|height|top|left|right|bottom|margin(?:-\w+)?|padding(?:-\w+)?|min-height|max-height|min-width|max-width)"
UI_MAX_MS = 500  # UI transitions longer than this feel slow (page-level or decorative motion can be longer)

def files(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
        else:
            for d, dirs, fs in os.walk(p):
                dirs[:] = [x for x in dirs if x not in SKIP_DIRS and not x.startswith(".")]
                for f in fs:
                    if os.path.splitext(f)[1].lower() in EXTS and not f.endswith(".min.js") and not f.endswith(".min.css"):
                        yield os.path.join(d, f)

def to_ms(num, unit):
    return float(num) * (1000 if unit == "s" else 1)

def line_of(text, idx):
    return text.count("\n", 0, idx) + 1

def split_top(s):
    """split on commas that are not inside parentheses"""
    out, depth, cur = [], 0, ""
    for ch in s:
        if ch == "(": depth += 1
        elif ch == ")": depth -= 1
        if ch == "," and depth == 0:
            out.append(cur); cur = ""
        else:
            cur += ch
    out.append(cur)
    return [x.strip() for x in out if x.strip()]

def audit_text(path, text):
    found = []
    lines = text.split("\n")
    def add(idx, level, rule, msg):
        ln = line_of(text, idx)
        if "motion-audit: ignore" in lines[ln - 1]:
            return
        found.append({"file": path, "line": ln, "level": level, "rule": rule, "msg": msg})

    # 1. transition: all
    for m in re.finditer(r"transition(?:-property)?\s*:\s*all\b", text):
        add(m.start(), "warn", "transition-all", "'transition: all' animates every property that changes (including layout and colours you did not mean). List the properties.")
    for m in re.finditer(r"""transition(?:Property)?\s*:\s*['"`]all\b""", text):
        add(m.start(), "warn", "transition-all", "transition 'all' in a style object. List the properties.")

    # 2/3/5. transition and animation declarations
    for m in re.finditer(r"(?<![\w-])(transition|animation)(-duration)?\s*:\s*([^;}\n]+)", text):
        kind, value = m.group(1), m.group(3)
        if "var(" in value and not re.search(r"\d(ms|s)\b", value):
            continue
        for part in split_top(value):
            times = re.findall(r"(?<![\w.-])(\d*\.?\d+)(ms|s)\b", part)
            if not times:
                continue
            dur = to_ms(*times[0])
            infinite = "infinite" in part
            if kind == "transition" and m.group(2) is None:
                prop = part.split()[0]
                if re.fullmatch(LAYOUT, prop):
                    add(m.start(), "warn", "layout-property", f"transition on '{prop}' re-runs layout every frame. Use transform / opacity, or grid-template-rows 0fr->1fr for height.")
            if not infinite and dur > UI_MAX_MS:
                add(m.start(), "warn", "slow", f"{int(dur)} ms {kind}. UI motion should be about 100-{UI_MAX_MS} ms; longer only for page-level or decorative motion.")
            if re.search(r"\blinear\b", part) and not infinite and kind == "transition":
                add(m.start(), "info", "linear-easing", "linear easing on a UI transition looks mechanical. Use an ease-out curve (e.g. cubic-bezier(.22,1,.36,1)).")

    # 3b. layout properties inside @keyframes
    for m in re.finditer(r"@keyframes\s+([\w-]+)\s*\{", text):
        depth, i = 1, m.end()
        while i < len(text) and depth:
            depth += {"{": 1, "}": -1}.get(text[i], 0); i += 1
        body = text[m.end():i]
        props = set(re.findall(r"(?<![\w-])(" + LAYOUT + r")\s*:", body))
        if props:
            add(m.start(), "warn", "layout-property", f"@keyframes {m.group(1)} animates {', '.join(sorted(props))}. Use transform / opacity where you can.")

    # 3c. WAAPI keyframes with layout properties
    for m in re.finditer(r"\.animate\(\s*\[", text):
        seg = text[m.end(): m.end() + 600].split("]")[0]
        props = set(re.findall(r"(?<![\w-])(width|height|top|left|right|bottom|margin\w*|padding\w*)\s*:", seg))
        if props:
            add(m.start(), "warn", "layout-property", f"element.animate() changes {', '.join(sorted(props))}. Fine for a one-off collapse; use transform for anything frequent or large.")
        dm = re.search(r"duration\s*:\s*(\d+)", text[m.end(): m.end() + 800].split(");")[0])
        if dm and int(dm.group(1)) > UI_MAX_MS and "iterations" not in text[m.end(): m.end() + 800].split(");")[0]:
            add(m.start(), "warn", "slow", f"{dm.group(1)} ms element.animate(). UI motion should be about 100-{UI_MAX_MS} ms.")

    # 6. scale from zero
    for m in re.finditer(r"scale\(\s*0(?:\.0+)?\s*\)", text):
        add(m.start(), "info", "scale-zero", "scale(0) entrances look like they pop from nowhere. Start from 0.8-0.96 with opacity 0.")

    # 7. focus outline removed with no :focus-visible replacement in this file
    if re.search(r"outline\s*:\s*(none|0)\b", text) and "focus-visible" not in text:
        m = re.search(r"outline\s*:\s*(none|0)\b", text)
        add(m.start(), "warn", "focus-outline", "outline removed and no :focus-visible style in this file. Keyboard users lose their place.")

    return found

def audit(paths):
    out, any_motion, any_reduced = [], [], False
    for f in files(paths):
        try:
            text = open(f, encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        out += audit_text(f, text)
        if re.search(r"prefers-reduced-motion|useReducedMotion|reducedMotion|accessibilityReduceMotion|disableAnimations", text):
            any_reduced = True
        if re.search(r"(?<![\w-])(transition|animation)\s*:|@keyframes|\.animate\(|<motion\.|gsap\.", text):
            any_motion.append(f)
    # 4. no reduced-motion handling anywhere
    if any_motion and not any_reduced:
        out.insert(0, {"file": any_motion[0], "line": 1, "level": "error", "rule": "no-reduced-motion",
                       "msg": f"{len(any_motion)} file(s) animate but nothing checks prefers-reduced-motion. Add the media query (see assets/animate.css)."})
    return out

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+"); ap.add_argument("--strict", action="store_true"); ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    missing = [p for p in a.paths if not os.path.exists(p)]
    if missing:
        print("not found: " + ", ".join(missing), file=sys.stderr); return 2
    res = audit(a.paths)
    if a.json:
        print(json.dumps(res, indent=1))
    else:
        for r in res:
            print(f"{r['file']}:{r['line']}: {r['level']:5} [{r['rule']}] {r['msg']}")
        n = {k: sum(1 for r in res if r["level"] == k) for k in ("error", "warn", "info")}
        print(f"\n{n['error']} error, {n['warn']} warn, {n['info']} info")
    bad = any(r["level"] == "error" for r in res) or (a.strict and any(r["level"] == "warn" for r in res))
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())

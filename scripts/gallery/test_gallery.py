"""Run every entry's steps in real Chromium with a real mouse and keyboard. Screenshot each demo.

usage: python3 test_gallery.py GALLERY.html [--only p01,n02] [--shots DIR] [--reduced]
Steps: click, rclick, hover, move, down, moveby, up, drag, dragto, key, type, keys, focus, wait, eval, expect.
("expect", js)            checked in both modes
("expect", js, "motion")  a mid-animation check, skipped with --reduced
("expect", js, "reduced") checked only with --reduced (e.g. a decorative loop is stopped)
An entry may set "shot": N to take its screenshot right after step N instead of at the end.
A demo fails on a failed expect, any console/page error, or an element with [hidden] that is still displayed."""
import sys, os, json, time
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_gallery as bg

def run(gallery, only=None, shots=None, reduced=False):
    E = bg.load()
    results, errors = [], []
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width": 1280, "height": 900}, reduced_motion="reduce" if reduced else "no-preference",
                            device_scale_factor=2 if shots else 1)
        pg = ctx.new_page()
        pg.on("console", lambda m: errors.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
        pg.on("pageerror", lambda e: errors.append(f"pageerror: {e}"))
        pg.goto("file://" + os.path.abspath(gallery))
        pg.wait_for_timeout(300)
        boot_errors = list(errors)
        for e in E:
            if only and e["id"] not in only:
                continue
            sid = "#s-" + e["id"]
            pg.locator(sid).scroll_into_view_if_needed()
            pg.wait_for_timeout(50)
            ok, note = True, ""
            n_err = len(errors)
            pos = [0, 0]
            pre_bad = pg.evaluate("root => [...root.querySelectorAll('[hidden]')].filter(e => getComputedStyle(e).display !== 'none').map(e => e.className || e.tagName)", pg.locator(sid).element_handle())
            if pre_bad:
                errors.append("hidden element displayed at start: " + ", ".join(pre_bad))
            try:
                shot_taken = False
                for si, st in enumerate(e.get("steps", [])):
                    if shots and e.get("shot") == si - 1:  # "shot": N = photograph right after step N, the moment that shows the pattern best
                        pg.locator(sid).screenshot(path=os.path.join(shots, e["id"] + ".png")); shot_taken = True
                    kind = st[0]
                    loc = (lambda sel: pg.locator(sid + " " + sel).first)
                    if kind == "click": loc(st[1]).click()
                    elif kind == "rclick": loc(st[1]).click(button="right")
                    elif kind == "hover": loc(st[1]).hover()
                    elif kind == "move":
                        bb = loc(st[1]).bounding_box(); pos[:] = [bb["x"] + bb["width"] * st[2], bb["y"] + bb["height"] * st[3]]; pg.mouse.move(*pos, steps=8)
                    elif kind == "down":
                        bb = loc(st[1]).bounding_box(); pos[:] = [bb["x"] + bb["width"] / 2, bb["y"] + bb["height"] / 2]; pg.mouse.move(*pos); pg.mouse.down()
                    elif kind == "moveby":
                        pos[:] = [pos[0] + st[1], pos[1] + st[2]]; pg.mouse.move(*pos, steps=10)
                    elif kind == "up": pg.mouse.up()
                    elif kind == "drag":
                        bb = loc(st[1]).bounding_box(); x, y = bb["x"] + bb["width"] / 2, bb["y"] + bb["height"] / 2
                        pg.mouse.move(x, y); pg.mouse.down()
                        for i in range(1, 16): pg.mouse.move(x + st[2] * i / 15, y + st[3] * i / 15); pg.wait_for_timeout(16)
                        if len(st) > 4 and st[4] == "hold": continue
                        pg.mouse.up()
                    elif kind == "dragto":
                        a = loc(st[1]).bounding_box(); t = loc(st[2]).bounding_box()
                        x, y = a["x"] + a["width"] / 2, a["y"] + a["height"] / 2; tx, ty = t["x"] + t["width"] / 2, t["y"] + t["height"] / 2
                        pg.mouse.move(x, y); pg.mouse.down()
                        for i in range(1, 21): pg.mouse.move(x + (tx - x) * i / 20, y + (ty - y) * i / 20); pg.wait_for_timeout(16)
                        pg.wait_for_timeout(120); pg.mouse.up()
                    elif kind == "key": pg.keyboard.press(st[1])
                    elif kind == "type": loc(st[1]).click(); pg.keyboard.type(st[2], delay=15)
                    elif kind == "keys": pg.keyboard.type(st[1], delay=15)
                    elif kind == "focus": loc(st[1]).focus()
                    elif kind == "wait": pg.wait_for_timeout(st[1])
                    elif kind == "eval": pg.evaluate("root => {" + st[1] + "}", pg.locator(sid).element_handle())
                    elif kind == "expect":
                        # ("expect", js, "motion") checks a mid-animation state; with reduced motion there is none, so skip it
                        if reduced and len(st) > 2 and st[2] == "motion":
                            continue
                        # ("expect", js, "reduced") checks the reduced-motion state (for example a loop is stopped)
                        if not reduced and len(st) > 2 and st[2] == "reduced":
                            continue
                        v = pg.evaluate("root => { return (" + st[1] + "); }", pg.locator(sid).element_handle())
                        if not v:
                            ok, note = False, (note + " ; " if note else "") + f"expect#{si} failed: " + st[1][:110]
                            if not reduced:
                                break
                    else:
                        raise ValueError("unknown step " + kind)
                pg.mouse.up()
                if ok:
                    bad = pg.evaluate("root => [...root.querySelectorAll('[hidden]')].filter(e => getComputedStyle(e).display !== 'none').map(e => e.className || e.tagName)", pg.locator(sid).element_handle())
                    if bad:
                        ok, note = False, "hidden element still displayed: " + ", ".join(bad)[:100]
            except Exception as ex:
                ok, note = False, "exception: " + str(ex).splitlines()[0][:140]
            if len(errors) > n_err:
                ok, note = False, (note + " | " if note else "") + errors[-1][:140]
            if shots and ok and not shot_taken:
                pg.locator(sid).screenshot(path=os.path.join(shots, e["id"] + ".png"))  # the demo stage, after its steps ran
            results.append((e["id"], e["name"], ok, note))
        b.close()
    return E, results, boot_errors

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("gallery"); ap.add_argument("--only"); ap.add_argument("--shots"); ap.add_argument("--reduced", action="store_true")
    a = ap.parse_args()
    if a.shots: os.makedirs(a.shots, exist_ok=True)
    E, R, boot = run(a.gallery, a.only.split(",") if a.only else None, a.shots, a.reduced)
    for i, n, ok, note in R:
        print(f"{'PASS' if ok else 'FAIL'}  {i:4} {n:42} {note}")
    print("boot errors:", boot or "none")
    print(f"{sum(1 for r in R if r[2])}/{len(R)} passed ({'reduced motion' if a.reduced else 'normal motion'})")
    sys.exit(0 if all(r[2] for r in R) and not boot else 1)

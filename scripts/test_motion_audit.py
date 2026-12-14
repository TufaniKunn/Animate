"""Self-check for motion_audit.py:  python3 test_motion_audit.py"""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import motion_audit as ma

def rules(files):
    d = tempfile.mkdtemp()
    for name, body in files.items():
        open(os.path.join(d, name), "w").write(body)
    return [(r["rule"], r["level"]) for r in ma.audit([d])]

BAD = """
.a { transition: all .3s ease; }
.b { transition: height 200ms ease-out, opacity 200ms; }
.c { transition: transform 900ms cubic-bezier(.2,1,.3,1); }
.d { transition: opacity 200ms linear; }
.e { animation: spin 1s linear infinite; }
@keyframes grow { from { width: 0 } to { width: 100px } }
.f { transform: scale(0); }
.g:focus { outline: none; }
"""
GOOD = """
.a { transition: transform 160ms cubic-bezier(.22,1,.36,1), opacity 160ms; }
.b { transition: transform var(--a-dur-3) var(--a-ease-out); }
.e { animation: spin 1s linear infinite; }
@keyframes rise { from { transform: translateY(8px); opacity: 0 } }
.g:focus-visible { outline: 2px solid; }
.g:focus:not(:focus-visible) { outline: none; }
@media (prefers-reduced-motion: reduce) { * { transition-duration: 1ms !important; } }
"""
r = rules({"bad.css": BAD})
for want in [("no-reduced-motion", "error"), ("transition-all", "warn"), ("layout-property", "warn"), ("slow", "warn"),
             ("linear-easing", "info"), ("scale-zero", "info"), ("focus-outline", "warn")]:
    assert want in r, (want, r)
assert sum(1 for x in r if x[0] == "layout-property") == 2, r       # transition height + keyframes width
assert sum(1 for x in r if x[0] == "linear-easing") == 1, r         # infinite linear spinner is fine
assert rules({"good.css": GOOD}) == [], rules({"good.css": GOOD})

JS = """el.animate([{ height: '0px' }, { height: '40px' }], { duration: 900 });
el.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 2000, iterations: Infinity });
const s = { transition: 'all 0.2s' };
el.animate([{ height: '0px' }], { duration: 200 }); // motion-audit: ignore
if (matchMedia('(prefers-reduced-motion: reduce)').matches) {}
"""
r = rules({"a.js": JS})
assert r.count(("layout-property", "warn")) == 1 and r.count(("slow", "warn")) == 1 and ("transition-all", "warn") in r, r
assert ("no-reduced-motion", "error") not in r, r

# exit codes
d = tempfile.mkdtemp(); open(os.path.join(d, "x.css"), "w").write(GOOD)
assert ma.main([d]) == 0
open(os.path.join(d, "y.css"), "w").write(".a{transition: all .2s}")
assert ma.main([d]) == 0 and ma.main([d, "--strict"]) == 1
assert ma.main([os.path.join(d, "nope")]) == 2
print("motion_audit self-check: all passed")

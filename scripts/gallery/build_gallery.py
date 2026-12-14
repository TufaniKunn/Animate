"""Assemble gallery.html from lib/ + catalog/*.py. One file, no network."""
import importlib.util, glob, os, html, json, sys
HERE = os.path.dirname(os.path.abspath(__file__))
# lib/ next to this file while developing; inside the skill the same files live in ../../assets
LIB = os.path.join(HERE, "lib") if os.path.isdir(os.path.join(HERE, "lib")) else os.path.join(HERE, "..", "..", "assets")
CATS = [("press", "Press & tap"), ("nav", "Navigation"), ("data", "Numbers & data"), ("lists", "Lists & cards"),
        ("forms", "Forms & input"), ("feedback", "Feedback & status"), ("reveal", "Theme, page & reveal"), ("power", "Text & power tools")]

def load():
    out = []
    for key, title in CATS:
        p = os.path.join(HERE, "catalog", key + ".py")
        if not os.path.isfile(p):
            continue
        spec = importlib.util.spec_from_file_location(key, p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        for e in m.ENTRIES:
            e["cat"] = key; e["cat_title"] = title
            out.append(e)
    ids = [e["id"] for e in out]
    assert len(ids) == len(set(ids)), "duplicate ids"
    return out

def build(out_path):
    E = load()
    rd = lambda f: open(os.path.join(LIB, f), encoding="utf-8").read()
    css = "\n".join(e.get("css", "") for e in E)
    sections, nav = [], []
    for key, title in CATS:
        items = [e for e in E if e["cat"] == key]
        if not items:
            continue
        nav.append(f'<a href="#cat-{key}">{html.escape(title)} <span>{len(items)}</span></a>')
        cards = []
        for e in items:
            star = '<span class="src">from the videos</span>' if e.get("src") else ""
            cards.append(f'''<article class="demo" data-id="{e["id"]}" id="{e["id"]}">
<header><span class="num">{e["id"].upper()}</span><h3>{html.escape(e["name"])}</h3>{star}</header>
<div class="stage {e["id"]}" id="s-{e["id"]}">{e["html"]}</div>
<p class="spec">{html.escape(e["spec"])}</p></article>''')
        sections.append(f'<section id="cat-{key}"><h2>{html.escape(title)}</h2><div class="grid">{"".join(cards)}</div></section>')
    inits = "\n".join(f'try{{(function(root){{{e.get("js","")}\n}})(document.getElementById("s-{e["id"]}"));}}catch(err){{console.error("init {e["id"]}",err)}}' for e in E)
    page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Animate gallery</title><style>{rd("animate.css")}
{rd("kit.css")}
body{{margin:0;background:#F5F3EF;color:#16181C;font:15px/1.5 Inter,"Segoe UI",system-ui,sans-serif}}
.top{{padding:40px 32px 12px;max-width:1240px;margin:auto}} .top h1{{font-size:40px;margin:0 0 6px;letter-spacing:-.02em}}
.top p{{margin:0;color:#555}} .nav{{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}}
.nav a{{color:#16181C;text-decoration:none;background:#fff;border:1px solid #E2DED6;border-radius:999px;padding:6px 12px;font-size:13px}}
.nav a span{{color:#888}} section{{max-width:1240px;margin:auto;padding:12px 32px 28px}} section h2{{font-size:22px;margin:18px 0 12px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(360px,1fr));gap:16px}}
.demo{{background:#fff;border:1px solid #E2DED6;border-radius:18px;padding:12px}} .demo header{{display:flex;align-items:baseline;gap:8px;margin:2px 4px 10px}}
.demo h3{{margin:0;font-size:15px}} .num{{font:600 11px ui-monospace,Menlo,monospace;color:#888}}
.src{{margin-left:auto;font-size:11px;background:#ECFCCB;color:#3F6212;border-radius:999px;padding:2px 8px}}
.spec{{font:12px/1.45 ui-monospace,Menlo,monospace;color:#555;margin:10px 4px 2px}}
{css}</style></head><body>
<div class="top"><h1>Animate</h1><p>{len(E)} microinteractions. Same design; only motion changes. Every demo is live: click, hover, drag, type.</p>
<div class="nav">{"".join(nav)}</div></div>
{"".join(sections)}
<script>{rd("animate.js")}</script>
<script>
window.T={{m(el){{const t=getComputedStyle(el).transform;if(!t||t==='none')return new DOMMatrix();return new DOMMatrix(t)}},
sx(el){{return this.m(el).a}},sy(el){{return this.m(el).d}},tx(el){{return this.m(el).e}},ty(el){{return this.m(el).f}},op(el){{return parseFloat(getComputedStyle(el).opacity)}},
running(el){{return el.getAnimations({{subtree:true}}).some(a=>a.playState==='running')}}}};
{inits}
</script></body></html>'''
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    open(out_path, "w", encoding="utf-8").write(page)
    return E

if __name__ == "__main__":
    E = build(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.getcwd(), "gallery.html"))
    print("built", len(E), "entries")

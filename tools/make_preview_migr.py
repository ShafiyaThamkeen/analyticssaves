"""Render the Migration page draft in the same hlbhamt.com style as the Implementation preview."""
import re, sys
HERE = __import__("os").path.dirname(__import__("os").path.abspath(__file__))
sys.path.insert(0, HERE)
src = open(HERE + "/make_preview.py").read()
helpers = src[:src.index('hero = S["Hero"]')]
css_src = re.search(r'css = """(.*?)"""', src, re.S).group(1).replace("\\\\2212", "\u2212")
import migr, proven_all
proven_all.apply_to(migr.MIGRATION, "migration")
ns = {}
exec(helpers.replace("P = impl.IMPLEMENTATION", "P = migr.MIGRATION").replace("import impl", "import impl, migr"), ns)
F, B, hl, head, e, ICON = ns["F"], ns["B"], ns["hl"], ns["head"], ns["e"], ns["ICON"]
P = migr.MIGRATION
S = {s["h"].split(". ", 1)[1]: s for s in P["sections"]}
I = lambda k: f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{ICON[k]}</svg>'
ICON.update({
 "db": '<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5"/><path d="M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
 "swap": '<path d="M4 8h14l-3-3M20 16H6l3 3"/>',
 "map": '<path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>',
 "broom": '<path d="M14 3 9 12"/><path d="M5 13h8l2 8H3z"/>',
 "sheet": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M4 9h16M4 15h16M10 3v18"/>',
})

hero = S["Hero"]; hf = F(hero); side = F(hero, 1); side_items = B(hero, "table")[2]
btn = [b.replace(" (primary)", "").replace(" (secondary)", "") for b in hf["Buttons"].split(" · ")]
why = S["Why SugarAI"]; why_stats = B(why, "table")[2]
chg = S["What changes when you move"]; chgs = B(chg, "table")[2]
sysm = S["Systems we migrate from"]; syss = B(sysm, "table")[2]
proc = S["Our migration process"]; steps = B(proc, "table")[2]
js = S["Jump Start technology"]; jss = B(js, "items")[1]
tg = S["What it takes along"]; tgs = B(tg, "table")[2]
inc = S["What's included"]; incs = B(inc, "table")[2]
pit = S["Pitfalls we avoid"]; pits = B(pit, "table")[2]
ai = S["Migrating for AI"]; ais = B(ai, "items")[1]
prov = S["Proven"]; stats = B(prov, "table")[2]
rel = S["Related services"]; rels = B(rel, "table")[2]
faq = S["FAQ"]; qas = B(faq, "faq")[1]
ctas = [s for s in P["sections"] if s["h"].endswith("CTA")]

css_extra = r'''
.stat4 small{display:block;margin-top:10px;font-size:12.5px;line-height:1.45;opacity:.85}

.cmp{margin-top:30px;border-radius:20px;overflow:hidden;border:1px solid rgba(255,255,255,.25)}
.cmp .row{display:grid;grid-template-columns:minmax(0,1fr) 44px minmax(0,1fr);align-items:center}
.cmp .row+.row{border-top:1px solid rgba(255,255,255,.18)}
.cmp .hd{background:rgba(0,0,0,.18);font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.06em}
.cmp .hd div{padding:12px 20px}
.cmp .old{padding:16px 20px;color:#c9dbe2}
.cmp .new{padding:16px 20px;background:rgba(255,255,255,.95);color:var(--ink);font-weight:700;height:100%;display:flex;align-items:center}
.cmp .hd .new{background:var(--y);color:var(--deep)}
.cmp .ar{display:grid;place-items:center;color:var(--y)}
.sysg{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px;margin-top:30px}
.sy{border:1px solid var(--line);border-radius:16px;padding:20px;background:#fff}
.sy .ci{display:grid;place-items:center;width:40px;height:40px;border-radius:10px;background:var(--teal);color:#fff;margin-bottom:12px}
.sy h3{font-size:16px;line-height:1.3}
.sy p{margin-top:8px;font-size:13px;color:var(--mute)}
.mflow{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:12px;margin-top:36px;counter-reset:s}
.mstep{background:#fff;color:var(--ink);border-radius:16px;padding:18px;display:flex;flex-direction:column;gap:10px;position:relative}
.mstep:not(:last-child)::after{content:"";position:absolute;right:-12px;top:34px;width:12px;height:3px;background:var(--y)}
.mstep .nm{display:flex;align-items:center;gap:10px}
.mstep .nm span{display:grid;place-items:center;flex:none;width:32px;height:32px;border-radius:9px;background:var(--y);color:var(--deep);font-weight:700;font-size:13px}
.mstep h3{font-size:15px;line-height:1.25}
.mstep p{font-size:13px;color:var(--mute)}
.mstep .rl{border-top:1px solid var(--line);padding-top:8px;font-size:12.5px}
.mstep .rl b{display:block;font-size:11px;color:var(--teal);text-transform:uppercase;letter-spacing:.05em}
.mstep .dl{margin-top:auto;background:#fff7dc;border:1px solid #f3d27a;border-radius:10px;padding:8px 10px;font-size:12.5px;font-weight:700}
.tgw{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;margin-top:30px}
.tgc{border-radius:20px;padding:24px}
.tgc.k{background:#e8f5ee;border:1px solid #bfe3cf}.tgc.l{background:#fdf0f0;border:1px solid #f2c9c9}
.tgc h3{font-size:18px;margin-bottom:12px}
.tgc ul{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.tgc li{display:flex;gap:10px;align-items:center;font-size:15px}
.tgc li i{display:grid;place-items:center;flex:none;width:24px;height:24px;border-radius:50%;font-style:normal;font-size:13px;font-weight:700}
.tgc.k li i{background:#2f855a;color:#fff}.tgc.l li i{background:#c53030;color:#fff}
.aip2{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:30px}
.aip2 div{border-top:3px solid var(--y);padding-top:14px}
.aip2 .ci{display:grid;place-items:center;width:40px;height:40px;border-radius:10px;background:var(--y);color:var(--deep);margin-bottom:10px}
.aip2 b{display:block;font-size:16px}.aip2 p{font-size:14px;color:#dfe9ed;margin-top:6px}
@media(max-width:1000px){.mflow{grid-template-columns:repeat(3,minmax(0,1fr))}.mstep::after{display:none}.sysg{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:900px){.aip2{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:640px){.mflow,.tgw,.aip2,.sysg{grid-template-columns:minmax(0,1fr)}.cmp .row{grid-template-columns:minmax(0,1fr)}.cmp .ar{display:none}.cmp .hd .old{display:none}.cmp .hd .new{display:none}.cmp .hd{display:none}.cmp .old{padding-bottom:4px;font-size:14px}.cmp .new{padding-top:8px}}
'''
css = css_src.replace("/* VOICE work: preview of an hlbhamt.com SugarAI service page, AI-led", "/* VOICE work: preview of the hlbhamt.com SugarAI Migration service page") + css_extra

H = ['<title>SugarAI Migration Preview</title><meta name="claude:viewport-fit-sides" content="cover">', f"<style>{css}</style>",
     '<div class="draft"><b>Draft for review.</b> SugarAI Migration service page for hlbhamt.com. Not live.</div>',
     '<div class="nav"><div class="logo"><i>HLB</i>HAMT</div><div class="menu"><span>About</span><span>Services</span><span>Industries</span><span>Careers</span><span>Contact</span><span>Insights</span></div></div>']

H.append(f"""<section class="band hero"><div class="in"><div><span class="pillt">{e(hf["Eyebrow"])}</span><h1>{hl(hf["H1"],"to SugarAI")}</h1>
<p class="lead">{e(hf["Intro paragraph"])}</p><div class="btns"><a class="b1" href="#end">{e(btn[0])}</a><a class="b2" href="#end">{e(btn[1])}</a></div></div>
<div class="side"><h3>{e(side["Heading"])}</h3><p>{e(side["Sub-line"])}</p>{"".join(
 f'<div class="pt"><span class="ic">{I(k)}</span><div><b>{e(a)}</b><span>{e(b)}</span></div></div>' for k,(a,b) in zip(["db","bolt","spark"], side_items))}</div></div></section>""")

H.append('<nav class="anchors" aria-label="On this page">' + "".join(f'<a href="#{i}">{t}</a>' for i, t in [
    ("why","Why move"),("changes","What changes"),("systems","Systems"),("process","Our process"),("jumpstart","Jump Start"),("scope","What's included"),
    ("ai","AI-ready"),("results","Results"),("faq","FAQ")]) + "</nav>")

H.append(f"""<section class="band char dk" id="why"><div class="in">{head(why,"an AI CRM")}<div class="stats3">{"".join(
 f'<div><b>{e(f)}</b><strong>{e(l)}</strong><span>{e(d)}</span></div>' for f,l,d in why_stats)}</div></div></section>""")

H.append(f"""<section class="band deg dk" id="changes"><div class="in">{head(chg,"move to SugarAI")}<div class="cmp">
<div class="row hd"><div class="old">Your current CRM</div><div></div><div class="new">SugarAI</div></div>{"".join(
 f'<div class="row"><div class="old">{e(a)}</div><div class="ar">{I("arrow")}</div><div class="new">{e(b)}</div></div>' for a,b in chgs)}</div></div></section>""")

H.append(f"""<section class="band" id="systems"><div class="in">{head(sysm,"you use today")}<div class="sysg">{"".join(
 f'<div class="sy"><span class="ci">{I(k)}</span><h3>{e(a)}</h3><p>{e(b)}</p></div>' for k,(a,b) in zip(["db","db","db","db","sheet"], syss))}</div></div></section>""")

H.append(f"""<section class="band proc dk" id="process"><div class="in">{head(proc,"migration process")}<div class="mflow">{"".join(
 f'<div class="mstep"><div class="nm"><span>{e(st.split('. ',1)[0])}</span><h3>{e(st.split('. ',1)[1])}</h3></div><p>{e(w)}</p><p class="rl"><b>Your team</b>{e(r)}</p><p class="dl">{e(d)}</p></div>'
 for st,w,r,d in steps)}</div></div></section>""")

H.append(f"""<section class="band" id="jumpstart"><div class="in">{head(js,"migration technology")}<div class="g3">{"".join(
 f'<div class="card"><span class="ci" style="display:grid;place-items:center;width:40px;height:40px;border-radius:10px;background:var(--teal);color:#fff;margin-bottom:12px">{I(k)}</span><h3>{e(a)}</h3><p>{e(b)}</p></div>' for k,(a,b) in zip(["db","bolt","spark"], jss))}</div></div></section>""")

tgf = F(tg)
H.append(f"""<section class="band pale"><div class="in"><p class="eb">{e(tgf["Eyebrow"])}</p><h2>{hl(tgf["H2"],"leave the rest behind")}</h2><p class="sub">{e(tgf["Intro"])}</p><div class="tgw">
<div class="tgc k"><h3>Bring forward</h3><ul>{"".join(f'<li><i>&#10003;</i>{e(a)}</li>' for a,b in tgs)}</ul></div>
<div class="tgc l"><h3>Leave behind</h3><ul>{"".join(f'<li><i>&#10005;</i>{e(b)}</li>' for a,b in tgs)}</ul></div></div></div></section>""")

H.append(f"""<section class="band" id="scope"><div class="in">{head(inc,"moving data")}<div class="g3">{"".join(
 f'<div class="card"><span class="n" style="display:grid;place-items:center;width:32px;height:32px;border-radius:8px;background:var(--teal);color:#fff;font-weight:700;font-size:14px;margin-bottom:12px">{e(n)}</span><h3>{e(h)}</h3><p>{e(c)}</p></div>' for n,h,c in incs)}</div></div></section>""")

pf = F(pit)
H.append(f"""<section class="band pale"><div class="in"><p class="eb">{e(pf["Eyebrow"])}</p><h2>{hl(pf["H2"],"how we avoid them")}</h2><div class="pit">{"".join(
 f'<div class="pr"><span class="x"><i>&#10005;</i>{e(a)}</span><span class="ar">{I("arrow")}</span><span class="ok"><i>&#10003;</i>{e(b)}</span></div>' for a,b in pits)}</div></div></section>""")

c1 = F(ctas[0])
H.append(f"""<section class="band"><div class="in ctabox t"><p class="eb">{e(c1["Eyebrow"])}</p><h2>{e(c1["H2"])}</h2><p>{e(c1["Body"])}</p><a class="yb" href="#end">{e(c1["Button"])}</a></div></section>""")

H.append(f"""<section class="band teal dk" id="ai"><div class="in">{head(ai,"works from day one")}<div class="aip2">{"".join(
 f'<div><span class="ci">{I(k)}</span><b>{e(h)}</b><p>{e(c)}</p></div>' for k,(h,c) in zip(["spark","user","trend","chat"], ais))}</div></div></section>""")

H.append(f"""<section class="band" id="results"><div class="in">{head(prov,"moving to SugarAI")}<div class="stat4">{"".join(
 f'<div style="background:var(--teal);color:#fff;border:0"><b>{e(f)}</b><span>{e(l)}</span><small>{e(c)}</small></div>' for f,l,c in stats)}</div></div></section>""")

H.append(f"""<section class="band pale" id="related"><div class="in"><p class="eb">Related services</p><h2>Explore more <span class="y">SugarAI services</span></h2>
<div class="lk" style="margin-top:28px">{"".join(f'<a class="lc" href="#related"><b>{e(a)}</b><span>{e(b)}</span><i>{I("arrow")}</i></a>' for a,b,c in rels)}</div></div></section>""")

c2 = F(ctas[1])
H.append(f"""<section class="band" id="end"><div class="in ctabox d"><p class="eb">{e(c2["Eyebrow"])}</p><h2>{e(c2["H2"])}</h2><p>{e(c2["Body"])}</p><a class="yb" href="#end">{e(c2["Button"])}</a></div></section>""")

H.append(f"""<section class="band" id="faq"><div class="in">{head(faq,"asked most.")}{"".join(
 f'<details{" open" if i==0 else ""}><summary>{e(q)}</summary><p>{e(a)}</p></details>' for i,(q,a) in enumerate(qas))}</div></section>""")

open(sys.argv[1], "w").write("\n".join(H))
print("ok")

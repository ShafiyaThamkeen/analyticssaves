"""Generic renderer: turns any service page dict into an hlbhamt.com-style HTML page.

Uses the same CSS as the Implementation and Migration previews, and picks a layout for each
block from its shape (stats, process steps, numbered cards, tagged cards, two-column tables, FAQ).
"""
import html, re, sys
HERE = __import__("os").path.dirname(__import__("os").path.abspath(__file__))
sys.path.insert(0, HERE)

src = open(HERE + "/make_preview.py").read()
CSS = re.search(r'css = """(.*?)"""', src, re.S).group(1).replace("\\\\2212", "−")
msrc = open(HERE + "/make_preview_migr.py").read()
CSS += re.search(r"css_extra = r'''(.*?)'''", msrc, re.S).group(1)
CSS += r'''
.tblw{margin-top:28px;overflow-x:auto}
.stat4 small{display:block;margin-top:10px;font-size:12.5px;line-height:1.45;opacity:.85}

.mf5{grid-template-columns:repeat(5,minmax(0,1fr))}
@media(max-width:1000px){.mf5{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:640px){.mf5{grid-template-columns:minmax(0,1fr)}}
.tbl{border-collapse:collapse;width:100%;font-size:15px;background:#fff;border-radius:14px;overflow:hidden}
.tbl th{background:var(--teal);color:#fff;text-align:left;font-size:13px;padding:12px 16px}
.tbl td{padding:14px 16px;border-bottom:1px solid var(--line);vertical-align:top}
.tbl td:first-child{font-weight:700;color:var(--ink)}
.tbl tr:last-child td{border-bottom:0}
.para{margin-top:16px;font-size:15px;color:var(--mute)}
.dk .para{color:#dfe7ea}
.qa2{display:grid;gap:12px;margin-top:28px}
.qa2 div{display:grid;grid-template-columns:minmax(0,1fr) 34px minmax(0,1.2fr);gap:14px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px 20px}
.qa2 b{font-size:15px}.qa2 span{font-size:14px;color:var(--mute)}.qa2 i{color:var(--teal)}
.tg3{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px;margin-top:30px}
.tgcard{border-radius:18px;padding:24px;background:#fff;border:1px solid var(--line);border-top:4px solid var(--y)}
.tgcard .tg{display:inline-block;font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;color:var(--teal);background:var(--pale);border-radius:99px;padding:4px 10px}
.tgcard h3{font-size:19px;margin-top:12px;line-height:1.3}
.tgcard p{font-size:14px;color:var(--mute);margin-top:8px}
@media(max-width:640px){.qa2 div{grid-template-columns:minmax(0,1fr)}.qa2 i{display:none}.tbl{font-size:14px}.tbl thead{display:none}.tbl tr{display:grid;padding:10px 0;border-bottom:1px solid var(--line)}.tbl td{border:0;padding:4px 16px}.tbl td::before{content:attr(data-l);display:block;font-size:11px;font-weight:700;text-transform:uppercase;color:var(--teal)}}
'''

ICON = {
 "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
 "chat": '<path d="M4 5h16v11H8l-4 4z"/><path d="M8 9h8M8 12h5"/>',
 "trend": '<path d="M4 17l6-6 4 4 6-7"/><path d="M15 8h5v5"/>',
 "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M5 19l2-2M17 7l2-2"/>',
 "check": '<path d="M5 12l5 5 9-10"/>',
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-8 8-8s8 3.6 8 8"/>',
 "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "doc": '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>',
}
CYCLE = ["spark", "user", "trend", "gear", "eye", "chat", "check", "bolt"]
e = lambda t: html.escape(str(t), quote=True)
I = lambda k: f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{ICON[k]}</svg>'


def hl(text, words=2):
    t = e(text)
    parts = t.rstrip(".").split(" ")
    if len(parts) <= words + 1:
        return t
    tail = " ".join(parts[-words:])
    head = " ".join(parts[:-words])
    end = "." if t.endswith(".") else ""
    return f'{head} <span class="y">{tail}</span>{end}'


def fields(blocks, n=0):
    fs = [b for b in blocks if b[0] == "fields"]
    return dict(fs[n][1]) if len(fs) > n else {}


def header(f, light=False):
    out = f'<p class="eb">{e(f.get("Eyebrow",""))}</p><h2>{hl(f.get("H2",""))}</h2>'
    if f.get("Intro"):
        out += f'<p class="sub">{e(f["Intro"])}</p>'
    return out


def render(page, title):
    secs = [(s["h"].split(". ", 1)[1], s["blocks"]) for s in page["sections"]]
    H = [f'<title>{e(title)}</title><meta name="claude:viewport-fit-sides" content="cover">', f"<style>{CSS}</style>",
         f'<div class="draft"><b>Draft for review.</b> {e(page["doc_title"].replace(" Sub-page",""))} page for hlbhamt.com. Not live.</div>',
         '<div class="nav"><div class="logo"><i>HLB</i>HAMT</div><div class="menu"><span>About</span><span>Services</span><span>Industries</span><span>Careers</span><span>Contact</span><span>Insights</span></div></div>']
    anchors, body, cta_n, alt = [], [], 0, 0
    for idx, (name, blocks) in enumerate(secs):
        sid = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
        if name == "Hero":
            f = fields(blocks); side = fields(blocks, 1)
            items = next(b for b in blocks if b[0] == "table")[2]
            btn = [x.replace(" (primary)", "").replace(" (secondary)", "") for x in f["Buttons"].split(" · ")]
            body.append(f'''<section class="band hero"><div class="in"><div><span class="pillt">{e(f["Eyebrow"])}</span><h1>{hl(f["H1"],3)}</h1>
<p class="lead">{e(f["Intro paragraph"])}</p><div class="btns"><a class="b1" href="#end">{e(btn[0])}</a><a class="b2" href="#end">{e(btn[1])}</a></div></div>
<div class="side"><h3>{e(side["Heading"])}</h3><p>{e(side["Sub-line"])}</p>{"".join(
 f'<div class="pt"><span class="ic">{I(k)}</span><div><b>{e(a)}</b><span>{e(c)}</span></div></div>' for k,(a,c) in zip(["spark","gear","check"], items))}</div></div></section>''')
            continue
        f = fields(blocks)
        if name == "CTA":
            cta_n += 1
            last = idx >= len(secs) - 3
            body.append(f'''<section class="band"{' id="end"' if last else ''}><div class="in ctabox {'d' if cta_n % 2 == 0 else 't'}"><p class="eb">{e(f["Eyebrow"])}</p><h2>{e(f["H2"])}</h2><p>{e(f["Body"])}</p><a class="yb" href="#end">{e(f["Button"])}</a></div></section>''')
            continue
        if name == "FAQ":
            qa = next(b for b in blocks if b[0] == "faq")[1]
            body.append(f'''<section class="band" id="faq"><div class="in">{header(f)}{"".join(f'<details{" open" if i==0 else ""}><summary>{e(q)}</summary><p>{e(a)}</p></details>' for i,(q,a) in enumerate(qa))}</div></section>''')
            anchors.append(("faq", "FAQ")); continue
        cls, inner = "", []
        for b in blocks:
            if b[0] == "table":
                hdr, rows = b[1], b[2]
                if hdr == ["Figure", "Label", "Description"]:
                    cls = "char dk"
                    inner.append(f'<div class="stats3">{"".join(f"<div><b>{e(a)}</b><strong>{e(l)}</strong><span>{e(d)}</span></div>" for a,l,d in rows)}</div>')
                elif hdr == ["Figure", "Label", "Context"]:
                    cls = "teal dk"
                    inner.append(f'<div class="stat4">{"".join(f"<div><b>{e(a)}</b><span>{e(l)}</span><small>{e(c)}</small></div>" for a,l,c in rows)}</div>')
                elif hdr == ["Figure", "Label"]:
                    cls = "teal dk"
                    inner.append(f'<div class="stat4">{"".join(f"<div><b>{e(a)}</b><span>{e(l)}</span></div>" for a,l in rows)}</div>')
                elif hdr[0] == "Step" and "Deliverable" in hdr:
                    cls = "proc dk"
                    role = "Your team's role" in hdr
                    cards = []
                    for r in rows:
                        st, wh = r[0], r[1]; rl = r[2] if role else ""; dl = r[-1]
                        cards.append(f'<div class="mstep"><div class="nm"><span>{e(st[:2])}</span><h3>{e(st[3:])}</h3></div><p>{e(wh)}</p>' + (f'<p class="rl"><b>Your team</b>{e(rl)}</p>' if role else "") + f'<p class="dl">{e(dl)}</p></div>')
                    cols = len(rows)
                    inner.append(f'<div class="mflow mf{cols}">{"".join(cards)}</div>')
                elif hdr == ["", "Heading", "Copy"]:
                    inner.append(f'<div class="g3">{"".join(f"<div class=card><span class=n style=\'display:grid;place-items:center;width:32px;height:32px;border-radius:8px;background:var(--teal);color:#fff;font-weight:700;font-size:14px;margin-bottom:12px\'>{e(n)}</span><h3>{e(h)}</h3><p>{e(c)}</p></div>" for n,h,c in rows)}</div>')
                elif hdr == ["Tag", "Heading", "Copy"]:
                    inner.append(f'<div class="tg3">{"".join(f"<div class=tgcard><span class=tg>{e(t)}</span><h3>{e(h)}</h3><p>{e(c)}</p></div>" for t,h,c in rows)}</div>')
                elif hdr == ["Card", "Copy", "Link to"]:
                    inner.append(f'<div class="lk" style="margin-top:28px">{"".join(f"<a class=lc href=#end><b>{e(a)}</b><span>{e(c)}</span><i>{I(chr(97)+chr(114)+chr(114)+chr(111)+chr(119))}</i></a>" for a,c,_ in rows)}</div>')
                elif hdr[0] in ("Pitfall",):
                    inner.append(f'<div class="pit">{"".join(f"<div class=pr><span class=x><i>&#10005;</i>{e(a)}</span><span class=ar>{I(chr(97)+chr(114)+chr(114)+chr(111)+chr(119))}</span><span class=ok><i>&#10003;</i>{e(c)}</span></div>" for a,c in rows)}</div>')
                elif len(hdr) == 2 and hdr[0] in ("Adoption measures",):
                    inner.append(f'<div class="tgw"><div class="tgc k"><h3>{e(hdr[0])}</h3><ul>{"".join(f"<li><i>&#10003;</i>{e(a)}</li>" for a,_ in rows)}</ul></div><div class="tgc k" style="background:#fff7dc;border-color:#f3d27a"><h3>{e(hdr[1])}</h3><ul>{"".join(f"<li><i style=background:var(--y);color:var(--deep)>&#9650;</i>{e(c)}</li>" for _,c in rows)}</ul></div></div>')
                elif len(hdr) == 2:
                    inner.append(f'<div class="qa2">{"".join(f"<div><b>{e(a)}</b><i>{I(chr(97)+chr(114)+chr(114)+chr(111)+chr(119))}</i><span>{e(c)}</span></div>" for a,c in rows)}</div>')
                else:
                    th = "".join(f"<th>{e(x)}</th>" for x in hdr)
                    tr = "".join("<tr>" + "".join(f'<td data-l="{e(hdr[j])}">{e(v)}</td>' for j, v in enumerate(r)) + "</tr>" for r in rows)
                    inner.append(f'<div class="tblw"><table class="tbl"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>')
            elif b[0] == "items":
                if name == "Benefits":
                    inner.append(f'<div class="advg">{"".join(f"<div class=av2><span class=ci>{I(CYCLE[i%len(CYCLE)])}</span><h3>{e(h)}</h3><p>{e(c)}</p></div>" for i,(h,c) in enumerate(b[1]))}</div>')
                else:
                    cls = cls or "deg dk"
                    inner.append(f'<div class="aip2">{"".join(f"<div><span class=ci>{I(CYCLE[i%len(CYCLE)])}</span><b>{e(h)}</b><p>{e(c)}</p></div>" for i,(h,c) in enumerate(b[1]))}</div>')
            elif b[0] == "para":
                inner.append(f'<p class="para">{e(b[1])}</p>')
        if not cls:
            alt += 1
            cls = "pale" if alt % 2 == 0 else ""
        body.append(f'<section class="band {cls}" id="{sid}"><div class="in">{header(f)}{"".join(inner)}</div></section>')
        if name not in ("Related services",) and len(anchors) < 8:
            anchors.append((sid, name.replace("Why SugarAI", "Why it matters")))
    nav = '<nav class="anchors" aria-label="On this page">' + "".join(f'<a href="#{i}">{e(t)}</a>' for i, t in anchors[:8]) + "</nav>"
    return "\n".join(H + body[:1] + [nav] + body[1:])


if __name__ == "__main__":
    import extras6d, proven_all
    out = sys.argv[1]
    for p in extras6d.apply():
        proven_all.apply_to(p, p['slug'])
        title = p["doc_title"].replace("SugarAI CRM - ", "SugarAI ").replace(" Sub-page", "")
        open(f"{out}/{p['slug']}.html", "w").write(render(p, title))
        print("wrote", p["slug"])

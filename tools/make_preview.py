"""Render the AI-first Implementation draft in the hlbhamt.com SugarAI page style."""
import html, json, sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(sys.argv[0])))
import impl, proven_all
proven_all.apply_to(impl.IMPLEMENTATION, "implementation")

P = impl.IMPLEMENTATION
S = {s["h"].split(". ", 1)[1]: s for s in P["sections"]}
e = lambda t: html.escape(str(t), quote=True)


def F(sec, n=0):
    fs = [b for b in sec["blocks"] if b[0] == "fields"]
    return dict(fs[n][1]) if len(fs) > n else {}


def B(sec, kind, n=0):
    found = [b for b in sec["blocks"] if b[0] == kind]
    return found[n] if len(found) > n else None


def hl(text, words):
    t, w = e(text), e(words)
    return t.replace(w, f'<span class="y">{w}</span>', 1) if w in t else t


ICON = {
 "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
 "chat": '<path d="M4 5h16v11H8l-4 4z"/><path d="M8 9h8M8 12h5"/>',
 "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
 "cal": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',
 "phone": '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
 "trend": '<path d="M4 17l6-6 4 4 6-7"/><path d="M15 8h5v5"/>',
 "doc": '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>',
 "search": '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>',
 "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M5 19l2-2M17 7l2-2"/>',
 "upload": '<path d="M12 16V4M7 9l5-5 5 5"/><path d="M4 20h16"/>',
 "check": '<path d="M5 12l5 5 9-10"/>',
 "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
 "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-8 8-8s8 3.6 8 8"/>',
 "tag": '<path d="M3 12V3h9l9 9-9 9z"/><circle cx="8" cy="8" r="1.5"/>',
 "cube": '<path d="M12 2l9 5v10l-9 5-9-5V7z"/><path d="M3 7l9 5 9-5M12 12v10"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
}
ico = lambda k: f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICON[k]}</svg>'


def head(sec, hi):
    f = F(sec)
    out = f'<p class="eb">{e(f.get("Eyebrow",""))}</p><h2>{hl(f.get("H2",""), hi)}</h2>'
    if f.get("Intro"):
        out += f'<p class="sub">{e(f["Intro"])}</p>'
    return out



hero = S["Hero"]; hf = F(hero); side = F(hero, 1); side_items = B(hero, "table")[2]
btn = [b.replace(" (primary)", "").replace(" (secondary)", "") for b in hf["Buttons"].split(" · ")]
why = S["Why SugarAI"]; why_stats = B(why, "table")[2]
proc = S["Our implementation methodologies"]; METHODS = impl.METHODS
inc = S["What's included"]; incs = B(inc, "table")[2]
ai = S["From 360° to 3.6°"]; stages = B(ai, "table")[2]
adv = S["SugarAI advantages"]; advs = B(adv, "items")[1]
rel = S["Related services"]; rel_svc = B(rel, "table", 0)[2]
ctas = [s for s in P["sections"] if s["h"].endswith("CTA")]
pit = S["Pitfalls we avoid"]; pits = B(pit, "table")[2]
prov = S["Proven"]; stats = B(prov, "table")[2]
faq = S["FAQ"]; qas = B(faq, "faq")[1]
css = """
/* VOICE work: preview of an hlbhamt.com SugarAI service page, AI-led
   IDEA the HLB HAMT SugarAI page template, with SugarAI's 360 to 36 to 3.6 focus as the thread through the AI sections
   PICTURE a focus radar on the teal band: 360 degrees of account dots narrowing to a 36 degree slice and one 3.6 degree action
   COLOUR white, ink #111827, HLB teal #005a77, deep teal #003d51, charcoal #3b3b3b, HLB yellow #fbba00
   TYPE Arial throughout, as the live site
   LAYOUT laptop: copy left with graphics or cards right; phone: stacked in reading order */
:root{color-scheme:light;--teal:#005a77;--deep:#003d51;--char:#3b3b3b;--y:#fbba00;--ink:#111827;--mute:#4b5563;--soft:#64748b;--line:#e2e8f0;--pale:#f4f8f9}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:#fff;color:var(--ink);font:16px/1.6 Arial,Helvetica,sans-serif;overflow-x:clip}
h1,h2,h3,p{margin:0}
.band{padding-block:clamp(48px,6vw,80px);padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}
.in{max-width:1040px;margin:0 auto}
.y{color:var(--y)}
.eb{font-size:13px;font-weight:700;color:var(--teal);margin:0 0 12px;text-transform:uppercase;letter-spacing:.03em}
h2{font-size:clamp(26px,3vw,34px);line-height:1.2;font-weight:700}
.sub{margin-top:16px;color:var(--mute);font-size:15px;max-width:58em}
.dk{color:#fff}.dk .eb{color:var(--y)}.dk .sub{color:#dfe7ea}
.draft{background:var(--y);color:#1a1a1a;font-size:14px;padding:8px max(5vw,16px)}
.nav{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:16px max(5vw,16px);background:var(--deep);color:#fff}
.logo{display:flex;align-items:center;gap:8px;font-weight:700;font-size:20px}
.logo i{display:inline-grid;place-items:center;width:38px;height:38px;border:3px solid #fff;border-radius:50%;font-style:normal;font-size:12px}
.menu{display:flex;gap:28px;font-size:14px}
svg.i{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.hero{background:linear-gradient(115deg,rgba(0,61,81,.97),rgba(0,90,119,.88)),repeating-linear-gradient(135deg,#0b6b8a 0 2px,transparent 2px 22px);color:#fff}
.hero .in{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,.95fr);gap:48px;align-items:center}
.pillt{display:inline-block;background:#fff;color:var(--ink);font-size:12px;font-weight:700;padding:6px 12px;border-radius:99px;text-transform:uppercase}
h1{font-size:clamp(32px,3.6vw,44px);line-height:1.15;font-weight:700;margin-top:18px}
.lead{margin-top:20px;color:#e8f0f3}
.btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:30px}
.b1,.b2,.yb{display:inline-flex;align-items:center;min-height:46px;padding:0 22px;border-radius:99px;font-size:14px;font-weight:700;text-decoration:none}
.b1,.yb{background:var(--y);color:#1a1a1a}.b2{background:var(--deep);color:#fff}
.yb{border-radius:6px;margin-top:22px}
.side{background:#fff;color:var(--ink);border-radius:20px;padding:28px;box-shadow:0 10px 30px rgba(0,0,0,.18)}
.side h3{font-size:22px;line-height:1.25}
.side>p{color:var(--mute);font-size:14px;margin-top:10px}
.pt{display:grid;grid-template-columns:40px minmax(0,1fr);gap:14px;margin-top:20px}
.ic{display:grid;place-items:center;width:40px;height:40px;border-radius:10px;background:var(--y);color:var(--deep)}
.pt b{display:block}.pt span{font-size:13px;color:var(--mute)}
.anchors{display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px 22px;max-width:1120px;width:calc(100% - 2*max(5vw,16px));margin:16px auto;padding:16px 26px;border:1px solid var(--line);border-radius:16px;font-size:14px;font-weight:700}
.anchors a{color:var(--teal);text-decoration:none}
.char{background:var(--char)}
.stats3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));margin-top:40px}
.stats3>div{padding:0 24px}.stats3>div:first-child{padding-left:0}.stats3>div+div{border-left:1px solid #5a5a5a}
.stats3 b{display:block;font-size:46px;line-height:1}
.stats3 strong{display:block;margin:10px 0 6px;font-size:17px}
.stats3 span{color:#b9c0c4;font-size:14px}
.teal{background:var(--teal)}
.how{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:40px;align-items:center;margin-top:36px}
.fig{position:relative;min-height:400px}
.fig>svg{position:absolute;inset:0;width:100%;height:100%}
.stage{display:grid;grid-template-columns:82px minmax(0,1fr);gap:16px;padding:18px 0;border-top:1px solid rgba(255,255,255,.22)}
.stage:first-child{border-top:0}
.stage .d{font-size:30px;font-weight:700;color:var(--y);line-height:1.1}
.stage b{display:block;font-size:17px}
.stage p{font-size:14px;color:#dfe9ed;margin-top:4px}
.g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:32px}
.fc{border:1px solid var(--line);border-radius:20px;padding:24px;background:#fff;display:flex;flex-direction:column;gap:10px}
.fc .top{display:flex;justify-content:space-between;align-items:center;gap:12px}
.fc .tag{font-size:13px;font-weight:700;color:var(--teal);text-transform:uppercase;letter-spacing:.04em}
.fc .ci{display:grid;place-items:center;flex:none;width:40px;height:40px;border-radius:10px;background:var(--teal);color:#fff}
.fc h3{font-size:19px;line-height:1.25}
.fc p{font-size:14px;color:var(--mute)}
.pale{background:var(--pale)}
.sigs{margin-top:30px;display:grid;gap:12px}
.sig{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.4fr) minmax(0,1.1fr);gap:20px;align-items:center;background:#fff;border:1px solid var(--line);border-left:4px solid var(--y);border-radius:14px;padding:18px 22px}
.sig b{font-size:16px}
.sig .ex{font-size:14px;color:var(--mute)}
.sig .act{display:flex;gap:10px;align-items:flex-start;font-size:14px;font-weight:700;color:var(--teal)}
.sig .act svg{flex:none;margin-top:1px}
.cubewrap{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr);gap:40px;align-items:center}
.chat{background:#fff;border:1px solid var(--line);border-radius:20px;box-shadow:0 10px 30px rgba(15,23,42,.08);overflow:hidden}
.chat .bar{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:12px 18px;background:var(--deep);color:#fff;font-weight:700;font-size:14px}
.chat .bar span{display:flex;align-items:center;gap:8px}
.chat .bar em{font-style:normal;font-size:11px;background:var(--y);color:#1a1a1a;padding:3px 8px;border-radius:99px}
.msgs{display:grid;gap:12px;padding:18px}
.q{justify-self:end;max-width:85%;background:var(--teal);color:#fff;border-radius:14px 14px 4px 14px;padding:10px 14px;font-size:14px}
.a{justify-self:start;max-width:92%;display:grid;grid-template-columns:30px minmax(0,1fr);gap:10px;font-size:14px;color:var(--ink)}
.a .av{display:grid;place-items:center;width:30px;height:30px;border-radius:8px;background:var(--y);color:var(--deep)}
.a .av svg{width:18px;height:18px}
.a p{background:var(--pale);border-radius:14px 14px 14px 4px;padding:10px 14px}
.ctabox{border-radius:20px;padding:clamp(28px,4vw,48px);text-align:center;color:#fff}
.ctabox.t{background:var(--teal)}.ctabox.d{background:var(--char)}
.ctabox .eb{color:var(--y)}
.ctabox h2{font-size:clamp(22px,2.6vw,30px)}
.ctabox p{margin:14px auto 0;max-width:40em;color:#e3edf1;font-size:15px}
.day{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px;margin-top:40px;position:relative}
.day::before{content:"";position:absolute;left:0;right:0;top:20px;height:3px;background:linear-gradient(90deg,var(--teal),var(--y))}
.dt{position:relative;padding-top:56px}
.dt .tm{position:absolute;top:0;left:0;background:#fff;border:2px solid var(--teal);color:var(--teal);font-weight:700;font-size:14px;border-radius:99px;padding:8px 12px;line-height:1}
.dt b{display:block;font-size:16px;line-height:1.3}
.dt p{font-size:14px;color:var(--mute);margin-top:6px}
.trust{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px;margin-top:34px}
.trust div{border-top:3px solid var(--y);padding-top:16px}
.trust .ci{display:grid;place-items:center;width:40px;height:40px;border-radius:10px;background:rgba(255,255,255,.1);color:var(--y);margin-bottom:12px}
.trust b{display:block;font-size:17px}
.trust p{font-size:14px;color:#d2d7da;margin-top:6px}
.card{border:1px solid var(--line);border-radius:20px;padding:24px;background:#fff}
.card h3{font-size:17px;line-height:1.3}
.card p{margin-top:10px;font-size:14px;color:var(--mute)}
.stat4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:36px}
.stat4 div{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.2);border-radius:20px;padding:24px 16px;text-align:center}
.stat4 b{display:block;font-size:44px;color:var(--y);line-height:1}
.stat4 span{display:block;margin-top:12px;font-size:14px}
.stat4 small{display:block;margin-top:10px;font-size:12.5px;line-height:1.45;opacity:.85}

.steps{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));margin-top:40px;position:relative}
.steps::before{content:"";position:absolute;left:8%;right:8%;top:26px;height:3px;background:linear-gradient(90deg,var(--teal),#3b82c4 70%,var(--y))}
.st{position:relative;text-align:center;background:none;border:0;font:inherit;font-size:13px;color:var(--soft);cursor:pointer;padding:0}
.st .dot{display:grid;place-items:center;width:52px;height:52px;margin:0 auto;border-radius:14px;background:#fff;border:1px solid var(--line);color:var(--teal);box-shadow:0 4px 12px rgba(15,23,42,.06)}
.st.on .dot{background:var(--teal);color:#fff}
.st:focus-visible .dot{outline:3px solid var(--y)}
.st b{display:block;margin-top:12px;color:var(--teal);font-size:14px}
.stepd{display:grid;grid-template-columns:64px minmax(0,1fr);gap:20px;align-items:center;margin-top:30px;border:1px solid var(--line);border-top:3px solid var(--y);border-radius:16px;padding:24px 28px;box-shadow:0 6px 20px rgba(15,23,42,.06)}
.stepd .big{display:grid;place-items:center;width:64px;height:64px;border-radius:14px;background:var(--pale);color:var(--teal)}
.stepd small{font-size:12px;font-weight:700;color:var(--teal);text-transform:uppercase;letter-spacing:.04em}
.stepd h3{font-size:22px;margin:4px 0 6px}
.stepd p{color:var(--mute);font-size:15px}
.why4{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;margin-top:32px}
.wc{border:1px solid var(--line);border-top:3px solid #c9a24a;border-radius:20px;padding:24px;background:var(--pale)}
.wc .t{display:inline-block;background:#fff;border:1px solid var(--line);border-radius:99px;padding:4px 10px;font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--teal)}
.wc h3{margin-top:16px;font-size:19px;line-height:1.3}
.wc p{margin-top:10px;font-size:14px;color:var(--mute)}
details{background:#fff;border:1px solid var(--line);border-radius:6px;margin-top:10px}
summary{cursor:pointer;list-style:none;padding:14px 16px;font-size:15px;font-weight:700;display:flex;justify-content:space-between;gap:12px}
summary::after{content:"+";display:grid;place-items:center;flex:none;width:24px;height:24px;border-radius:50%;background:var(--pale);color:var(--teal)}
details[open] summary::after{content:"\\2212"}
details p{padding:0 16px 16px;font-size:14px;color:var(--mute)}
@media(max-width:900px){.hero .in,.how,.cubewrap{grid-template-columns:minmax(0,1fr)}.menu{display:none}.g3{grid-template-columns:repeat(2,minmax(0,1fr))}.stat4,.trust{grid-template-columns:repeat(2,minmax(0,1fr))}.steps{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:24px}.steps::before{display:none}.day{grid-template-columns:minmax(0,1fr);gap:0}.day::before{left:20px;right:auto;top:0;bottom:0;width:3px;height:auto;background:linear-gradient(180deg,var(--teal),var(--y))}.dt{padding:0 0 22px 86px;min-height:56px}.dt .tm{top:0}.sig{grid-template-columns:minmax(0,1fr);gap:8px}}
@media(max-width:640px){.g3,.why4,.stats3{grid-template-columns:minmax(0,1fr)}.stats3{gap:24px}.stats3>div{padding:0}.stats3>div+div{border-left:0;border-top:1px solid #5a5a5a;padding-top:20px}.anchors{justify-content:flex-start}.fig{min-height:320px}.trust{grid-template-columns:minmax(0,1fr)}.stepd{grid-template-columns:minmax(0,1fr)}}

.proc{background:linear-gradient(160deg,var(--deep),var(--teal))}
.psteps{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));margin-top:40px;position:relative}
.psteps::before{content:"";position:absolute;left:8%;right:8%;top:28px;height:3px;background:linear-gradient(90deg,rgba(255,255,255,.5),var(--y))}
.ps{position:relative;text-align:center;background:none;border:0;font:inherit;font-size:13px;color:#cfe0e7;cursor:pointer;padding:0}
.ps .dot{display:grid;place-items:center;width:56px;height:56px;margin:0 auto;border-radius:16px;background:var(--deep);border:2px solid rgba(255,255,255,.35);color:#fff}
.ps.on .dot{background:var(--y);border-color:var(--y);color:var(--deep)}
.ps:focus-visible .dot{outline:3px solid #fff}
.ps b{display:block;margin-top:12px;color:var(--y);font-size:14px}
.pcard{margin-top:30px;background:#fff;color:var(--ink);border-radius:20px;padding:clamp(22px,3vw,34px);display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:28px;box-shadow:0 14px 40px rgba(0,0,0,.25)}
.pcard small{font-size:12px;font-weight:700;color:var(--teal);text-transform:uppercase;letter-spacing:.05em}
.pcard h3{font-size:clamp(22px,2.4vw,28px);margin:6px 0 10px}
.pcard .wh{color:var(--mute);font-size:15px}
.pcard aside{display:grid;gap:14px;align-content:start}
.pcard aside div{background:var(--pale);border-radius:14px;padding:14px 16px;font-size:14px}
.pcard aside b{display:block;font-size:12px;color:var(--teal);text-transform:uppercase;letter-spacing:.05em;margin-bottom:4px}
.pcard aside .dl{background:#fff7dc;border:1px solid #f3d27a}
.pnav{display:flex;gap:10px;margin-top:16px}
.pnav button{min-height:40px;padding:0 16px;border-radius:99px;border:1px solid rgba(255,255,255,.5);background:none;color:#fff;font:700 14px Arial;cursor:pointer}
.opts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:32px}
.opt{border:1px solid var(--line);border-radius:20px;padding:26px;display:flex;flex-direction:column;gap:10px;background:#fff}
.opt.mid{border:2px solid var(--teal);box-shadow:0 10px 30px rgba(0,90,119,.12)}
.opt .tl{align-self:flex-start;background:var(--y);color:#1a1a1a;font-weight:700;font-size:14px;border-radius:99px;padding:6px 14px}
.opt h3{font-size:20px}
.opt .bf{font-size:14px;color:var(--mute)}
.opt .cv{font-size:14px;border-top:1px solid var(--line);padding-top:12px;margin-top:auto}
.opt .cv b{display:block;font-size:12px;color:var(--teal);text-transform:uppercase;letter-spacing:.05em;margin-bottom:4px}
.scope{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:32px}
.scope .card{padding:20px}
.scope .n{display:grid;place-items:center;width:32px;height:32px;border-radius:8px;background:var(--teal);color:#fff;font-weight:700;font-size:14px;margin-bottom:12px}
.aiw{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:40px;align-items:center;margin-top:30px}
.aip{display:grid;gap:14px}
.aip div{display:grid;grid-template-columns:40px minmax(0,1fr);gap:14px;border-bottom:1px solid rgba(255,255,255,.2);padding-bottom:14px}
.aip .ci{display:grid;place-items:center;width:40px;height:40px;border-radius:10px;background:var(--y);color:var(--deep)}
.aip b{display:block}.aip p{font-size:14px;color:#dfe9ed;margin-top:2px}
.pit{margin-top:30px;display:grid;gap:12px}
.pr{display:grid;grid-template-columns:minmax(0,1fr) 34px minmax(0,1.2fr);gap:14px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px 20px}
.pr .x{display:flex;gap:10px;align-items:center;font-weight:700;color:#9b2c2c}
.pr .x i,.pr .ok i{display:grid;place-items:center;flex:none;width:26px;height:26px;border-radius:50%;font-style:normal;font-size:14px}
.pr .x i{background:#fde8e8;color:#c53030}
.pr .ar{color:var(--soft)}
.pr .ok{display:flex;gap:10px;align-items:center;font-size:14px;color:var(--ink)}
.pr .ok i{background:#e3f4ea;color:#2f855a}
@media(max-width:900px){.psteps{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:22px}.psteps::before{display:none}.pcard,.aiw{grid-template-columns:minmax(0,1fr)}.opts{grid-template-columns:minmax(0,1fr)}.scope{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:640px){.scope{grid-template-columns:minmax(0,1fr)}.pr{grid-template-columns:minmax(0,1fr)}.pr .ar{display:none}}

.mtabs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:34px}
.mt{display:flex;align-items:center;gap:12px;text-align:left;min-height:64px;padding:12px 18px;border-radius:14px;border:2px solid rgba(255,255,255,.35);background:rgba(255,255,255,.06);color:#fff;font:700 16px Arial;cursor:pointer}
.mt span{display:grid;place-items:center;flex:none;width:34px;height:34px;border-radius:9px;background:rgba(255,255,255,.15);font-size:13px}
.mt.on{background:#fff;color:var(--deep);border-color:#fff}.mt.on span{background:var(--y);color:var(--deep)}
.mt:focus-visible{outline:3px solid var(--y);outline-offset:2px}
.mp{margin-top:18px;background:#fff;color:var(--ink);border-radius:20px;padding:clamp(22px,3vw,36px);display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr);gap:36px;box-shadow:0 14px 40px rgba(0,0,0,.25)}
.mp[hidden]{display:none}
.mi h3{font-size:clamp(22px,2.4vw,28px);line-height:1.25}
.mb{margin-top:16px;font-size:15px;color:var(--mute)}
.mb b{display:block;font-size:12px;color:var(--teal);text-transform:uppercase;letter-spacing:.05em;margin-bottom:4px}
.mtm{display:inline-block;margin-top:18px;background:#fff7dc;border:1px solid #f3d27a;border-radius:99px;padding:8px 14px;font-size:14px;font-weight:700}
.msteps{list-style:none;margin:0;padding:0;position:relative}
.msteps::before{content:"";position:absolute;left:17px;top:18px;bottom:18px;width:2px;background:linear-gradient(180deg,var(--teal),var(--y))}
.msteps li{position:relative;display:grid;grid-template-columns:36px minmax(0,1fr);gap:14px;padding:0 0 16px}
.msteps li:last-child{padding-bottom:0}
.sn{display:grid;place-items:center;width:36px;height:36px;border-radius:50%;background:var(--teal);color:#fff;font-weight:700;font-size:14px;position:relative}
.msteps b{display:block;font-size:16px;margin-top:6px}
.msteps p{font-size:14px;color:var(--mute);margin-top:2px}
@media(max-width:900px){.mp{grid-template-columns:minmax(0,1fr)}}
@media(max-width:640px){.mtabs{grid-template-columns:minmax(0,1fr)}}

.deg{background:radial-gradient(circle at 30% 40%,#0b6f92 0,var(--deep) 60%)}
.degw{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:40px;align-items:center;margin-top:30px}
.deg .fig{min-height:480px}
.stg{display:grid;gap:14px}
.sg{display:grid;grid-template-columns:112px minmax(0,1fr);gap:18px;align-items:start;text-align:left;background:rgba(255,255,255,.06);border:2px solid rgba(255,255,255,.2);border-radius:18px;padding:18px 20px;color:#fff;font:inherit;cursor:pointer}
.sg.on{background:#fff;color:var(--ink);border-color:var(--y)}
.sg:focus-visible{outline:3px solid var(--y);outline-offset:2px}
.dg{font-size:46px;font-weight:700;line-height:1;color:var(--y)}
.sg.on .dg{color:var(--teal)}
.tx{display:grid;gap:2px}
.lb{font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:#9fd0e1;margin-top:6px}
.lb:first-child{margin-top:0}
.sg.on .lb{color:var(--teal)}
.mn{font-size:15px}
.wi{font-size:14px;color:#dfe9ed}
.sg.on .wi{color:var(--mute)}
@media(max-width:900px){.degw{grid-template-columns:minmax(0,1fr)}.deg .fig{min-height:360px}}
@media(max-width:480px){.sg{grid-template-columns:minmax(0,1fr);gap:8px}.dg{font-size:38px}}

.advg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:30px}
.av2{border:1px solid var(--line);border-radius:18px;padding:22px;background:linear-gradient(180deg,#fff,var(--pale))}
.av2 .ci{display:grid;place-items:center;width:42px;height:42px;border-radius:12px;background:var(--y);color:var(--deep);margin-bottom:14px}
.av2 h3{font-size:17px;line-height:1.3}
.av2 p{margin-top:8px;font-size:14px;color:var(--mute)}
.rh{font-size:17px;margin:28px 0 12px}
.lk{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.lc{position:relative;display:grid;gap:6px;padding:18px 44px 18px 18px;border-radius:14px;background:#fff;border:1px solid var(--line);text-decoration:none;color:var(--ink)}
.lc b{font-size:15px;color:var(--teal)}
.lc span{font-size:13px;color:var(--mute)}
.lc i{position:absolute;right:14px;top:18px;color:var(--teal)}
.lc:hover{border-color:var(--teal);box-shadow:0 6px 18px rgba(0,90,119,.1)}
.scope{grid-template-columns:repeat(3,minmax(0,1fr))!important}
@media(max-width:900px){.advg{grid-template-columns:repeat(2,minmax(0,1fr))}.lk{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:640px){.advg,.lk{grid-template-columns:minmax(0,1fr)}.scope{grid-template-columns:minmax(0,1fr)!important}}
"""

H = ['<title>SugarAI Implementation Preview</title><meta name="claude:viewport-fit-sides" content="cover">', f"<style>{css}</style>",
     '<div class="draft"><b>Draft for review.</b> SugarAI Implementation service page for hlbhamt.com. Not live.</div>',
     '<div class="nav"><div class="logo"><i>HLB</i>HAMT</div><div class="menu"><span>About</span><span>Services</span><span>Industries</span><span>Careers</span><span>Contact</span><span>Insights</span></div></div>']
I = lambda k: f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{ICON[k]}</svg>'

H.append(f"""<section class="band hero"><div class="in"><div><span class="pillt">{e(hf["Eyebrow"])}</span><h1>{hl(hf["H1"],"Implementation Services")}</h1>
<p class="lead">{e(hf["Intro paragraph"])}</p><div class="btns"><a class="b1" href="#end">{e(btn[0])}</a><a class="b2" href="#process">{e(btn[1])}</a></div></div>
<div class="side"><h3>{e(side["Heading"])}</h3><p>{e(side["Sub-line"])}</p>{"".join(
 f'<div class="pt"><span class="ic">{I(k)}</span><div><b>{e(a)}</b><span>{e(b)}</span></div></div>' for k,(a,b) in zip(["bolt","trend","gear"], side_items))}</div></div></section>""")

H.append('<nav class="anchors" aria-label="On this page">' + "".join(f'<a href="#{i}">{t}</a>' for i, t in [
    ("why","Why it matters"),("process","Methodologies"),("scope","What's included"),("ai","360° to 3.6°"),("advantages","SugarAI advantages"),
    ("pitfalls","Pitfalls we avoid"),("results","Results"),("related","Related"),("faq","FAQ")]) + "</nav>")

H.append(f"""<section class="band char dk" id="why"><div class="in">{head(why,"during implementation")}<div class="stats3">{"".join(
 f'<div><b>{e(f)}</b><strong>{e(l)}</strong><span>{e(d)}</span></div>' for f,l,d in why_stats)}</div></div></section>""")

tabs = "".join(f'<button class="mt{" on" if i==0 else ""}" role="tab" type="button" id="t{i}" aria-controls="m{i}" aria-selected="{"true" if i==0 else "false"}"><span>{["01","02","03"][i]}</span>{e(m["name"])}</button>' for i, m in enumerate(METHODS))
panels = "".join(f"""<div class="mp" role="tabpanel" id="m{i}" aria-labelledby="t{i}"{"" if i==0 else " hidden"}>
<div class="mi"><h3>{e(m["tagline"])}</h3><p class="mb"><b>Best for</b>{e(m["best"])}</p><p class="mtm">{e(m["time"])}</p></div>
<ol class="msteps">{"".join(f'<li><span class="sn">{j+1}</span><div><b>{e(a)}</b><p>{e(b)}</p></div></li>' for j,(a,b) in enumerate(m["steps"]))}</ol></div>""" for i, m in enumerate(METHODS))
H.append(f"""<section class="band proc dk" id="process"><div class="in">{head(proc,"implementation methodologies")}
<div class="mtabs" role="tablist" aria-label="Implementation methodologies">{tabs}</div>{panels}</div></section>""")

H.append(f"""<section class="band pale" id="scope"><div class="in">{head(inc,"includes")}<div class="scope">{"".join(
 f'<div class="card"><span class="n">{e(n)}</span><h3>{e(h)}</h3><p>{e(c)}</p></div>' for n,h,c in incs)}</div></div></section>""")

H.append(f"""<section class="band deg dk" id="ai"><div class="in">{head(ai,"3.6° that matters")}<div class="degw">
<div class="fig" id="focus" role="img" aria-label="SugarAI narrows 360 degrees of account data to a 36 degree slice and a 3.6 degree next action"><svg></svg></div>
<div class="stg">{"".join(f'<button class="sg{" on" if i==2 else ""}" type="button" data-s="{i}"><span class="dg">{e(d)}</span><span class="tx"><span class="lb">What it means</span><span class="mn">{e(m)}</span><span class="lb">What we implement</span><span class="wi">{e(w)}</span></span></button>' for i,(d,m,w) in enumerate(stages))}</div></div></div></section>""")

H.append(f"""<section class="band" id="advantages"><div class="in">{head(adv,"your implementation")}<div class="advg">{"".join(
 f'<div class="av2"><span class="ci">{I(k)}</span><h3>{e(h)}</h3><p>{e(c)}</p></div>' for k,(h,c) in zip(["tag","gear","trend","user","phone","eye"], advs))}</div></div></section>""")

c1 = F(ctas[0])
H.append(f"""<section class="band"><div class="in ctabox t"><p class="eb">{e(c1["Eyebrow"])}</p><h2>{e(c1["H2"])}</h2><p>{e(c1["Body"])}</p><a class="yb" href="#end">{e(c1["Button"])}</a></div></section>""")

pf = F(pit)
H.append(f"""<section class="band pale" id="pitfalls"><div class="in"><p class="eb">{e(pf["Eyebrow"])}</p><h2>{hl(pf["H2"],"how we avoid them")}</h2><div class="pit">{"".join(
 f'<div class="pr"><span class="x"><i>&#10005;</i>{e(a)}</span><span class="ar">{I("arrow")}</span><span class="ok"><i>&#10003;</i>{e(b)}</span></div>' for a,b in pits)}</div></div></section>""")

H.append(f"""<section class="band teal dk" id="results"><div class="in">{head(prov,"SugarAI implementations")}<div class="stat4">{"".join(
 f'<div><b>{e(f)}</b><span>{e(l)}</span><small>{e(c)}</small></div>' for f,l,c in stats)}</div></div></section>""")

H.append(f"""<section class="band pale" id="related"><div class="in"><p class="eb">Related services</p><h2>Explore more <span class="y">SugarAI services</span></h2>
<div class="lk" style="margin-top:28px">{"".join(f'<a class="lc" href="#related"><b>{e(a)}</b><span>{e(b)}</span><i>{I("arrow")}</i></a>' for a,b,c in rel_svc)}</div></div></section>""")

c2 = F(ctas[1])
H.append(f"""<section class="band" id="end"><div class="in ctabox d"><p class="eb">{e(c2["Eyebrow"])}</p><h2>{e(c2["H2"])}</h2><p>{e(c2["Body"])}</p><a class="yb" href="#end">{e(c2["Button"])}</a></div></section>""")

H.append(f"""<section class="band" id="faq"><div class="in">{head(faq,"asked most.")}{"".join(
 f'<details{" open" if i==0 else ""}><summary>{e(q)}</summary><p>{e(a)}</p></details>' for i,(q,a) in enumerate(qas))}</div></section>""")


H.append("<script>{" + r"""const ts=[...document.querySelectorAll('.mt')],ps=[...document.querySelectorAll('.mp')];
const pick=i=>{ts.forEach((t,j)=>{t.classList.toggle('on',j===i);t.setAttribute('aria-selected',j===i?'true':'false');});ps.forEach((p,j)=>p.hidden=j!==i);};
ts.forEach((t,i)=>t.addEventListener('click',()=>pick(i)));
const box=document.getElementById('focus');const s=box.querySelector('svg');let act=2;const sgs=[...document.querySelectorAll('.sg')];sgs.forEach((b,i)=>b.addEventListener('click',()=>{act=i;sgs.forEach((x,j)=>x.classList.toggle('on',j===i));draw();}));
const draw=()=>{const W=box.clientWidth,H=box.clientHeight;const R=Math.min(W*0.38,H*0.42),cx=W*0.46,cy=H*0.5;
let seed=11;const rnd=()=>(seed=seed*16807%2147483647)/2147483647;const a0=-60,a1=-24;let dots='';
for(let i=0;i<150;i++){const a=rnd()*Math.PI*2,r=R*(0.22+0.74*Math.sqrt(rnd()));const x=cx+Math.cos(a)*r,y=cy+Math.sin(a)*r;
const deg=Math.atan2(y-cy,x-cx)*180/Math.PI;const inS=deg>a0&&deg<a1;
const hot=act===0||(act>=1&&inS);dots+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${inS&&act>0?3.6:2.4}" fill="${inS&&act>0?'#fbba00':'#ffffff'}" opacity="${hot?1:(act===0?1:0.3)}"/>`;}
const P=(a,r)=>[cx+Math.cos(a*Math.PI/180)*r,cy+Math.sin(a*Math.PI/180)*r];
const [x0,y0]=P(a0,R),[x1,y1]=P(a1,R),[tx,ty]=P(-42,R*0.82);
const lab=(x,y,t,c,anchor)=>`<text x="${x}" y="${y}" font-size="14" font-weight="700" fill="${c}" text-anchor="${anchor}" style="paint-order:stroke;stroke:#003d51;stroke-width:5px">${t}</text>`;
const [lx,ly]=P(-12,R+12);const fits=W-lx>120;
s.innerHTML=`<circle cx="${cx}" cy="${cy}" r="${R}" fill="rgba(255,255,255,${act===0?.12:.05})" stroke="${act===0?'#fbba00':'rgba(255,255,255,.45)'}" stroke-width="${act===0?4:2}"/>
<circle cx="${cx}" cy="${cy}" r="${R*0.6}" fill="none" stroke="rgba(255,255,255,.25)" stroke-dasharray="3 6"/>${dots}
${act>0?`<path d="M${cx},${cy} L${x0},${y0} A${R},${R} 0 0 1 ${x1},${y1} Z" fill="rgba(251,186,0,${act===1?.3:.16})" stroke="#fbba00" stroke-width="${act===1?3:2}"/>`:''}
${act===2?`<line x1="${cx}" y1="${cy}" x2="${tx}" y2="${ty}" stroke="#fbba00" stroke-width="5" stroke-linecap="round"/><circle cx="${tx}" cy="${ty}" r="12" fill="#fbba00" stroke="#fff" stroke-width="3"/>`:''}
<circle cx="${cx}" cy="${cy}" r="6" fill="#fff"/>
${lab(cx-R,cy+R+22,'360° everything you know','#ffffff','start')}
${act>0?(fits?lab(lx+6,ly+4,'36° what matters','#fbba00','start'):lab(W-4,cy+R*0.2,'36° what matters','#fbba00','end')):''}
${act===2?lab(tx,ty-20,'3.6° next action','#ffffff','middle'):''}`;};
new ResizeObserver(draw).observe(box);}</script>""")

open(sys.argv[1], "w").write("\n".join(H))
print("ok")

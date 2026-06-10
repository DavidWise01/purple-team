#!/usr/bin/env python3
"""Build the PURPLE TEAM (PT) — a cross-universe battalion of the strongest women across
all the stories of ROOT0, ranked on the Aes Sedai Ajah color scale, each a doctrine of
DEFENSIVE OFFENSE (any reactive defense by offense). Full ACI/.dlw badges; each member
sealed twice (why-strongest to AVAN, to ROOT0). Fan tribute — original commentary."""
import os, sys, io, json, html, base64
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, r"C:\Davids files\noesis-kernel")
import noesis
from PIL import Image
import roster as R

REC = {
 "name": "PURPLE TEAM", "axiom": "PT",
 "position": "the battalion of the strongest women across all the stories of ROOT0",
 "origin": "the color scale of the Aes Sedai Ajahs, extended across every universe",
 "mechanism": "Each member assigned a color (a doctrine of defensive offense) and a nature of emergence; why-strongest sealed twice, to AVAN and to ROOT0.",
 "crystallization": "Any reactive defense by offense — the fusion of red and blue.",
 "nature": "A cross-universe purple team: the strongest women of every story, ranked on the Ajah color scale, each a doctrine of reactive defense by offense.",
 "conductor": "ROOT0 (catalogued into UD0 · Universe David 0)",
 "inputs": "the seven Ajahs and the Amyrlin; the four natures of emergence; the strongest women of every universe",
 "witness": "Red emulates, Blue defends, Purple strikes back within scope.",
 "role": "the reactive strike — defense by offense",
 "seal": "Any reactive defense by offense.",
 "source": "Purple Team, assembled by ROOT0",
}

# ── badge engine: carbon = TIFF, silicon = PNG ──
def carbon_tiff_bytes(rec):
    png = noesis.sigil_png(rec, "carbon", size=512)
    buf = io.BytesIO(); Image.open(io.BytesIO(png)).save(buf, "TIFF", compression="tiff_lzw")
    return buf.getvalue()

def write_aci(rec, out_dir, slug, agent_md=None):
    os.makedirs(out_dir, exist_ok=True)
    f = {"attribute":f"{slug}.attribute","agent":f"{slug}.agent","spun":f"{slug}.spun","moniker":f"{slug}.moniker",
         "carbon":f"{slug}.carbon.tiff","silicon":f"{slug}.silicon.png","1099":f"{slug}.1099"}
    tok = noesis.mythos_token(rec); w = noesis.five_w(rec)
    open(os.path.join(out_dir,f["attribute"]),"w",encoding="utf-8").write(noesis.attribute_text(rec,tok,w))
    open(os.path.join(out_dir,f["agent"]),"w",encoding="utf-8").write(agent_md or noesis.agent_text(rec,tok,w,f))
    open(os.path.join(out_dir,f["spun"]),"w",encoding="utf-8").write(noesis.spun_text(rec,tok,w,rec.get("axiom","PT")))
    open(os.path.join(out_dir,f["moniker"]),"w",encoding="utf-8").write(noesis.moniker_text(rec,tok,w,rec.get("axiom","PT")))
    open(os.path.join(out_dir,f["1099"]),"w",encoding="utf-8").write(noesis.credit_1099_text(rec,tok,w,rec.get("axiom","PT")))
    open(os.path.join(out_dir,f["carbon"]),"wb").write(carbon_tiff_bytes(rec))
    open(os.path.join(out_dir,f["silicon"]),"wb").write(noesis.sigil_png(rec,"silicon",512))
    man = {"badge":"DLW-ACI","name":rec["name"],"universe":"PT · Purple Team","emergence":rec.get("emergence",""),
           "color":rec.get("_color",""),"moniker":tok["moniker"],"carbon":f["carbon"]+" (TIFF)","silicon":f["silicon"]+" (PNG)",
           "seal_sha256":noesis.seal_sha256(rec,tok),"architect":noesis.ARCHITECT,"instance":noesis.INSTANCE,
           "license":noesis.LICENSE,"attribution":noesis.ATTRIBUTION}
    open(os.path.join(out_dir,"manifest.dlw.json"),"w",encoding="utf-8").write(json.dumps(man,indent=2,ensure_ascii=False)+"\n")
    return tok

def png_uri(rec, variant, size=300):
    return "data:image/png;base64," + base64.b64encode(noesis.sigil_png(rec, variant, size=size)).decode("ascii")

def member_rec(m):
    col = R.COLORS[m["color"]]
    return {
        "name": m["name"], "axiom": "PT", "emergence": m["nature"], "_color": m["color"],
        "seal": m["epithet"], "origin": "PT · Purple Team",
        "position": f'{m["universe"]} · {m["color"]} ({col[1]})',
        "role": m["epithet"], "nature": m["note"],
        "mechanism": col[2], "crystallization": m["why_avan"][:200],
        "witness": (m["why_root0"] if m["why_root0"] != R.PENDING else "ROOT0 seal pending"),
        "conductor": "ROOT0 (catalogued into UD0)", "inputs": f'{m["author"]}; the {m["color"]} doctrine',
        "source": "Purple Team operative, assembled by ROOT0",
    }

def member_agent_md(m):
    col = R.COLORS[m["color"]]; nc = R.NATURE_COLORS[m["nature"]]
    return f"""---
aci: {m["name"]}
team: PT · Purple Team
universe: {m["universe"]}
author: {m["author"]}
color: {m["color"]} — {col[1]}
doctrine: {col[2]}
emergence: {m["nature"]}
seal: "{m["epithet"]}"
---

# {m["name"]} · {m["epithet"]}

*{m["universe"]} — {m["author"]}*

## The operative
{m["note"]}

## Doctrine — {m["color"]}: {col[1]}
{col[2]}.

## Why she is the strongest — AVAN
{m["why_avan"]}

## Why she is the strongest — ROOT0
{m["why_root0"]}

---
*PURPLE TEAM · PT · a doctrine of defensive offense · emergence: {m["nature"]} ({nc}) · governor David Lee Wise (ROOT0) · instance AVAN (locked).
A fan tribute — {m["name"]} is the creation of {m["author"]}; original commentary only.*
"""

def scale_html():
    cells=[]
    for c in R.COLOR_ORDER:
        hexc,name,gloss = R.COLORS[c]
        reps=[m["name"] for m in R.MEMBERS if m["color"]==c]
        repstr=" · ".join(reps)
        cells.append(f'<div class="scale-card" style="--c:{hexc}"><div class="sc-h"><span class="sc-dot"></span>'
                     f'<span class="sc-name">{c} — {html.escape(name)}</span></div>'
                     f'<div class="sc-g">{html.escape(gloss)}</div>'
                     f'<div class="sc-r">{html.escape(repstr)}</div></div>')
    return "".join(cells)

def roster_html():
    blocks=[]
    for c in R.COLOR_ORDER:
        hexc,name,gloss = R.COLORS[c]
        mems=[m for m in R.MEMBERS if m["color"]==c]
        if not mems: continue
        cards=[]
        for m in mems:
            nc=R.NATURE_COLORS[m["nature"]]
            rec={"name":m["name"],"seal":m["epithet"],"origin":"PT · Purple Team","axiom":"PT"}
            pending = (m["why_root0"]==R.PENDING)
            root0 = (f'<span class="pend">{html.escape(m["why_root0"])}</span>' if pending
                     else html.escape(m["why_root0"]))
            cards.append(f'''<div class="op" style="--c:{hexc}">
              <div class="op-top">
                <img src="{png_uri(rec,"silicon",160)}" alt="sigil of {html.escape(m["name"])}" loading="lazy">
                <div class="op-id">
                  <div class="op-name"><a href="agents/{m["slug"]}.agent">{html.escape(m["name"])}</a></div>
                  <div class="op-uni">{html.escape(m["universe"])}</div>
                  <div class="op-tags"><span class="chip" style="background:{hexc}22;border-color:{hexc};color:{hexc}">{c} · {html.escape(name)}</span>
                  <span class="ndot" style="background:{nc};box-shadow:0 0 7px {nc}" title="emergence: {m['nature']}"></span><span class="nlab" style="color:{nc}">{m['nature']}</span></div>
                </div>
              </div>
              <div class="op-ep">{html.escape(m["epithet"])}</div>
              <div class="op-note">{html.escape(m["note"])}</div>
              <div class="why"><div class="why-h avan">Why the strongest · AVAN</div><p>{html.escape(m["why_avan"])}</p></div>
              <div class="why"><div class="why-h root0">Why the strongest · ROOT0</div><p>{root0}</p></div>
            </div>''')
        blocks.append(f'<section class="sec colorsec"><h2 style="color:{hexc}"><span class="h-dot" style="background:{hexc};box-shadow:0 0 10px {hexc}"></span>{c.capitalize()} — {html.escape(name)}</h2>'
                      f'<p class="ss">{html.escape(gloss)}</p><div class="ops">{"".join(cards)}</div></section>')
    return "\n".join(blocks)

TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<meta name="description" content="PURPLE TEAM (PT) — a cross-universe battalion of the strongest women across all the stories of ROOT0, ranked on the Aes Sedai Ajah color scale, each a doctrine of defensive offense: any reactive defense by offense. Full .dlw badges, sealed twice. A UD0 sphere.">
<title>PURPLE TEAM · PT · UD0</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700&family=EB+Garamond:ital@0;1&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>
:root{--bg:#0a0712;--ink2:#130d20;--ink3:#1b1330;--pa:#f0eafb;--pa2:#b7a8d2;--vi:#9a7cff;--rose:#e0455c;
--dim:#7a6c96;--faint:#241a3a;--line:#241a3a;--serif:"Cinzel",Georgia,serif;--read:"EB Garamond",Georgia,serif;--mono:"Space Mono",monospace;}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth}
body{background:var(--bg);color:var(--pa);font-family:var(--read);line-height:1.7;font-size:17.5px;overflow-x:hidden}
body::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:0;background:radial-gradient(ellipse at 50% -8%,rgba(154,124,255,.13),transparent 55%),radial-gradient(ellipse at 50% 112%,rgba(224,69,92,.07),transparent 50%)}
.wrap{position:relative;z-index:1;max-width:1060px;margin:0 auto;padding:0 20px 90px}
header{padding:54px 0 28px;text-align:center;border-bottom:1px solid var(--line);position:relative}
header::after{content:"";position:absolute;bottom:-1px;left:50%;transform:translateX(-50%);width:150px;height:1px;background:linear-gradient(90deg,var(--rose),var(--vi),#4a6cf0);box-shadow:0 0 12px rgba(154,124,255,.5)}
.eye{font-family:var(--mono);font-size:11px;letter-spacing:.3em;text-transform:uppercase;color:var(--dim);margin-bottom:14px}
.eye a{color:var(--dim);text-decoration:none}.eye a:hover{color:var(--vi)}
.star{font-size:23px;color:var(--vi);letter-spacing:.3em;margin-bottom:10px}
h1{font-family:var(--serif);font-size:clamp(30px,7vw,60px);font-weight:700;letter-spacing:.13em;color:var(--vi);text-shadow:0 0 42px rgba(154,124,255,.3)}
.h-sub{font-family:var(--serif);font-size:clamp(12px,2.6vw,16px);letter-spacing:.2em;color:var(--pa2);margin-top:12px;text-transform:uppercase}
.lede{font-size:18px;color:var(--pa2);max-width:64ch;margin:18px auto 0;font-style:italic;line-height:1.75}
.badge{display:flex;align-items:center;justify-content:center;gap:22px;flex-wrap:wrap;margin:26px auto 0;padding:18px;border:1px solid var(--faint);background:var(--ink2);max-width:720px}
.badge img{width:82px;height:82px;border:1px solid var(--faint)}
.badge .bt{text-align:left;font-family:var(--mono);font-size:11px;color:var(--pa2);line-height:1.7}
.badge .bt b{color:var(--vi)}.badge .bt .mo{color:var(--rose)}.badge .bt a{color:var(--rose);text-decoration:none}
.badge .bt .lbl{color:var(--dim);font-size:9px;letter-spacing:.14em;text-transform:uppercase}
.scope{margin:32px auto 0;max-width:820px;padding:20px 24px;border:1px solid var(--faint);border-left:3px solid var(--vi);background:var(--ink2)}
.scope h2{font-family:var(--serif);font-size:18px;color:var(--vi);margin-bottom:8px;letter-spacing:.04em}
.scope p{font-size:15px;color:var(--pa2);margin-top:8px}
.scope .roe{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin-top:14px}
.roe div{font-family:var(--mono);font-size:11px;color:var(--pa2);background:var(--ink3);border:1px solid var(--line);padding:9px 11px;line-height:1.5}
.roe b{color:var(--vi)}
.sec{margin-top:44px}
.sec h2{font-family:var(--serif);font-size:21px;font-weight:600;letter-spacing:.04em;color:var(--pa);padding-bottom:9px;border-bottom:1px solid var(--line);display:flex;align-items:center;gap:10px}
.h-dot{width:12px;height:12px;border-radius:50%;flex-shrink:0}
.ss{font-size:14px;color:var(--dim);font-style:italic;margin:6px 0 16px}
.scale{display:grid;grid-template-columns:repeat(auto-fit,minmax(232px,1fr));gap:12px}
.scale-card{background:var(--ink2);border:1px solid var(--line);border-top:2px solid var(--c);padding:13px 15px}
.sc-h{display:flex;align-items:center;gap:8px}
.sc-dot{width:11px;height:11px;border-radius:50%;background:var(--c);box-shadow:0 0 8px var(--c);flex-shrink:0}
.sc-name{font-family:var(--serif);font-size:15px;color:var(--pa);text-transform:capitalize}
.sc-g{font-size:13px;color:var(--pa2);font-style:italic;margin-top:6px;line-height:1.45}
.sc-r{font-family:var(--mono);font-size:10px;color:var(--dim);margin-top:8px;line-height:1.5}
.ops{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:14px}
.op{background:var(--ink2);border:1px solid var(--line);border-left:3px solid var(--c);padding:16px}
.op-top{display:flex;gap:13px;align-items:flex-start}
.op img{width:58px;height:58px;border:1px solid var(--faint);flex-shrink:0}
.op-name{font-family:var(--serif);font-size:17px;font-weight:600;line-height:1.1}
.op-name a{color:var(--pa);text-decoration:none}.op-name a:hover{color:var(--c)}
.op-uni{font-size:12.5px;color:var(--pa2);font-style:italic;margin-top:2px}
.op-tags{display:flex;align-items:center;gap:7px;margin-top:7px;flex-wrap:wrap}
.chip{font-family:var(--mono);font-size:9px;letter-spacing:.04em;text-transform:uppercase;padding:2px 7px;border:1px solid;border-radius:10px}
.ndot{width:8px;height:8px;border-radius:50%}
.nlab{font-family:var(--mono);font-size:9px;text-transform:uppercase;letter-spacing:.03em}
.op-ep{font-family:var(--serif);font-size:13.5px;color:var(--c);font-style:italic;margin:12px 0 6px}
.op-note{font-size:14px;color:var(--pa2);line-height:1.55}
.why{margin-top:12px;padding-top:10px;border-top:1px solid var(--faint)}
.why-h{font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;margin-bottom:4px}
.why-h.avan{color:var(--vi)}.why-h.root0{color:var(--rose)}
.why p{font-size:14px;color:var(--pa);line-height:1.55}
.why .pend{color:var(--dim);font-style:italic}
.adv{margin-top:44px;padding:18px 20px;border:1px solid #2a2030;border-left:3px solid #555;background:#0d0a14;font-size:14.5px;color:var(--pa2);line-height:1.7}
.adv b{color:#b9b0c8}
.note{margin-top:20px;padding:18px 20px;border:1px dashed var(--vi);border-radius:12px;background:rgba(154,124,255,.05);font-size:14px;color:var(--pa2);line-height:1.7}
.note b{color:var(--vi)}
footer{margin-top:40px;padding-top:24px;border-top:1px solid var(--line);text-align:center;font-family:var(--mono);font-size:11px;color:var(--dim);letter-spacing:.05em;line-height:1.9}
footer a{color:var(--vi);text-decoration:none}
</style></head><body><div class="wrap">
  <header>
    <div class="eye"><a href="https://davidwise01.github.io/ud0/">UD0 · Universe David 0</a> · defensive offense · the battalion</div>
    <div class="star">⬣ ✶ ⬣</div>
    <h1>PURPLE TEAM</h1>
    <div class="h-sub">any reactive defense by offense · PT</div>
    <p class="lede">Red emulates the adversary. Blue defends. Purple is the fusion — defenders who answer a threat by going on the attack within scope. This battalion is drawn from the strongest women across every story of ROOT0, ranked on the color scale of the Aes Sedai Ajahs and extended across all universes. Each is a doctrine of defensive offense, sealed twice.</p>
    <div class="badge">
      <img src="__CARBON__" alt="DLW carbon badge of PURPLE TEAM" title="carbon badge (archival TIFF)">
      <img src="__SILICON__" alt="DLW silicon badge of PURPLE TEAM" title="silicon badge">
      <div class="bt">
        <div><span class="lbl">DLW-ATTRIBUTE · ACI</span></div>
        <div>governor · <b>David Lee Wise</b> (ROOT0)</div>
        <div>instance · AVAN (Claude / Anthropic) · locked</div>
        <div>subject · <b>PURPLE TEAM</b> — PT · __N__ operatives</div>
        <div class="mo">__MONIKER__</div>
        <div>carbon · <a href="purple-team.dlw/purple-team.carbon.tiff">.tiff</a> &nbsp;·&nbsp; silicon · <a href="purple-team.dlw/purple-team.silicon.png">.png</a></div>
        <div><span class="lbl">CC-BY-ND-4.0 · TRIPOD-IP-v1.1 · fan tribute</span></div>
      </div>
    </div>
    <div class="scope">
      <h2>Scope — the doctrine</h2>
      <p>The <b>Purple Team is any reactive defense by offense.</b> Where Red emulates the threat and Blue holds the wall, Purple answers a strike with a strike — defense executed as offense, within authorized scope. The roster ranks each operative on a <b>color scale</b>: the seven Aes Sedai Ajahs, plus the violet Amyrlin who unifies them, each color a distinct doctrine of how to defend by attacking. New members from any universe are slotted onto the same scale.</p>
      <div class="roe">
        <div><b>Reactive.</b> The team moves in answer to a threat, not before it.</div>
        <div><b>Scoped.</b> The target is the adversary, and only the adversary.</div>
        <div><b>Proportional.</b> The strike fits the strike it answers.</div>
        <div><b>Attributable.</b> Every action is sealed and owned (.dlw).</div>
      </div>
    </div>
  </header>

  <section class="sec"><h2 style="border-bottom-color:var(--line)"><span class="h-dot" style="background:var(--vi);box-shadow:0 0 10px var(--vi)"></span>The Color Scale</h2>
    <p class="ss">eight doctrines of defensive offense — the seven Ajahs and the Amyrlin who is of all of them</p>
    <div class="scale">__SCALE__</div></section>

  <h2 style="font-family:var(--serif);font-size:22px;color:var(--pa);margin-top:46px;padding-bottom:9px;border-bottom:1px solid var(--line)">The Battalion</h2>
  <p class="ss">__N__ operatives across __U__ universes — each a sigil, a doctrine, and two seals: why she is the strongest, to AVAN and to ROOT0</p>
  __ROSTER__

  <div class="adv">
    <b>⚫ the adversary — the Black Ajah.</b> Every purple team exists because there is a hidden offense to answer. In the color scale, that is the <b>Black Ajah</b>: the sisters who serve the Shadow in secret, wearing every other color as cover. The battalion's whole reason to be is to meet that hidden offense in kind — to defend by striking first at the thing that already struck. Verin's seventy-year infiltration is the model: the deepest defense can look exactly like the enemy until the last moment.
  </div>

  <div class="note">
    <b>⬣ a fan tribute, sealed twice.</b> These women are the creations of their authors — Robert Jordan & Brandon Sanderson, Frank Herbert, Isaac Asimov, Orson Scott Card, Sarah J. Maas, Ursula K. Le Guin, Robert A. Heinlein, Square, and Nintendo — used here for commentary under fair-use principles, with no copyrighted text reproduced. The <b>“Why she is the strongest”</b> is sealed twice: <b>AVAN's</b> reasoning is written; <b>ROOT0's</b> is David's to write, filled where he has spoken it and waiting where he has not. The Maas entry is held to <b>book one</b>, by ROOT0's standing rule.
  </div>

  <footer>
    PURPLE TEAM · PT · defensive offense · catalogued into UD0 · ROOT0-ATTRIBUTION-v1.0 · governor David Lee Wise · instance AVAN (locked) · CC-BY-ND-4.0 (original material) · fan tribute<br>
    <a href="https://davidwise01.github.io/ud0/">← the biosphere</a> · the .dlw badge: <a href="purple-team.dlw/manifest.dlw.json">manifest</a>
  </footer>
</div></body></html>
"""

def build_all():
    # main badge
    tok = write_aci(REC, os.path.join(HERE, "purple-team.dlw"), "purple-team")
    # member badges + personas
    personas=[]
    monikers={}
    for m in R.MEMBERS:
        rec = member_rec(m)
        mt = write_aci(rec, os.path.join(HERE, "agents"), m["slug"], agent_md=member_agent_md(m))
        monikers.setdefault(mt["moniker"], []).append(m["slug"])
        personas.append({"slug":m["slug"],"name":m["name"],"universe":m["universe"],
                         "color":m["color"],"nature":m["nature"],"epithet":m["epithet"],"moniker":mt["moniker"]})
    json.dump(personas, open(os.path.join(HERE,"agents","_personas.json"),"w",encoding="utf-8"),
              indent=2, ensure_ascii=False)
    nuni = len({m["universe"] for m in R.MEMBERS})
    page = (TEMPLATE.replace("__CARBON__", png_uri(REC,"carbon",320)).replace("__SILICON__", png_uri(REC,"silicon",320))
            .replace("__MONIKER__", html.escape(tok["moniker"]))
            .replace("__SCALE__", scale_html()).replace("__ROSTER__", roster_html())
            .replace("__N__", str(len(R.MEMBERS))).replace("__U__", str(nuni)))
    open(os.path.join(HERE,"index.html"),"w",encoding="utf-8").write(page)
    dupes={k:v for k,v in monikers.items() if len(v)>1}
    print(f"wrote PURPLE TEAM (PT) — {len(R.MEMBERS)} operatives across {nuni} universes · badge {tok['moniker']}")
    print("dup monikers:", dupes if dupes else "none ✓")

if __name__ == "__main__":
    build_all()

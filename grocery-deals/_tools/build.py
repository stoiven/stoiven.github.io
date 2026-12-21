#!/usr/bin/env python3
"""Build stoiven.com/grocery-deals from editions/*.json.

Usage: python3 grocery-deals/_tools/build.py   (run from the repo root)
Writes grocery-deals/<date>/index.html for every edition and
grocery-deals/index.html = latest edition + archive.
Edition JSON: date, checked, stores[], items[{label, unit, offers[{store, price, qty, product, src(web|rcpt|est), note}]}],
not_deals[{item, store, claim, verdict}], notes.
"""
import datetime, glob, html, json, os, re, collections

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
GD = os.path.join(ROOT, "grocery-deals")
IMAGES = json.load(open(os.path.join(GD, "_tools", "images.json"), encoding="utf-8"))
SITE = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
SCENE = re.search(r'<div class="scene".*?</svg></div>', SITE, re.S).group(0)
e = html.escape

SOURCE = {
    "Costco": "my own receipts (Costco's website prices run higher than the warehouse)",
    "Target": "target.com, San Francisco West store",
    "Whole Foods": "wholefoodsmarket.com, delivery to 94102",
    "Trader Joe's": "traderjoes.com shelf prices",
    "Weee!": "weee.com, delivery to 94121",
    "H Mart": "hmart.com online shop",
    "Grocery Outlet": "my own receipts from the Geary Blvd store (no prices online)",
}

def money(x):
    return f"${x:.2f}" if x >= 0.995 else f"{round(x * 100)}¢"

def nice_date(d):
    return datetime.date.fromisoformat(d).strftime("%a %b %-d, %Y")

def analyse(ed):
    out = []
    for it in ed["items"]:
        offers = [dict(o, unit_price=o["price"] / o["qty"]) for o in it["offers"]]
        offers.sort(key=lambda o: o["unit_price"])
        best = offers[0]["unit_price"]
        winners = [o for o in offers if abs(o["unit_price"] - best) < 1e-9]
        runner = next((o for o in offers if o["unit_price"] > best + 1e-9), None)
        save = (runner["unit_price"] - best) / runner["unit_price"] * 100 if runner else 0
        out.append(dict(it, offers=offers, winners=winners, runner=runner, save=save, compared=len(offers) > 1))
    return out

def img(label, cls="ph"):
    im = IMAGES.get(label)
    if not im:
        return f'<div class="{cls} none"></div>'
    fit = ' style="object-fit:contain"' if "openfoodfacts" in im["src"] else ""
    return f'<img class="{cls}"{fit} src="{e(im["src"])}" alt="{e(label)}" loading="lazy" referrerpolicy="no-referrer">'

FLAG = {"web": "", "rcpt": '<sup title="From my receipt">R</sup>', "est": '<sup title="My receipt price, pack size assumed">E</sup>'}

def moves(ed, prev):
    """Unit-price changes vs the previous edition for the same item, store and product."""
    if not prev:
        return {}
    old = {(i["label"], o["store"], o["product"]): o["price"] / o["qty"] for i in prev["items"] for o in i["offers"]}
    out = {}
    for i in ed["items"]:
        for o in i["offers"]:
            was = old.get((i["label"], o["store"], o["product"]))
            if was:
                now = o["price"] / o["qty"]
                pct = (now - was) / was * 100
                if abs(pct) >= 1:
                    out[(i["label"], o["store"])] = dict(label=i["label"], unit=i["unit"], store=o["store"], product=o["product"], was=was, now=now, pct=pct)
    return out

def render(ed, editions, is_landing, prev=None):
    items = analyse(ed)
    mv = moves(ed, prev)
    stores = ed["stores"]
    compared = [i for i in items if i["compared"]]
    top = sorted(compared, key=lambda i: -i["save"])
    wins = collections.Counter(w["store"] for i in compared for w in i["winners"])

    tldr = "".join(
        f'<article class="deal">{img(i["label"])}<div><h3>{e(i["label"])}</h3>'
        f'<p class="big">{e(" / ".join(w["store"] for w in i["winners"]))} · {money(i["winners"][0]["unit_price"])}<small>/{e(i["unit"])}</small></p>'
        f'<p>{e(i["winners"][0]["product"])}. '
        + (f'{i["save"]:.0f}% under {e(i["runner"]["store"])} ({money(i["runner"]["unit_price"])}).' if i["save"] >= 0.5 else "A tie.")
        + '</p></div></article>' for i in top[:6])

    head = "".join(f'<th scope="col">{e(s)}</th>' for s in stores)
    rows = []
    for i in items:
        by = {o["store"]: o for o in i["offers"]}
        cells = []
        for s in stores:
            o = by.get(s)
            if not o:
                cells.append('<td class="na">—</td>'); continue
            best = i["compared"] and any(o is w for w in i["winners"])
            tip = e(o["product"] + (f' · {o["note"]}' if o["note"] else ""))
            m = mv.get((i["label"], s))
            chg = f' <i class="mv {"up" if m["pct"] > 0 else "dn"}" title="Was {money(m["was"])} last week">{"▲" if m["pct"] > 0 else "▼"}{abs(m["pct"]):.0f}%</i>' if m else ""
            cells.append(f'<td{" class=best" if best else ""} title="{tip}"><b>{money(o["unit_price"])}</b>{FLAG[o["src"]]}{chg}<span>{e(o["product"])}</span></td>')
        rows.append(f'<tr><th scope="row"><div class="it">{img(i["label"], "th")}<div>{e(i["label"])}<small>per {e(i["unit"])}</small></div></div></th>{"".join(cells)}</tr>')

    store_cards = []
    for s in stores:
        mine = [i for i in compared if any(w["store"] == s for w in i["winners"])]
        only = [i for i in items if not i["compared"] and i["offers"][0]["store"] == s]
        lis = "".join(f'<li>{img(i["label"], "mini")}<span><b>{e(i["label"])}</b> {money(next(w for w in i["winners"] if w["store"]==s)["unit_price"])}/{e(i["unit"])}</span></li>' for i in mine)
        lis += "".join(f'<li>{img(i["label"], "mini")}<span><b>{e(i["label"])}</b> {money(i["offers"][0]["unit_price"])}/{e(i["unit"])} <em>(only place I checked)</em></span></li>' for i in only)
        body = f'<ul class="sl">{lis}</ul>' if lis else '<p class="muted">Not the cheapest for anything on my list this week.</p>'
        store_cards.append(f'<section class="panel store"><h3>{e(s)} <span class="pill">{wins.get(s,0)} cheapest</span></h3><p class="muted src">Prices from {e(SOURCE.get(s,""))}.</p>{body}</section>')

    nd = "".join(f'<li><b>{e(n["item"])}</b> at {e(n["store"])}: <q>{e(n["claim"])}</q><span>{e(n["verdict"])}</span></li>' for n in ed.get("not_deals", []))

    moved = sorted(mv.values(), key=lambda m: -abs(m["pct"]))[:10]
    moves_html = ""
    if prev:
        if moved:
            lis = "".join(
                f'<li><b>{e(m["label"])}</b> at {e(m["store"])}: <span class="mvl {"up" if m["pct"] > 0 else "dn"}">{"▲ up" if m["pct"] > 0 else "▼ down"} {abs(m["pct"]):.0f}%</span> '
                f'<em>{money(m["was"])} to {money(m["now"])}/{e(m["unit"])}</em></li>' for m in moved)
            body = f'<ul class="sl moves">{lis}</ul>'
        else:
            body = '<p class="muted">Nothing I track moved by 1% or more.</p>'
        moves_html = (f'<h2 id="moves"><small>Week over week</small>What changed since {e(nice_date(prev["date"]))}</h2>'
                      f'<section class="panel">{body}<p class="muted src">Only the same product at the same store is compared, so a swapped product never shows as a price move.</p></section>')
    moves_toc = '<a href="#moves">What changed</a>' if prev else ""

    credits = "".join(
        f'<li>{e(l)}: <a href="{e(IMAGES[l]["page"])}">{e(IMAGES[l]["by"])}</a>, {e(IMAGES[l]["license"])}</li>'
        for l in [i["label"] for i in items] if l in IMAGES)

    arch = "".join(
        f'<li><a href="/grocery-deals/{d}/">{e(nice_date(d))}</a>{" · latest" if k == 0 else ""}</li>'
        for k, d in enumerate(editions))

    url = "https://stoiven.com/grocery-deals/" + ("" if is_landing else ed["date"] + "/")
    title = f"SF Grocery Price Check · {nice_date(ed['date'])}"
    return f'''<!DOCTYPE html><html lang="en" style="color-scheme:dark;background:#20392f"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title>
<link rel="icon" href="/assets/favicon.ico?v=3" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png?v=3"><link rel="icon" type="image/png" sizes="192x192" href="/assets/favicon-192.png?v=3"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v=3">
<link rel="canonical" href="https://stoiven.com/grocery-deals/{ed['date']}/">
<meta name="description" content="My San Francisco grocery staples priced across {len(stores)} stores by unit price: which store is cheapest this week, and which sales aren't really deals.">
<meta property="og:title" content="{e(title)}"><meta property="og:url" content="{url}"><meta name="theme-color" content="#20392f">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Nunito:wght@400;700&display=swap" rel="stylesheet">
<style>:root{{--bg:#20392f;--ink:#f3eedb;--soft:#cfd8c4;--title:#fff4d4;--card:rgba(24,43,36,.9);--edge:rgba(255,232,160,.18);--shadow:rgba(0,0,0,.35);--accent:#f2c25b;--accent2:#a8d6a0;--chip:rgba(255,244,212,.12);--bad:#f08a6b}}
@keyframes glow{{0%,100%{{opacity:.2}}50%{{opacity:1}}}}.ff{{animation:glow 3s ease-in-out infinite}}@keyframes tw{{0%,100%{{opacity:.25}}50%{{opacity:1}}}}.tw{{animation:tw 4s ease-in-out infinite}}@media (prefers-reduced-motion:reduce){{.ff,.tw{{animation:none}}}}
a{{color:var(--accent)}}a:focus-visible{{outline:3px solid var(--accent);outline-offset:3px}}*{{box-sizing:border-box}}html,body{{margin:0}}
body{{min-height:100vh;display:flex;flex-direction:column;color:var(--ink);font:17px/1.6 "Nunito",ui-rounded,system-ui,sans-serif;background:var(--bg);overflow-x:hidden;position:relative}}
.scene{{position:fixed;inset:0;z-index:0;pointer-events:none;background:linear-gradient(180deg,#2b4a5e 0%,#3e6a63 45%,#20392f 100%)}}.scene svg{{position:absolute;width:100%}}
main,footer{{position:relative;z-index:2}}main{{flex:1;width:100%;max-width:1060px;margin:0 auto;padding:clamp(32px,6vh,64px) 20px 56px}}
.back{{text-decoration:none;font-weight:700;font-size:15px}}
.kicker{{margin:18px 0 0;font:700 12px "Nunito";letter-spacing:.22em;text-transform:uppercase;color:var(--accent2)}}
h1{{font:600 clamp(32px,5vw,48px)/1.12 "Fraunces",Georgia,serif;margin:6px 0 0;color:var(--title);letter-spacing:-.01em;max-width:30ch}}
.lede{{color:var(--soft);max-width:64ch;margin:12px 0 0}}
nav.toc{{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 0}}nav.toc a{{font-size:13px;font-weight:700;text-decoration:none;padding:5px 12px;border-radius:999px;background:var(--chip);color:var(--ink)}}
h2{{font:600 26px "Fraunces",Georgia,serif;color:var(--title);margin:48px 0 14px}}h2 small{{display:block;font:700 12px "Nunito";letter-spacing:.2em;text-transform:uppercase;color:var(--accent2)}}
.panel{{background:var(--card);border-radius:20px;box-shadow:0 12px 34px var(--shadow);border:1px solid var(--edge);padding:20px 22px}}
.deals{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px}}
.deal{{display:grid;grid-template-columns:96px 1fr;gap:14px;align-items:start;background:var(--card);border:1px solid var(--edge);border-radius:20px;padding:16px;box-shadow:0 10px 28px var(--shadow)}}
.deal h3{{margin:0;font:600 18px "Fraunces",Georgia,serif;color:var(--title)}}.deal p{{margin:4px 0 0;font-size:14px;color:var(--soft)}}.deal .big{{font-size:17px;font-weight:700;color:var(--accent)}}.deal small{{color:var(--soft);font-weight:400}}
.ph{{width:96px;height:96px;object-fit:cover;border-radius:14px;background:#fff;display:block}}.none{{background:var(--chip)}}
.th{{width:44px;height:44px;object-fit:cover;border-radius:10px;background:#fff;flex:none}}.mini{{width:34px;height:34px;object-fit:cover;border-radius:8px;background:#fff;flex:none}}
.wrap{{overflow:auto;max-height:82vh;overscroll-behavior:contain;border-radius:20px;border:1px solid var(--edge);box-shadow:0 12px 34px var(--shadow);background:var(--card)}}
table{{border-collapse:collapse;width:100%;min-width:980px;font-size:14px}}th,td{{padding:10px;text-align:left;vertical-align:top;border-bottom:1px solid var(--edge)}}
thead th{{position:sticky;top:0;z-index:2;background:#1b3029;box-shadow:0 1px 0 var(--edge);color:var(--accent2);font-size:12px;letter-spacing:.08em;text-transform:uppercase}}
thead th:first-child{{left:0;z-index:3}}tbody th{{color:var(--title);font-weight:700;min-width:200px;position:sticky;left:0;background:#1d332b;z-index:1}}.it{{display:flex;gap:10px;align-items:center}}tbody th small{{display:block;color:var(--soft);font-weight:400;font-size:12px}}
td b{{font-size:15px}}td span{{display:block;color:var(--soft);font-size:11.5px;line-height:1.35;margin-top:2px}}td sup{{color:var(--accent);font-weight:700;margin-left:2px}}i.mv{{font:700 11px "Nunito";font-style:normal;white-space:nowrap}}i.mv.up,.mvl.up{{color:var(--bad)}}i.mv.dn,.mvl.dn{{color:var(--accent2)}}.mvl{{font-weight:700}}ul.moves em{{margin-left:auto;white-space:nowrap}}td.na{{color:rgba(207,216,196,.35)}}
td.best{{background:rgba(242,194,91,.16);box-shadow:inset 3px 0 0 var(--accent)}}td.best b{{color:var(--accent)}}
.legend{{font-size:13px;color:var(--soft);margin:10px 4px 0}}.legend sup{{color:var(--accent);font-weight:700}}
.stores{{display:grid;grid-template-columns:repeat(auto-fill,minmax(310px,1fr));gap:16px}}.store h3{{margin:0;font:600 20px "Fraunces",Georgia,serif;color:var(--title);display:flex;justify-content:space-between;align-items:center;gap:8px}}
.pill{{font:700 12px "Nunito";padding:3px 10px;border-radius:999px;background:var(--chip);color:var(--accent)}}.muted{{color:var(--soft);font-size:14px}}.src{{margin:4px 0 10px;font-size:13px}}
ul.sl{{list-style:none;margin:0;padding:0}}ul.sl li{{display:flex;gap:10px;align-items:center;padding:6px 0;border-top:1px solid var(--edge);font-size:15px}}ul.sl b{{color:var(--ink)}}ul.sl em{{color:var(--soft);font-size:13px}}
ul.nd{{list-style:none;margin:0;padding:0}}ul.nd li{{padding:12px 0;border-top:1px solid var(--edge)}}ul.nd li:first-child{{border:0}}ul.nd q{{color:var(--bad);font-weight:700}}ul.nd span{{display:block;color:var(--soft);font-size:15px}}
.reset{{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px}}.reset div{{background:var(--chip);border-radius:14px;padding:12px 14px}}.reset b{{display:block;color:var(--title)}}.reset span{{font-size:14px;color:var(--soft)}}
.notes li,.notes p{{color:var(--soft);font-size:15px}}.notes ul{{padding-left:20px;margin:6px 0}}.notes b{{color:var(--ink)}}
.credits{{font-size:12.5px;color:var(--soft);columns:2;padding-left:18px}}@media(max-width:640px){{.credits{{columns:1}}}}
ul.arch{{list-style:none;padding:0;margin:0;display:flex;flex-wrap:wrap;gap:8px}}ul.arch li{{background:var(--chip);border-radius:999px;padding:5px 12px;font-size:14px}}
footer{{text-align:center;color:var(--soft);font-size:14px;padding:20px 20px 36px}}footer a{{color:inherit}}
</style></head><body>
{SCENE}
<main><a class="back" href="/">← stoiven.com</a>
<p class="kicker">SF Grocery Price Check · {e(nice_date(ed['date']))}</p>
<h1>{e(" vs ".join(stores[:4]))} (+{len(stores)-4} more): who's actually cheapest this week</h1>
<p class="lede">The things I buy over and over, pulled from a couple of years of my own receipts, priced across the San Francisco stores I shop at and compared by unit price. Prices checked {e(ed['checked'])}.</p>
<nav class="toc"><a href="#tldr">TL;DR</a><a href="#table">Side by side</a>{moves_toc}<a href="#stores">By store</a><a href="#notdeals">Not really a deal</a><a href="#reset">When prices reset</a><a href="#how">How this works</a><a href="#archive">Past weeks</a></nav>

<h2 id="tldr"><small>TL;DR</small>Biggest wins this week</h2>
<div class="deals">{tldr}</div>

<h2 id="table"><small>Side by side</small>Every staple, every store</h2>
<div class="wrap"><table><thead><tr><th scope="col">Item</th>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>
<p class="legend">Highlighted = cheapest per unit. <sup>R</sup> = from my own recent receipt. <sup>E</sup> = my receipt price with a typical pack size assumed. Everything else is the store's own website. Hover a cell for details.{" ▲▼ = change in unit price since last week." if prev else ""}</p>

{moves_html}
<h2 id="stores"><small>By store</small>Where each store wins</h2>
<div class="stores">{"".join(store_cards)}</div>

<h2 id="notdeals"><small>Not really a deal</small>Sales that don't hold up</h2>
<section class="panel"><ul class="nd">{nd}</ul></section>

<h2 id="reset"><small>Plan your week</small>When prices reset</h2>
<div class="reset"><div><b>Safeway · Grocery Outlet</b><span>New weekly ad every Wednesday, through the next Tuesday.</span></div><div><b>H Mart · 99 Ranch</b><span>New ads start Fridays. Some 99 Ranch ads run two weeks.</span></div><div><b>Target · Whole Foods · Trader Joe's · Weee!</b><span>Prices change any day. I re-check them every Friday.</span></div><div><b>Next edition</b><span>Friday morning, with all the new ads live.</span></div></div>

<h2 id="how"><small>Method</small>How this works</h2>
<section class="panel notes"><ul>
<li><b>Unit prices, not sticker prices.</b> A 35-pack and a 12-pack only compare per can. Same for per-lb, per-oz and per-egg.</li>
<li><b>Closest match, not identical brands.</b> Each store gets its nearest version of the item. The product used is listed under each price.</li>
<li><b>Website prices</b> are for SF delivery or pickup and can differ from the shelf in store.</li>
<li><b>Costco and Grocery Outlet</b> come from my own receipts.</li></ul>
<p>{e(ed.get('notes',''))}</p></section>

<h2 id="archive"><small>Archive</small>Past weeks</h2>
<ul class="arch">{arch}</ul>

<h2><small>Credits</small>Photos</h2>
<ul class="credits">{credits}</ul>
<p class="legend">Photos from Wikimedia Commons and Open Food Facts, used under the licenses listed. Not affiliated with any store or brand.</p>
</main><footer>© 2026 Steven Cruz · <a href="/">stoiven.com</a></footer>
</body></html>'''

def main():
    eds = sorted((json.load(open(p, encoding="utf-8")) for p in glob.glob(os.path.join(GD, "editions", "*.json"))), key=lambda d: d["date"], reverse=True)
    dates = [d["date"] for d in eds]
    for k, ed in enumerate(eds):
        prev = eds[k + 1] if k + 1 < len(eds) else None
        os.makedirs(os.path.join(GD, ed["date"]), exist_ok=True)
        open(os.path.join(GD, ed["date"], "index.html"), "w", encoding="utf-8").write(render(ed, dates, False, prev))
    open(os.path.join(GD, "index.html"), "w", encoding="utf-8").write(render(eds[0], dates, True, eds[1] if len(eds) > 1 else None))
    print("built", dates)

if __name__ == "__main__":
    main()

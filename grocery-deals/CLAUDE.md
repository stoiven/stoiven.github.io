# SF Grocery Price Check (grocery-deals/)

Weekly newsletter-style page comparing unit prices of Steven's staples across Costco, Target, Whole Foods, Trader Joe's, Weee!, H Mart and Grocery Outlet. Non-commercial.

## How it works
- One JSON file per week in `grocery-deals/editions/<date>.json` is the source of truth. Fields: date, checked, stores[], items[{label, unit, offers[{store, price, qty, product, src, note}]}], not_deals[], notes.
- `src` is web | rcpt | est: where the price came from (website, Steven's receipt, or estimate). Keep it honest; never present an estimate as a web price.
- Build: `python3 grocery-deals/_tools/build.py` from the repo root. It writes `grocery-deals/<date>/index.html` per edition and `grocery-deals/index.html` (latest edition + archive). Don't hand-edit generated pages; change the JSON or build.py.
- Product photos are mapped in `_tools/images.json`.
- Costco and Grocery Outlet prices come from Steven's receipts (Monarch itemized data); the other stores from their sites. Source wording lives in the SOURCE dict in build.py.
- Weekly Friday runs open a PR for Steven to merge to publish.

## Rules
- Same theme as the home page; must work on phone AND web.
- Call out "sales" that aren't real deals in `not_deals`.

## Weekly pipeline (two scheduled tasks, both auto-approve)
1. Fri 9:59 AM PT, "Weekly SF Grocery Price Check", runs on Steven's MacBook (needs laptop awake + Claude desktop app open). Collects prices in the in-app browser, Costco from Monarch, Grocery Outlet from his receipts, and saves `<date>.json` to Google Drive: "SF Grocery Price Check" (folder 1zelKN61M1C7H9Z3bXVP2p2hJOxyrut5C) > "Weekly price data" (folder 1Ri81a_ynAKjSvDfzCnYq9-emKmpVvcmZ). Never touches GitHub. Posts only on failure.
2. Fri 1:23 PM PT, "Weekly SF grocery page build", runs in the cloud with this repo. Reads the Drive file, writes `editions/<date>.json`, runs build.py, opens PR `grocery/<date>`, notifies Steven. If no Drive file, it tells him the Mac step didn't run.
3. Steven merges the PR to publish. Nothing else is manual.
Why two tasks: a task that requires his computer can't have a GitHub repo attached, and the Mac's shell can't use his GitHub login. "How this works" doc in the Drive folder explains it in plain words.
Friday chosen because Safeway and Grocery Outlet ads reset Wednesday, H Mart and 99 Ranch on Friday.

## Where prices come from
- Target: target.com search (San Francisco West, 94121). Whole Foods: wholefoodsmarket.com/grocery/search (delivery 94102). Trader Joe's: traderjoes.com search. Weee!: weee.com search (94121). H Mart: hmart.com/<q>?_q=<q>&map=ft (online shop, mostly shelf-stable).
- Costco: Monarch transactions tagged "itemized" (his itemize skill writes receipt lines into notes). costco.com prices run higher than the warehouse, so don't use them. Some pack sizes are assumed (src "est").
- Grocery Outlet: groceryoutlet.com > Preference Center > Savings & Purchase History; each receipt is a PDF. Geary Blvd store. Prices aren't posted online.
- Not priced yet: Safeway (search API hangs in the browser), 99 Ranch (SF zips only show ship-to-home items), T&T (no SF fresh catalog). Never use third-party ad aggregators.
- Staples list came from his repeat buys in Weee!/Costco orders, Monarch itemized receipts and Grocery Outlet receipts (Dec 2026).

## Photos
- Only Wikimedia Commons or Open Food Facts images, hotlinked, with author + license in `_tools/images.json` and credited on the page. Never copy product photos from store sites. Open Food Facts packshots use object-fit:contain so labels aren't cropped.

## Layout decisions
- Modeled on Athena's Guide to Grocery: TL;DR cards, side-by-side table, by store, "Not really a deal", when prices reset, method, archive, credits.
- The table scrolls in its own box (max-height 82vh) so the store-name header and item column stay pinned.

## Current status
- (Dec 21, 2026) One edition published: 2026-12-19. Next edition: Fri Dec 25 (the tasks run every Friday).
- (Dec 21, 2026) build.py now shows week-over-week unit-price moves: ▲/▼ % chips in the table and a "What changed" section, only when a previous edition exists and for the same store + product (a swapped product never counts). First visible on the Dec 26 edition. Tested with a fake second edition; the live page is unchanged apart from CSS. Ideas next: price history sparkline per item, add Safeway.

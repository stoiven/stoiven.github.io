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

## Current status
- (Dec 21, 2026) One edition published: 2026-12-19. Next edition due Friday Dec 26.

# Retirement Planner (retirement-planner/)

Single file: `retirement-planner/index.html` (about 85 KB, self-contained). Live at stoiven.com/retirement-planner/. Page title "Retirement Planner".

## Rules
- Users' numbers stay in their browser (localStorage key `bsf-share1`). Never add a server call, analytics or anything that sends inputs out. Share links carry numbers in the URL and are sanitized by `clean()` against `DEF`/`OPT`; keep that when adding fields.
- Keep it one self-contained file unless Steven asks to split it.
- Same theme as the home page. Must work on phone AND web: no horizontal scroll at 390 / 820 / 1440 px.
- Boxes stay perfectly even: input fields in rows of 3 (1 column under 900 px); Simple and Advanced must both fill whole rows. If you add a field, balance the row count.
- Every field and control has a short description line under its label.
- Money fields show $ and commas. Dates are relative to today (the page computes the current quarter).
- Labels adapt when there are no kids or no home (classes `nokids`, `lt2`); keep empty spots hidden, not blank.
- Read the file in sections (search for what you need); don't load all of it for a small change.
- Public page ships with sample numbers only, never Steven's own figures (it started from his private Claude artifact "Retirement Balance Forecast: try your own numbers").
- Keep: "← Return" link to the home page; controls grouped in themed boxes in even columns under the full-width chart; starting-point inputs aligned in rows.
- Kids is a 0-7 slider with jokes (QUIP): 4 "(4 is a lot...)", 5 "(You think you can afford this?)", 6 "(Plopping them out left and right, huh?)", 7 "(Are you trying to form an army?)".
- Test headless with Playwright, blocking fonts.googleapis.com. Check: no page errors, rows equal height, share link round-trip, the walkthrough, and the three widths above.

## How the model works (where to look)
- `sim(o)`: quarterly simulation in today's dollars to age 90. `setFS(fs)` loads single or MFJ brackets.
- Federal tax: ordinary brackets plus `ltTax` (0/15/20% long-term gains, thresholds `LT`) and NIIT 3.8% above `NT`. Working-year gains and dividends are taxed at LTCG + 9.3% CA; dividends at 1.5% yield.
- State: `o.ca` 1 = California brackets (`CABR`/`CART`, `caTax`), 0 = no income tax, 2 = flat rate `o.sr`. Working years always use California.
- RMDs from 75 (73 if born before 1960) with the ULT table.
- ACA subsidy (`acaPct`, FPL), Medicare from 65, Social Security (own + partner, bend points, 78% payable option), Roth ladder, 59½ penalty, home buy/sell with PMI, kids/529/college, part-time work, bonds glide path.
- Monte Carlo: `runMC`, 240 seeded runs, cached in `PATHS`; the chart's "likely range" band is the 10th–90th percentile (`cur.band`).
- First-visit walkthrough card `#wiz` (6 questions) shows only when there's no saved state and no share link; `startOver()` resets and shows it again. Returning visitors see `#back-n` with a Start over link.

## Keeping tax figures current
- All yearly figures (federal and CA brackets, deductions, LTCG/NIIT thresholds, SALT cap, FPL, ACA percentages, IRA/401(k)/HSA limits, SS bend points/wage base, Medicare Part B, RMD table) live near the top of the script, with `FIGS_CHECKED` shown in "How it works".
- Scheduled task "Retirement planner tax figures check" runs Jan 24 and Nov 24 each year. It checks IRS, FTB, SSA, CMS, HHS and Covered California and opens a PR with old → new figures and sources. It never pushes to main.

## Ideas not done yet
- Full brackets for states other than California (today: none or a flat rate).
- Partner's own retirement age and separate Social Security claiming age.

## Current status
- (Dec 21, 2026) Live at commit e8b71f9 (2026 LTCG/NIIT, RMDs, other states, partner accounts, likely-range band, walkthrough, Start over). Figures checked Dec 19, 2026. No open bugs.
- A personal copy is synced to Steven's Mac at ~/Workspace/personal/retirement-forecast/retirement-planner.html. Two related Claude artifacts exist: a personal page that reads Monarch (88928004-…) and a public template (0f846a6b-…).

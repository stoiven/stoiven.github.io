# stoiven.github.io

Steven's side-project site, served at stoiven.com by GitHub Pages from `main` (CNAME + .nojekyll). One repo, one folder per mini project. Read README.md for the layout; read a project folder's own CLAUDE.md only when working in it.

## Rules
- Plain HTML, CSS and JavaScript, no build step. The only generated pages are the grocery ones.
- Every page must read well on phone AND web.
- Dark mode, night-forest look. Every project page uses the same theme as the home page (`index.html`). Do not introduce a new look.
- `grocery-deals/_tools/build.py` copies the `<div class="scene">...</svg></div>` block out of `index.html`. If you edit the home page, keep that block intact or the grocery build breaks.
- Don't commit or push unless asked. Exception: piano/ changes, Steven said (Dec 28) to push straight to main without asking. Weekly grocery runs open a PR for Steven to merge.
- Keep the home page project list and README.md in sync when a project is added or renamed.

## Setup (done, Dec 2026)
- Domain stoiven.com at Namecheap (BasicDNS). Host records: 4 A records on `@` to GitHub Pages (185.199.108-111.153), CNAME `www` to stoiven.github.io. Enforce HTTPS is on in repo Settings > Pages.
- Email: hello@stoiven.com forwards to Steven's Gmail through Namecheap's Catch-All redirect (MX = eforward*.registrar-servers.com). Gmail drops a test sent from that same Gmail, so test from another account. Replying as hello@ is not set up (would need Gmail "Send mail as").
- Claude can push here: the Claude GitHub app is installed on the stoiven account for this repo only. Steven signs in with passkeys, which don't work in Claude's built-in browser, so he does GitHub/Namecheap clicks himself.

## Home page (`index.html`)
- Order: round photo (`assets/avatar.jpg`), "Steven Cruz", "Based in San Francisco. A few things I've built and use myself. Enjoy!", icons (GitHub stoiven, LinkedIn /in/stevenkcruz/, mailto hello@stoiven.com), Projects cards, then Support last.
- Support ("Buy me a coffee"): ETH or USDC on any EVM chain (Ethereum, Base, BNB Chain, Robinhood Chain) to 0x7d1dc40218B355efFb713cf3A86811d789a4902C. The QR holds the plain address, not an `ethereum:` link. If you touch it, re-check the EIP-55 checksum and decode the QR before pushing.
- Theme "Forest Evening": dusk sky, masked crescent moon with halo, twinkling stars, dark hills and pines, pulsing fireflies, lantern gold #f2c25b, Fraunces headings + Nunito body; animations off for prefers-reduced-motion. On the planner the scene is dimmed (svg opacity .45) so text stays readable.
- Tried and rejected: plain light theme, synthwave/cyberpunk ("too much"). Ghibli-style means original painterly scenes only, never Ghibli characters or art.
- Tab icon is Steven's cat (`assets/favicon*`, `apple-touch-icon.png`), linked with `?v=3`. Bump the version when an icon changes; browsers cache tab icons hard.

## Current status
- (Dec 28, 2026) Third project added: piano/ (Piano Progress). See piano/CLAUDE.md.
- (Dec 21, 2026) Two projects live: retirement-planner, grocery-deals (first edition 2026-12-19). Last repo change: tidy into assets/, old /retirement redirect removed (planner lives at /retirement-planner/). Setup and home-page decisions from the original site-building chat saved above.

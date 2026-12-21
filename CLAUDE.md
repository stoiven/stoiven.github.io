# stoiven.github.io

Steven's side-project site, served at stoiven.com by GitHub Pages from `main` (CNAME + .nojekyll). One repo, one folder per mini project. Read README.md for the layout; read a project folder's own CLAUDE.md only when working in it.

## Rules
- Plain HTML, CSS and JavaScript, no build step. The only generated pages are the grocery ones.
- Every page must read well on phone AND web.
- Dark mode, night-forest look. Every project page uses the same theme as the home page (`index.html`). Do not introduce a new look.
- `grocery-deals/_tools/build.py` copies the `<div class="scene">...</svg></div>` block out of `index.html`. If you edit the home page, keep that block intact or the grocery build breaks.
- Don't commit or push unless asked. Weekly grocery runs open a PR for Steven to merge.
- Keep the home page project list and README.md in sync when a project is added or renamed.

## Current status
- (Dec 21, 2026) Two projects live: retirement-planner, grocery-deals (first edition 2026-12-19). Last repo change: tidy into assets/, old /retirement redirect removed.

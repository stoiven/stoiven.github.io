# Piano Progress (piano/)

Steven's piano practice page. `index.html` is plain HTML/JS and never needs editing for new data; it reads `piano/data.json` and draws everything from it.

## data.json
- `updated` (YYYY-MM-DD), `goal` {min_per_day, max_per_day}.
- `cm7` {target date, pieces[{piece, title, ready %, memorized % or null, as_of}]}: Steven's own estimates. Change only when he gives new numbers.
- `days[]`: one entry per date {date, total, sessions[{start "HH:MM" or null, minutes, pieces[{piece, minutes, guess?}]}], notes {well[], fix[]}}. Replace an entry for the same date rather than adding a second.
- Piece names must match exactly so charts group: Bach BWV 936, Kuhlau Sonatina, Chopin Raindrop, Minsky, Liebestraum, Giorno's Theme, You've Got a Friend in Me, Pretender, Scales and Hanon.
- Source of truth for the log is Steven's Google Doc "Piano Practice Log (Jamcorder)", written nightly around 10:12 PM PT by the recap on his Mac. The Mac can't push here.
- A nightly cloud scheduled task (about 11 PM PT, set up Dec 28) reads that Doc, rebuilds `days[]`, keeps `goal` and `cm7` as they are, and pushes only `piano/data.json` straight to main (Steven chose direct pushes over a daily PR). It posts only when something fails.

## Page behavior
- Real data only. The seeded sample days, banner and "Real log only" switch were removed (Dec 29); days with no log show as empty.
- Same Forest Evening theme as the home page (scene block copied in, dimmed to .45 like the planner). Session colors #35b386, #c4922a, #8a8cf2 were checked for color-blind separation on the card color.

## Current status
- (Dec 28, 2026) Page added with one real day (Dec 27, 31 min). Nightly data push from the Doc set up the same day.
- (Dec 29, 2026) Removed all sample data. Also: streak shows last played date, empty weeks hidden, phone chart labels thinned. Checked at phone width.
- (Dec 30, 2026) "Latest log entry" card now mirrors the Google Doc format (Date, Total playing time, Per piece bullets, Notes with "Fix next:" inline).

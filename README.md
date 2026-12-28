# stoiven.github.io

Side projects I've built and use myself. 🌙

**👉 Check out the live site at [stoiven.com](https://stoiven.com) to see everything.**

## Projects

| Project | What it does |
|---|---|
| [Retirement Balance Forecast](https://stoiven.com/retirement-planner/) | Plug in your own balances and watch your savings grow to retirement, then draw down to 90. Covers kids, buying a home, healthcare, Roth conversion ladders, Social Security, taxes and market stress tests. Your numbers stay in your browser. |
| [SF Grocery Price Check](https://stoiven.com/grocery-deals/) | The groceries I buy over and over, priced by unit across Costco, Target, Whole Foods, Trader Joe's, Weee!, H Mart and Grocery Outlet, with the cheapest store picked for each and a call-out for "sales" that aren't really deals. Updated weekly. |
| [Piano Progress](https://stoiven.com/piano/) | My piano practice, recorded on a Jamcorder: minutes per day and session, time on each piece, practice streak, and progress on my Certificate of Merit Level 7 pieces. Updated from my nightly practice log. |

## What's in this repo

```
index.html            home page (stoiven.com)
retirement-planner/   Retirement Balance Forecast
piano/                Piano Progress (page + data.json)
grocery-deals/        SF Grocery Price Check
  editions/           one JSON file of prices per week
  _tools/build.py     builds the weekly pages from editions/
assets/               profile photo and tab icons
CNAME                 points GitHub Pages at stoiven.com
```

Every page is plain HTML, CSS and JavaScript with no build step, except the grocery pages, which are generated with:

```
python3 grocery-deals/_tools/build.py
```

## Hosting

Served free by GitHub Pages from the `main` branch, at the custom domain stoiven.com (registered with Namecheap).

## Say hi

[hello@stoiven.com](mailto:hello@stoiven.com) · [GitHub](https://github.com/stoiven) · [LinkedIn](https://www.linkedin.com/in/stevenkcruz/)

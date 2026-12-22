---
title: build the pitch deck
ask: Build my pitch deck
description: >-
  Pitch Deck Designer. Turns the business plan into a 10-slide pitch deck in the order investors expect: title,
  problem, solution, market, competition, business model, go-to-market, team, financials, the ask. Writes ONE
  self-contained 16:9 HTML file (inline CSS, no fonts or scripts from the web, arrow-key navigation, a print
  stylesheet that saves to PDF one slide a page) in your brand colours, with real charts drawn from your numbers.
  Lints it: 35 words or fewer a slide, one idea a slide, a use of funds that adds up to the raise, and every number on
  a slide traced to your plan, model, market or competitor files. Reads seed/plan.json, writes seed/deck.html. Use
  when the user says "make my pitch deck", "turn the plan into a deck", "build the slides", "check my deck", "how many
  words a slide", or after /funder-plan.
---

# Build the pitch deck

**Needs the full install:** the scripts named here are not in this plugin. When the work needs one, tell the person it needs the full install: https://github.com/bmacbuilds/funder-skill

The Pitch Deck Designer turns the plan into the ten slides a partner flips
through in three minutes. Each slide carries one idea in a line or two, and
the numbers come from the files, not from memory: the competitors' weak
points from their own reviews, the market from sourced inputs, the unit
economics and the three years of revenue from the model, the use of funds
from the raise. The deck is a single HTML file you can open anywhere, present
with the arrow keys and print to PDF. A good deck earns a meeting; it does
not guarantee a check. Investors decide.

`<this command's folder>` below is the folder this command's files are in.

```bash
python3 "<this command's folder>/deck.py" outline               # what each slide will say, with its word count
python3 "<this command's folder>/deck.py" build                 # seed/deck.html, then the lint
python3 "<this command's folder>/deck.py" build --brand "#2F6FEB" --ink "#0E1B33" --accent "#FFB020"
python3 "<this command's folder>/deck.py" lint                  # exit 0 clean, 1 something to fix
```

Other flags: `--dir PATH` (default `./seed`), `--plan PATH`, `build --out
PATH`, `--json` on outline and lint.

## What it reads and writes

| file | what |
| --- | --- |
| `seed/plan.json` | from `/funder-plan` (after `plan.py build`): each section's `pitch` and `points`, the `tagline`, `team`, `brand` colours and the `numbers` block |
| `seed/model.json`, `seed/market.json`, `seed/competitors.json`, `seed/config.json` | read by the lint only: every number on a slide must be in one of them or in plan.json, and plan.json must not be older than model.json |
| `seed/deck.html` | `build` writes it: one file, 10 slides, 16:9 (1280 x 720), inline CSS and a few lines of plain JavaScript |

## The ten slides

| # | slide | what is on it |
| --- | --- | --- |
| 1 | Title | the name, the tagline, the raise and the instrument, the founder |
| 2 | The problem | the problem line and the competitors' review evidence ("106 of 341") |
| 3 | The solution | the solution line and up to 3 points |
| 4 | The market | the market line and TAM, SAM, SOM (the circles are not to scale), with sources |
| 5 | Competition | one card per competitor (rating, ratings, weak point) and yours |
| 6 | Business model | price, what you keep, contribution, LTV:CAC, CAC payback |
| 7 | Go to market | the line and up to 3 numbered steps |
| 8 | Team | the people in plan.json, with initials |
| 9 | Financials | revenue for years 1 to 3 as bars, breakeven month, peak burn |
| 10 | The ask | the ask line, the instrument, the use of funds as bars with shares |

Presenting: open the file in a browser. Right arrow, space or Page Down
moves on; left arrow or Page Up goes back; Home and End jump; a click on the
right or left half moves too; `#4` in the address opens slide 4; P prints.
Without JavaScript the slides simply stack. Print > Save as PDF gives one
16:9 slide a page (13.333 x 7.5 in), backgrounds included.

## The lint

- **35 words or fewer** in a slide's body. The title, the footnote and the
  page number do not count.
- **One idea a slide**: a lead of at most 2 sentences and at most 3 points.
- **The ask adds up**: the use of funds equals the raise.
- **Every number traces**: each number shown (rounded is fine: $8.5B for
  8,520,000,000, $2.23 for 2.225) is in plan.json's numbers, model.json,
  market.json, competitors.json or config.json. Years and counts of 10 or
  less are not checked.
- **Nothing missing**: no empty slide, no market, competition, business
  model, financials or ask slide without its data, no team, no stale plan.

## Steps

1. Make sure `/funder-plan` has run `plan.py build` with every check passing.
   The deck refuses a plan.json without numbers. With no plan yet, do "A
   first draft, with no plan yet" below: never make them build the plan and
   the model before they see a deck.
2. Run `deck.py outline` and read the ten slides back to the founder. Tight
   lines win: if a slide runs long, shorten the section's `pitch` or
   `points` in seed/plan.json and run `plan.py build` again.
3. Ask for the brand colours (or keep the ones in plan.json), then run
   `deck.py build`.
4. Fix everything the lint lists. Numbers are fixed at their source (the
   model, the market file), never by editing the HTML.
5. Open seed/deck.html with the founder. Offer the PDF: Print > Save as PDF.
6. Hand off: `/funder-coach` drills the questions this deck invites,
   `/funder-dataroom` files it under 02 Pitch deck, and `/funder-closer` links it
   in the outreach.

## A first draft, with no plan yet

With no `seed/plan.json`, write a first draft now: their own facts from what
they tell you, the market and the competition from the web where you can
search it.

1. Five facts carry it: what it does and for whom, the customers and the
   price today, the raise, the team, and what the money will pay for. Use
   what they already gave. With what it does, who it is for and the raise in
   hand, write at once: a missing fact is a "To fill:" line on its slide, not
   a question before the draft.
2. All ten slides. Facts about them and their business come only from them:
   the customers, the price, the team, the forecast, the use of funds. A
   figure of theirs is worked out only from their own numbers, with the sum
   shown (38 trucks × $49 = $1,862 a month).
3. **Market and Competition come from the web, where you can search it.**
   Asking for the deck is the yes: say in one line what you will look up,
   then search before you write the slides.
   - **Market:** how many of their kind of customer there are, where they
     sell ("number of <their kind of customer> in <their country>"). The
     slide gives the count, who published it and the year it is for, with
     its link. One sum is allowed, shown and named for what it is: that
     count × their own price for a year (if the page says 100,000: "100,000
     × $49 × 12 = $58.8M a year if every one paid"). Never a share they
     will win, or a growth rate you did not read.
   - **Competition:** the two or three products that do the same job, each
     with its link and its price from its own pricing page ("price not
     published" when it shows none), and the day you read it. Only what you
     read: never a weak point from memory. Why theirs wins is theirs to
     say: it stays off the slide until they tell you.
   - Under the slides, say: "Slides 4 and 5 are from search results on
     <today's date>, not from you: open each link before you present."

   With no web search, or when a search finds nothing you can link, that
   slide stays "To fill:" and nothing on it comes from memory.
4. A slide with no facts yet stays in, marked "To fill:" with the one thing
   it needs ("To fill: what the $400K pays for, in lines that add up to
   it"). Never a made-up market size, forecast, rival or use of funds. One
   "To fill:" a slide at most, and none on a slide that already says its
   idea: a problem, solution, market, competition or business model slide
   that reads whole is left whole.
5. The founder's name comes only from them: never from the account, the
   computer or an email address. With none given, the title slide says "To
   fill: your name".
6. Show the ten slides in your reply, a title and a line or two each. A
   file, where you can make one, is extra: its slides 4 and 5 carry the
   same figures, sources and links.
7. After them: say it is a first draft, name the slides still to fill, and
   ask the one question that fills the most important one. The plan and the
   model turn it into the full deck.

## If you cannot run code here

Without `deck.py`, do the lint by hand on the slides you wrote: the words in
each slide's body (35 or fewer: name the longest slide and its count), one
idea a slide, a use of funds that adds up to the raise, and every number
the person's own, worked out from theirs, or read on a page the slide
links. Give the result in one line,
labelled "checked by hand, not by the tool".

## Example: the reel

Leashly (fictional), from the reel's plan. `deck.py outline` gives:

```
 1. Leashly          12 words  Dog walks without the surprise fees. | Raising a $1.5M seed · post-money SAFE
 2. The problem      29 words  Owners pay fees on top of fees. Walkers cancel last minute. | 106 of 341 | ...
 4. The market       28 words  $158B US pet spend (2025). 71M US homes have a dog. | TAM | $8.5B | ...
 5. Competition      33 words  Pawvia: fees. Strollo: cancellations. | Pawvia | 4.9★ · 515,771 ratings | ...
 6. Business model   23 words  15% take rate. No owner fee. | $25 | a walk | $3.75 | we keep (15%) | ...
 9. Financials       27 words  Breakeven in month 29 on the seed alone. | Revenue | Year 1 | $467K | ...
10. The ask          28 words  $1.5M seed to launch in 3 cities. | Post-money SAFE | Product and engineering | ...
```

The problem slide shows Pawvia's 106 of 341 and Strollo's 81 of 324 (both made-up rivals); the market
slide TAM $8.5B, SAM $228M, SOM $22.8M; the business model $25 a walk, $3.75
kept, $2.23 contribution, 4.24x LTV:CAC, 3.37 months payback; the financials
$467K, $1.59M and $2.99M of revenue with breakeven in month 29 (May 2029) and
an $82.8K peak monthly burn; the ask $600K (40%) product and engineering,
$450K (30%) city launches, $300K (20%) marketing, $150K (10%) operations and
insurance. The lint is clean: the longest slide has 33 words.

## Rules

- No slide promises funding, returns or a valuation. The financials slide
  says the projections are the founder's own assumptions, not a forecast.
  Not investment advice.
- Every number on a slide comes from a file. Change numbers at their source.
  In a first draft with no plan, it comes from the person, or from a page
  that slide links.
- Real people on the team slide, with their real roles.
- The deck file loads nothing from the internet: it works offline and in
  any inbox preview.

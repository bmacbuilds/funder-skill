---
title: find your competitors' weak points
ask: Find my competitors' weak points
description: >-
  Competitor Scout. Finds the weak points of your competitors in their own App Store reviews: searches the App Store
  for the apps people already use for your idea, reads up to the 500 most recent reviews of each, sorts the one- and
  two-star ones into themes (fees and pricing, cancellations and no-shows, support, bugs, trust and safety, payments
  and refunds, availability), and names each rival's weak point with the evidence ("N of M recent 1-2 star reviews mention
  fees"). Writes seed/reviews/ and seed/competitors.json for the plan, the deck and the pitch coach. Use when
  the user says "who are my competitors", "find my competitors' weak points", "what do people hate about <a competitor>", "read
  their reviews", "scout the competition", "competitor research", "why do customers leave X", or at the start of a
  raise, before /funder-market.
---

# Find your competitors' weak points

**Needs the full install:** the scripts named here are not in this plugin. When the work needs one, tell the person it needs the full install: https://github.com/bmacbuilds/funder-skill

The Competitor Scout finds the gap you can win in. People who already pay a
rival tell the App Store exactly what is wrong with it, in public, every day.
This skill reads those reviews in bulk, counts what the angry ones complain
about, and turns that into one plain sentence per rival that a business plan
and a pitch deck can stand on. It reports what reviewers wrote and how often.
It never makes a complaint up, and it never calls a rival bad in general.

`<this command's folder>` below is the folder this command's files are in.

```bash
python3 "<this command's folder>/scout.py" find "dog walking"                   # the apps people find for the idea
python3 "<this command's folder>/scout.py" reviews <app id> --write             # 500 most recent -> seed/reviews/
python3 "<this command's folder>/scout.py" reviews "<app name>" --write         # a name works: it says which app it picked
python3 "<this command's folder>/scout.py" themes <app id>                      # what the 1-2 star reviews say
python3 "<this command's folder>/scout.py" compare <app id> <app id> --write    # weak points -> seed/competitors.json
python3 "<this command's folder>/scout.py" pricing <app id> --note "what its own page says the fee is" --source URL --write
python3 "<this command's folder>/scout.py" show
```

Other flags: `--pages 1..10` (50 reviews a page), `--stars 1` (one-star
only), `--by count` (the most mentioned theme instead of the gap), `--rules
FILE` (your own themes), `--country gb`, `--dir`, `--json`, `--today`,
`--offline DIR` (saved responses, for testing).

## What it reads and writes

| file / feed | what |
| --- | --- |
| iTunes Search API | `find`, and turning a name into an app id. Free, no key, not an official API |
| iTunes Lookup API | each app's rating, rating count and full name |
| customer-reviews RSS | `.../rss/customerreviews/page=N/id=APP_ID/sortby=mostrecent/json`: 50 a page, 10 pages, so the 500 most recent reviews in one country |
| `seed/reviews/<app_id>.json` | with `--write`: the reviews read (date, stars, title, text, version; no reviewer names) |
| `seed/competitors.json` | `compare --write`: one row per app with `themes`, `top_theme`, `weak_point`, `weak_point_line`, `examples`, the rating and the source. `/funder-plan`, `/funder-deck` and `/funder-coach` read it |

## How the themes and the weak point work

- **Low reviews** are the one- and two-star ones (`--stars` changes it). M in
  "N of M" is how many of those were read, N how many mention the theme.
- **Keyword rules**, on the title and the text, case-insensitive. A review can
  hit several themes. The rules are listed at the top of `scout.py`; `--rules
  FILE` adds themes for another industry (`{"key": {"label", "patterns"}}`).
- **The weak point** of each app, when you compare two or more: the theme that
  sets it apart, its share of low reviews minus the pooled share of the other
  apps. Support complaints show up for every app, so they rarely win; a
  complaint one rival gets far more than the others does. A theme needs at
  least 5% of the app's low reviews to count. With one app, or `--by count`,
  it is the most mentioned theme. The output says when the two differ.
- **Rounding.** The rating rounds half up to one decimal (4.88527 is 4.9).
  Shares are one decimal. Counts are exact.
- **Polite.** One request at a time, a one-second pause between pages, a
  20-second timeout, a User-Agent that names this project.

## Steps

Where `scout.py` cannot run, do "If you cannot run code here" below, and with
no web search either, "With no web search": the person still leaves with
something to use.

1. Ask for the idea in a few words, the way a customer would search for it.
   Run `scout.py find "<words>"` and pick the two to four real rivals (the
   most ratings, the same job). Confirm the list with the user.
2. Run `scout.py reviews APP_ID --write` for each one.
3. Run `scout.py compare APP_ID APP_ID ... --write`. Read every rival's
   weak point, its evidence line and its examples.
4. **Read the examples before you quote a theme.** Keyword rules miss
   sarcasm and catch the odd false hit. If a theme looks wrong, open
   `seed/reviews/<id>.json`, read the matching reviews and say what you saw.
5. **Read each rival's pricing page by hand.** Search for "<rival> fees" or
   "<rival> pricing", open the rival's own help or pricing page, and write
   down what it actually charges with `scout.py pricing APP_ID --note "..."
   --source URL --write`. A fee you cannot link to stays out of the plan.
6. Tell the user, per rival: the rating and rating count, the weak point,
   "N of M recent 1-2 star reviews mention it", and the pricing note with
   its link. Then say the gap in one line: what the new product does about
   it.
7. Hand off to `/funder-market` to size the market, then `/funder-model` and
   `/funder-plan`, which pull `seed/competitors.json` into the Competition
   section. `/funder-coach` turns it into the questions investors will ask.

## If you cannot run code here

`scout.py` does the reading and the counting. Without it the person still
leaves with each rival's weak point, or with the fastest way to get it.

- **With web search:** for each rival search "<rival> reviews complaints"
  and "<rival> App Store reviews", and for business software "<rival> G2
  reviews" and "<rival> Capterra reviews" too. Read what the results show.
  Per rival, in a short list: the two or three complaints that repeat, each
  with the link you read it on, and the price from the rival's own pricing
  page with its link, or "price not found". Label it "from search results,
  not counted": never "N of M", and never a rating you did not read. Then
  the gap in one line.
- **With pasted reviews or screenshots:** count by hand. Go through the
  themes (fees and pricing, cancellations and no-shows, support, bugs, trust
  and safety, payments and refunds, availability) and show "N of M pasted
  reviews mention X" for each one you find. Label it "checked by hand, not by
  the tool".

## With no web search

No web tools, or every search fails, and no reviews pasted: say nothing about
a rival from memory. No weak point, strength, feature, price, positioning or
other rival, and none as a "hypothesis" or a thing "to investigate": a guess
about a company is not a finding. The whole reply is these three things, in
under 150 words, with no table and no headings:

1. One line: "I can't read reviews here, so I won't guess what is wrong with
   <the rivals they named>."
2. The two-minute way to get them: "On each one's App Store page, open
   Ratings and Reviews, sort by Most Critical, and paste or screenshot the
   first 15 or so."
3. One question, two choices: "Which is quicker for you? 1. Paste one
   rival's low reviews. 2. Tell me what your own customers said about the
   tool they left." Their customers' words are evidence too, marked as theirs.

## Example: the reel

This is the original's own run, kept to show the output's shape. Its numbers were read on October 25, 2026, for a
made-up idea: they are not findings for anyone's idea, so never repeat them as findings. Real ones come only from
running the scout, or from reviews the person pastes.

Leashly (a made-up startup: "a dog-walking app with flat prices and a backup
walker on every walk"). On October 25, 2026 the scout read the 500 most
recent US reviews of Pawvia and of Strollo (two made-up rivals). `scout.py compare <Pawvia's app id>
<Strollo's app id> --write`:

```
Competitors: their most recent App Store reviews, 1-2 star only
  app            rating    ratings  low/read   weak point                  evidence
  Pawvia            4.9    515,771   341/500   fees and pricing            106 of 341 (31.1%)
  Strollo           4.8     67,447   324/500   cancellations and no-shows  81 of 324 (25.0%)
Weak point = the complaint that sets each app apart: its share of low reviews minus the others'.
  Strollo: the most mentioned is customer support (95 of 324), but the other apps get it about as often.
```

Pawvia's fee share is 31.1% against Strollo's 24.7%, a 6.4 point gap.
Strollo's cancellation share is 25.0% against Pawvia's 12.3%, a 12.7 point gap.
The pricing note, saved with the URL of Pawvia's own help center page, is
about its booking fees. That is Leashly's story: flat $25 walks with no surprise fees, and a backup walker
on every walk.

## Rules

- Quote counts as "N of M recent 1-2 star reviews mention X", with the
  date read. Never "everyone hates X".
- Reviews are what reviewers wrote, not facts about the company. Pricing
  claims come from the rival's own page, with its URL.
- Never copy a stranger's review into a deck or an email. Titles in the
  plan are fine as evidence; the full texts stay in `seed/reviews/`.
- Never log in to the App Store or anywhere else. These feeds are public.

## What it never does

It never invents a review, a rating or a fee, never posts a review, never
contacts a competitor or a reviewer, and never says a rival is failing. A
weak point is where customers complain most, compared with the others.

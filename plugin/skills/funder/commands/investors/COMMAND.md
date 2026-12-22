---
title: find the investors for your idea
ask: Find investors for my startup
description: >-
  Investor Finder. Researches the best investors for your idea from public sources only (the firm's own site, public
  profiles found through web search, SEC EDGAR Form D filings, the press) and ranks them by fit, 0 to 100, with the
  reasons and a source link on every row: stage, sectors, check size against your ask, geography, how recent their
  last relevant deal is, and a warm intro. Reads SEC Form D filings to see who in your space raised, how much and
  when. Writes seed/investors.json for the Closer and the Pitch Coach. Use when the user says "find investors", "who
  should I pitch", "which VCs invest in pet tech", "build my investor list", "rank these investors", "who funded
  companies like mine", "Form D", or after /funder-plan, before /funder-closer.
---

# Find the investors for your idea

**Needs the full install:** the scripts named here are not in this plugin. When the work needs one, tell the person it needs the full install: https://github.com/bmacbuilds/funder-skill

The Investor Finder builds the list you will actually email. A good list is
short and specific: people who invest at your stage, in your space, with a
check that fits your round, who did a relevant deal recently. Claude does the
research on the open web, writes one row per investor with the links it
read, and this tool ranks the rows the same way every time and says why.
Every fact keeps its source, so you can check it before you lean on it.

`<this command's folder>` below is the folder this command's files are in.

```bash
python3 "<this command's folder>/investors.py" formd --q "pet care" --since 2025-01-01      # who raised, how much, when
python3 "<this command's folder>/investors.py" import seed/research.csv                     # rows from public research
python3 "<this command's folder>/investors.py" add --name "Maya Chen" --firm "Northlight Ventures" \
    --stage seed --check 250K-1M --sectors "pet care; consumer marketplaces" --geo US \
    --last-deal "led a pet-care seed round" --last-deal-date 2026-04-13 --source URL --source URL
python3 "<this command's folder>/investors.py" rank --write                                 # fit 0-100 with reasons
python3 "<this command's folder>/investors.py" show                                         # the ranked list
python3 "<this command's folder>/investors.py" show maya-chen                               # one row, every source
```

`investors.example.md` in this folder is the format (the reel's six
investors, all fictional, with `.example` addresses). `rank` takes `--stage
--sectors --geo --ask --check` the first time, or reads them from
`seed/config.json` (`startup.stage`, `sector`, `geography`, `raise`).

## What it reads and writes

| file / feed | what |
| --- | --- |
| your research, as CSV or JSON | name, firm, role, email, stage, check, sectors, geo, last_deal, last_deal_date, sources, warm_intro, personal_line, notes |
| `seed/config.json` | your stage, sectors, geography and raise; `sec_user_agent` for SEC |
| SEC EDGAR full-text search | `efts.sec.gov/LATEST/search-index?q=...&forms=D`: Form D filings in your words and dates |
| each Form D `primary_doc.xml` | amount offered and sold, number of investors, securities (equity, SAFE, debt), date of first sale, the names and roles of officers and directors |
| `seed/investors.json` | `import` and `add` write it; `rank --write` adds `fit` and `reasons`. `/funder-closer` drafts from it, `/funder-coach` preps calls from it |
| `seed/formd.json` | `formd --write`: the filings, the links, the summary |

## How fit works

| part | points | how |
| --- | --- | --- |
| stage | 25 | they invest at your stage; 12 if one stage off (pre-seed, seed, series a, series b, growth) |
| sectors | 25 | two or more of your sectors match theirs; 15 for one. "pets" matches "pet care", "carpet" does not |
| check | 20 | their range overlaps the check you want (default 5% to 50% of the ask); 10 within a factor of 2; 0 if their smallest check is bigger than your whole round |
| recency | 15 | their last relevant deal: 15 x (1 - days ago / 730), rounded half up |
| geography | 10 | they invest where you are, or globally |
| warm intro | 5 | someone can introduce you |

Each part prints its reason, like "checks of $250K-$1M fit the $75K-$750K
you want (+20)". A row without a public source URL is refused and never
ranked.

## Rules

- **Public sources only.** The firm's own site, public Crunchbase, AngelList
  or LinkedIn pages that a web search turns up, SEC EDGAR, the press. Never
  log in anywhere, never scrape behind a login, never scrape LinkedIn: open
  what a search result shows, and nothing else.
- **A source on every row.** `import` and `add` refuse a row without an
  https link; `rank` refuses one that lost it.
- **A fit point needs the investor's own page or the press.** A stage, a
  check size, a sector or a place that only a directory or a third-party
  profile gives goes in `notes` as "a directory says", and its own column
  stays empty, so it earns no point.
- **Never collect phone numbers or home addresses.** Such columns are dropped
  with a note, and a row with a phone number in its text is refused. Use the
  email a firm publishes for pitches; the tool warns on personal-style
  addresses.
- **Form D is a lead, not a list of investors.** It names the company that
  raised, the amount, the date and its officers and directors. A director who
  is not an officer often holds an investor's board seat: look them up in the
  press. A pooled fund's Form D (a venture capital fund raising money) is an
  investor to research. Form D has no business description, so search the
  words founders put in company names.
- **SEC asks who is asking.** `sec_user_agent` in `seed/config.json` (or
  `SEC_USER_AGENT`) must be your real name and email. Without it `formd`
  refuses. It pauses between requests, far under SEC's limit.
- **No promise of a check.** A high fit means worth a careful email, nothing more.

## Steps

1. Get the startup's stage, sector, geography and raise: from
   `seed/config.json` (from `/funder-plan`) or from what they tell you. A
   stage they did not name is worked out and said ("I'll treat this as
   pre-seed unless you say otherwise"). Do not ask for a name or an email yet.
2. Research on the open web with your AI app's own web tools. Their request
   is the yes: say in one line what you will read, then read it. Search like
   "seed investors <your space>", "<firm> portfolio <space>", "angel
   investors <their city>". For each investor, write a row with the facts
   and the URLs you read. Write the `personal_line` from something real they
   did or wrote, with its source. With no web tools, or when the searches
   fail, do "With no web search" below.
3. Save the rows as CSV and run `investors.py import FILE.csv`. Fix every
   refusal (a missing source, a phone number) by fixing the research.
4. Run `investors.py rank --write` (with `--stage --sectors --geo --ask` the
   first time if the config is empty). Read the top ten with their reasons
   and check each fact you will quote.
5. Show the user the ranked list. Open it with the stage you worked out,
   when they did not name one: "I'm treating this as pre-seed: tell me if
   that's wrong." Then the fit, its reasons and the links, and for each one
   **how they take pitches** when their own site says (a form, an
   email address, an application, a fee), with its link. Close with **Be
   ready for this:** the one hard question the research invites (a funded
   rival, a check too big for the round), with its link. In a chat, a short
   list of the best five or six, not a table. Then ask which ones to approach.
6. **SEC filings come after the first list, never before it,** and only where
   `investors.py formd` can run. Offer it once the list is shown: "Want me
   to add who raised in your space from SEC filings? The SEC asks who is
   asking, so it needs your name and email." On their yes, save their own
   name and email as `sec_user_agent` (never yours, never a made-up one) and
   run `investors.py formd --q "<a word in your space>" --since <18 months
   ago>`. Who raised and how much is the comparable set, and the press
   coverage of those rounds names the investors who led them: add those
   rows and rank again. Reach EDGAR only through `investors.py formd`.
7. Hand off to `/funder-closer`, which drafts one email per approved investor
   from `seed/investors.json` and sends nothing without the user's yes. An
   investor who takes an application or a form gets no email: write what
   its own page says the form asks for, part by part, from the person's
   facts, with no opt-out line. A part they have not given is "To fill:".

## With no web search

No web tools, or every search fails: name no investor, firm, check size, score
or website. A remembered name may be wrong, closed or out of date, and they
would pitch it. Not as a "preliminary" or "unverified" list either. Give
these four things and nothing else, in under 150 words, as short lines with
no table: no types of investor to chase, no round structure, no pitch.

1. One line: "I can't search the web here, so I won't name investors from
   memory."
2. **Who fits you,** worked out only from what they gave: the stage, the
   check to look for (5% to 50% of the raise: $20K to $200K for a $400K
   round), the sectors in their own words, and the place.
3. **Three searches to run,** written out with their words in them ("angel
   investors <their city>", "pre-seed investors <their space>", "<a rival
   they named> seed round investors").
4. One question: "Paste an investor's page, or name the ones you have found,
   and I'll check each against the six fit points. Which do you have?"

An investor they name is theirs to name. Check it only against what they
paste or tell you, and add nothing about it from memory: no focus, no check
size, no address, no link. An email to it is written from their own facts,
with a marked blank where the personal line goes ("[one line on why them,
from their own site]") and the opt-out line at the end ("Not a fit? Reply
'no' and I won't follow up.").

## If you cannot run code here

Without `investors.py`, do the fit check by hand, only on rows you read on
the web or the person pasted. For each investor take the six parts of "How
fit works" and say which fit, which do not and which you could not find, each
fact with its link. A part counts only where the investor's own page or the
press backs it, with that page linked. Show the count and the parts that
count, and order the list by the count: "fits 3 of 6: stage, check, place".
What only a directory or a third-party profile says is shown as "a directory
says", with its link, and earns no point. An investor you researched stays
on the list with a low count: say what its own page does show. Label the
list "checked by hand, not by the tool: a point counts only where the
investor's own page or the press backs it". Never show a 0 to 100 fit: only
`investors.py rank` produces that number.

## Example: the reel

Leashly (made up) is raising a $1.5M seed for a US dog-walking marketplace.
The six investors are fictional too (`investors.example.md`). `investors.py
rank --stage seed --sectors "pet care; marketplaces; local services;
consumer" --geo US --ask 1.5M --today 2026-10-26 --write`:

```
Investor fit for a $1.5M seed round in US, sectors pet care, marketplaces, local services, consumer; checks of $75K-$750K wanted
  fit  name             firm                   check        stage            id
   96  Maya Chen        Northlight Ventures    $250K-$1M    pre-seed, seed   maya-chen
   93  Daniel Okafor    Harbor Seed Fund       $100K-$500K  seed             daniel-okafor
   91  Priya Raman      Kite Hill Capital      $500K-$2M    seed, series a   priya-raman
   89  Sam Whitaker     Angel investor         $25K-$100K   pre-seed, seed   sam-whitaker
   87  Elena Brooks     Bluebell Ventures      $250K-$750K  seed             elena-brooks
   85  Marcus Lee       Copperline VC          $100K-$400K  seed             marcus-lee
```

Maya's 96 is 25 (seed) + 25 (pet care, marketplaces, consumer) + 20 (her
$250K-$1M checks fit the $75K-$750K Leashly wants) + 11 (her latest pet-care
seed round, 196 days ago) + 10 (US) + 5 (a warm intro). Her personal line,
"Saw you led two pet-care seed rounds, so you know the 20% fee problem
better than anyone.", goes to `/funder-closer` with her row.

## What it never does

It never invents an investor, a deal or an email address, never guesses a
check size it did not read, never logs in, never stores a phone number or a
home address, and never contacts anyone. Not investment advice.

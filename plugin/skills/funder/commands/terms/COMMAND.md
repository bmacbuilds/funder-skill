---
title: read a term sheet
ask: Explain this term sheet or SAFE
description: >-
  Term Sheet Reader. Reads a SAFE or a term sheet in plain English, does the dilution math and flags the clauses to
  ask a lawyer about. Works out what a post-money SAFE owns at its cap and what it converts into at a priced round,
  builds a priced round's cap table with the option-pool shuffle, and scans a pasted term sheet for the traps
  (liquidation preference over 1x, participating preferred, full ratchet, redemption, cumulative dividends, board
  control, vetoes, pay-to-play, drag-along, long no-shops, exploding deadlines, vesting resets, super pro rata, MFN),
  each with a severity and a question for the lawyer. Not legal advice. Writes seed/terms/ with --write. Use when the
  user says "read this term sheet", "is this a good deal", "what does this SAFE mean", "how much do I own after", "how
  much dilution", "what's the option pool shuffle", "any red flags in this", or when an investor sends terms after a
  /funder-closer call.
---

# Read a term sheet

**Needs the full install:** the scripts named here are not in this plugin. When the work needs one, tell the person it needs the full install: https://github.com/bmacbuilds/funder-skill

The Term Sheet Reader is for the day an investor says yes and sends paper.
It does two jobs. First the arithmetic: what a SAFE really owns, what a
priced round does to the cap table, and how much of "the valuation" is
quietly paid by the founders through a bigger option pool. Then the reading:
it walks through the document and flags the clauses founders most often
regret, in plain words, with the exact question to put to a lawyer.

**Not legal advice, and not investment advice.** It is arithmetic and a
keyword reader. A startup lawyer should read every document before the user
signs anything, and the scanner only flags clauses it knows. Every answer with
numbers ends with this line, word for word: "This is arithmetic, not legal,
financial or investment advice: have a startup lawyer read it before you sign."
Which of the cap or the discount wins at a round is what `terms.py` printed for
that round, never your own reasoning.

`<this command's folder>` below is the folder this command's files are in.

```bash
python3 "<this command's folder>/terms.py" safe --investment 500k --cap 10m                      # 5.00% at the cap
python3 "<this command's folder>/terms.py" safe --investment 500k --cap 10m --other 1m@10m       # the whole SAFE round
python3 "<this command's folder>/terms.py" safe --investment 500k --cap 10m --discount 20 --round-pre 24m --round-raise 6m --pool 10
python3 "<this command's folder>/terms.py" round --pre 6m --raise 1.5m --pool 10 --shares 7000000
python3 "<this command's folder>/terms.py" round --pre 24m --raise 6m --pool 10 --cap-table seed/terms/cap-table.json
python3 "<this command's folder>/terms.py" scan term-sheet.txt                                  # exit 3 = a high flag
```

Amounts: `500k`, `1.5m`, `$1,500,000`. Percentages: `20` or `20%`. A SAFE:
`[name=]investment[@cap][:discount]`, like `Northlight=500k@10m` or
`250k@8m:20`. Add `--write` to save `seed/terms/safe.json`,
`seed/terms/round.json` or `seed/terms/scan-<name>.md`; `--json` on scan. Then say, word for word and with nothing
added inside it: "These are on a cloud computer, not on yours: `seed/terms/`. To keep them, download them if your
app offers it, or copy the text: I can show any of them here in full." (or "may not be on your computer" in its
place, as the main page says; one of the two, never both).

Each SAFE's kind, pre-money or post-money, comes from the person: one they did not name is asked about, as the
message's one question, before any number. Never assume it.

## What it reads and writes

| file | what |
| --- | --- |
| a term sheet or SAFE as text | for `scan`: paste the PDF's text into a .txt file first |
| `--cap-table FILE.json` | optional; write it as `seed/terms/cap-table.json`, never in a scratch folder: `{"holders": [{"name", "shares"}], "pool_unissued", "safes": [{"name", "investment", "cap", "discount"}]}`. Options already granted, exercised or not, are a line in `holders` (such as `{"name": "Options granted", "shares": 300000}`); `pool_unissued` is only the part of the pool not yet granted. Write it as `seed/terms/cap-table.json` in their working folder, never in a scratch or temporary folder. To show what the new SAFE alone costs, run `safe` a second time with only the earlier SAFEs, and take every "before" figure from that run's table: never work one out by hand. `safe` and `round` both count the SAFEs it lists (a SAFE also given on the command line is refused), and `safe` shows each holder before and after they convert |
| `seed/terms/safe.json`, `round.json` | with `--write`: every input and every number shown |
| `seed/terms/scan-<name>.md` | with `--write`: the flags, the excerpts and the questions |

## The method

- **Post-money SAFE** (Y Combinator's standard form). Ownership at the cap =
  investment / post-money cap. It converts at the lower of the cap price
  (cap / company capitalization: every share, option, the unissued pool and
  all converting SAFEs, but not the new money or a pool top-up made for the
  round) and the discount price (the round price x (1 - discount)). With
  post-money caps, every extra SAFE dilutes the founders, not the other SAFE
  holders.
- **A pre-money SAFE, or one that does not say.** All of the SAFE math here is
  for post-money SAFEs. A pre-money SAFE's cap leaves out the SAFE money and the
  other SAFEs, so it owns less at its cap than the post-money math shows, and
  each new SAFE dilutes the earlier ones too. If the SAFE says pre-money, say
  so and do not run `safe` on it as if it were post-money. If it does not say,
  ask them to look: a post-money SAFE calls its cap the "Post-Money Valuation
  Cap", and its definition of "Company Capitalization" counts the SAFEs.
- **Priced round.** Price per share = pre-money / fully diluted pre-money
  shares, where that count already includes the converted SAFEs and the new
  pool. The pool target is the unissued pool as a share of the post-money
  count. That is the option-pool shuffle: the pool is carved out before the
  money comes in, so only existing holders pay for it. The tool prints the
  effective pre-money (pre-money minus the pool top-up at the round price).
- The math is exact (fractions), and each holder's shares are rounded down to
  whole shares at the end. The totals are those whole shares added up, in the
  printout and in the saved file alike. Real documents round the price first;
  expect a few shares of drift from them.
- **The scanner** splits the text into clauses and flags, by rules: a
  liquidation preference over 1x, participating preferred (capped or not),
  full-ratchet or narrow-based anti-dilution, redemption rights, cumulative
  dividends, investor control of the board (it counts the seats), protective
  provisions that reach into the budget, hiring or debt, pay-to-play, a
  drag-along the preferred alone can trigger, a no-shop over 30 days (60 or
  more is high), a deadline of 48 hours or less, a founder vesting reset,
  super pro rata, MFN, and a new pool counted in the pre-money. Severity is
  high (push back), medium (understand it, likely negotiate) or low (common,
  know it). The standard versions (1x non-participating, broad-based weighted
  average, no redemption, founder board majority, a 30-day no-shop) are listed
  as standard.

## Steps

1. Ask for the document and the numbers (the raise, the valuation or cap,
   the pool, the current shares). For a PDF, extract the text into a .txt.
2. `terms.py scan FILE`. Read every flag back in plain words: what it means,
   then the question for the lawyer. Never tell the user a clause is fine to
   sign; say what is standard and what is not.
3. Run the math: `safe` for a SAFE (with `--other` for the rest of the round),
   `round` for a priced round. Show the founders' percentage before and after
   and the effective pre-money. Try the counter-offer too, so the user sees
   what each ask is worth: the pool 5 points smaller (10% for a 15% ask) and
   sized to their hiring plan for the next 18 months, and the cap or pre-money
   10% and 20% higher. These are sizes to compare, not what to ask for.
4. Write the questions into a short list for the lawyer. Recommend a startup
   lawyer before signing, every time.
5. Hand off: /funder-dataroom for the confirmatory diligence that follows a
   signed term sheet (`share-list --stage after`), and /funder-updates to keep
   the other investors posted. A SAFE on its own usually has no confirmatory
   diligence: once it is signed, it goes in the data room's `08 Cap table`
   folder with the updated cap table (`dataroom.py check --stage after` shows
   what that folder needs), and an investor who asks for documents before
   signing gets `share-list --stage before`.

## Example: the reel

Leashly (fictional) raises its $1.5M seed. As post-money SAFEs at an
illustrative $10M cap, `safe --investment 500k --cap 10m --name Northlight
--other 1m@10m` shows Northlight's $500,000 owning 5.00% at the cap, the whole
$1.5M owning 15.00%, and the founders keeping 85.00% before the next round.

Priced instead, at $6M pre-money with a 10% pool: `round --pre 6m --raise 1.5m
--pool 10 --shares 7000000` gives $0.7500 a share, 2,000,000 new shares for the
investors (20.00%), a 1,000,000-share pool (10.00%), and the founders at
70.00%. The pool's $750,000 comes out of the founders' side: the effective
pre-money is $6,000,000 - $750,000 = $5,250,000.

A tough (synthetic) term sheet with a 2x participating preference, a full
ratchet, investor board control, a 60-day no-shop and a 48-hour deadline comes
back with 11 high flags; the founder-friendly version comes back with standard
terms and two low notes.

## What it never does

- Never says "sign it", never calls a term sheet good or bad overall.
- Never presents its math as the official cap table: the company's lawyer and
  cap-table records are the source of truth.
- Never treats a clause it did not flag as safe. Not legal advice; not
  investment advice.

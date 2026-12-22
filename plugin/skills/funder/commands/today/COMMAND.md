---
title: run today's investor round
ask: Today's investor round
description: >-
  Funder Today. Each morning of a raise: the emails approved and waiting to go, the drafts waiting for your yes,
  the investors who replied and are waiting on you (with their words), the follow-ups due, and today's investor
  calls, on one page, Funder Today, with the last 8 days below. Every email still goes out on the batch yes, from
  your own mail. Use when the user says "today's investor round", "what do I do today for the raise", "Funder
  Today", "who do I email today", or every morning of a raise.
argument-hint: "[round | page]"
---

# Today's investor round

**Needs the full install:** the scripts named here are not in this plugin. When the work needs one, tell the person it needs the full install: https://github.com/bmacbuilds/funder-skill

One round a day, on one page. The helper is `today.py`, beside this file, with nothing installed. It decides
nothing itself: who is due, what is approved and what went all come from `/funder-closer`'s own rules, read from
`seed/pipeline.json` and the drafts in `seed/outreach/`. It never sends, never approves and never records a send.

## 1. Who is due today

Where their mail is connected, sort new replies first, as `/funder-closer` says (`closer.py inbox`, then `--write`
on their yes). Then:

`python3 "<this command's folder>/today.py" round`

It prints the emails approved and not sent, the drafts waiting for a yes, the replies they owe (with the
investor's words), the follow-ups due, and today's calls, then a line of counts. Say that line word for word, before
you draft anything. After drafting, run `round` again and say its new line word for word: never count them yourself. On a day that is not a business day it says so, and nothing goes out that day.

## 2. Draft what is due

- **Follow-ups due:** `closer.py followup --due`, as `/funder-closer` says. Each one adds one new, true thing or
  none; never a number, a name or a result they did not give you.
- **Replies they owe:** ask first whether to answer now. On a yes, write the reply to the investor's words in
  `seed/outreach/<id>-reply.txt` (never a scratch folder) and `closer.py reply --body-file` it, as `/funder-closer`
  says. A time they offered goes to `closer.py book`.

Ask one thing per message and wait for the answer: each reply's "answer now?", then the batch's yes, then (at the
first round) the page question. Never two in one message, and never an offer of a scheduled task beside another
question.

## 3. The page

`python3 "<this command's folder>/today.py" page` builds `seed/Funder Today.html`: Approved, to send (each email
in full, Copy email and Open email side by side), Waiting for your yes (each draft in full, with no send button),
Your turn (each reply in their words), Follow-ups due, Calls today, Sent, and the last 8 days, each with a check
box for their own mark. An email moves to Sent only when the pipeline has that send: the page reads it, so it is
never marked by hand. A draft changed after it was written or approved stops the page at the top, and is shown
again before it goes anywhere.

| Where they are | The page |
|---|---|
| An app that can publish a page and update it by its link | Ask once, at the first round: "Want Funder Today as a private page you can open on your phone, updated each time?" Only on that yes, publish it, private, titled "Funder Today", and keep its link in `seed/today-page.txt`; later rounds publish to that same link. Without that yes, the file. |
| An app that can run code but not publish pages | The file. |
| A chat with no code | Today's round in the chat as the page would show it. |

## 4. The yes, then sending

The drafts go to them as `/funder-closer` shows a batch: run `closer.py batch` for its batch id, then
`python3 "<this command's folder>/today.py" show` and copy its output into your own message, every email in full:
they never see a tool's output, so never "shown above", never only the first, never "I'll show it later". Then the
question "Send these N emails from your Gmail? Reply yes or no." Their reply goes to `closer.py approve`, word for
word. Only then do the emails go, one by one, from their own mail (the Gmail connector, where the app asks again
for each, or they copy each one and send it themselves and tell you when it went), and `closer.py log --event
sent` records each: `--thread-id` only with the id their Gmail connector returned for that send, and with no
connector, none at all, never a made-up one. Build the page again after the sends, so they move to Sent.

**Every morning, on its own.** Where their app runs scheduled tasks, offer once to set one up: a weekday task that
runs the round, drafts what is due and builds the page. A scheduled run never approves and never sends, because
nobody is there to say yes. Set it up only on their yes.

## Where the files are, word for word

The first time you make a file in a conversation (the page, a draft), and again when you hand the finished work
over, unless you know it is on their own computer, say exactly:
"These are on a cloud computer, not on yours: `<the folder>`. To keep them, download them if your app offers it, or
copy the text: I can show any of them here in full." In between, the file's name is enough. Name the file first
("I saved the page as `seed/Funder Today.html`."), and give the folder by its short name (`seed`). A folder under
`/tmp`, or one you cannot place, gets "These may not be on your computer: `seed`." as the first sentence instead.

## Never

- Never send, approve or record a send without their yes to that batch.
- Never mark anything sent on the page by hand: the pipeline says what went.
- Never draft for an investor the closer's rules stop (a pass, an opt-out, a bounce, 3 touches, a reply).
- Never add a number, a date, a name or a result that a tool did not print or they did not tell you. Investors
  decide; nothing here promises a check.

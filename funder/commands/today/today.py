#!/usr/bin/env python3
"""Funder Today: the day's investor round, and its page. Everything on it is read from seed/pipeline.json and the
drafts the closer command wrote, with the closer command's own rules: nothing here decides who is due, and nothing
here writes to the pipeline. It never sends, never approves and never records a send: a batch still goes out on the
founder's own yes, and `closer.py log --event sent` records it. An email shows as sent once the pipeline has it.

    python3 today.py round [--dir seed] [--today YYYY-MM-DD]     today's work, as JSON
    python3 today.py show  [--dir seed] [--today YYYY-MM-DD]     every draft waiting for a yes, in full, for the batch
    python3 today.py page  [--dir seed] [--today YYYY-MM-DD]     Funder Today, written to seed/Funder Today.html
"""
from __future__ import annotations

import argparse
import datetime
import importlib.util
import json
import os
import sys
from pathlib import Path
from urllib.parse import quote

sys.dont_write_bytecode = True        # never leave a __pycache__ in the skill's own folder
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import today_page  # noqa: E402  (the one Today page design, beside this file)

D = datetime.date
DAYS_KEPT = 8
TITLE = "Funder Today"


def _load_closer():
    path = HERE.parent / "closer" / "closer.py"
    if not path.exists():
        sys.exit("Funder Today needs the closer command next to it (closer/closer.py).")
    spec = importlib.util.spec_from_file_location("funder_closer", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


C = _load_closer()


def _kind(kind: str, n: int) -> str:
    return {"intro": "first email", "reply": "your reply"}.get(kind, "follow-up %d" % max(1, n - 1))


def _draft(seed: str, rec: dict) -> dict:
    d = rec["draft"]
    msg, _ = C.read_eml(seed, d["file"])
    return {"id": rec["id"], "name": rec.get("name", ""), "firm": rec.get("firm", ""), "email": rec.get("email", ""),
            "kind": _kind(d["kind"], d.get("n", 1)), "subject": str(msg["Subject"] or d.get("subject") or ""),
            "body": C.eml_body(msg)}


def _excerpt(rec: dict) -> tuple[str, str]:
    last = (C.in_touches(rec) or [{}])[-1]
    return last.get("excerpt", ""), last.get("date", "")


# ── today's work ─────────────────────────────────────────────────────────────────────────────────────────────────────
def round_(seed: str, today: D) -> dict:
    """Today's work, read from the pipeline with the closer command's own rules."""
    cfg = C.load_config(seed)
    rules = C.outreach_rules(cfg)
    sender = C.sender_of(cfg)
    pipe = C.load_pipe(seed)
    d = today.isoformat()
    out = {"date": d, "business_day": C.is_workday(today, rules),
           "next_business_day": C.next_workday(today, rules).isoformat(), "approved": [], "changed": [],
           "drafted": [], "your_turn": [], "due": [], "calls": [], "sent": []}
    for rec in pipe["investors"]:
        st = rec.get("status")
        draft = rec.get("draft") or {}
        base = {"id": rec["id"], "name": rec.get("name", ""), "firm": rec.get("firm", ""), "email": rec.get("email", "")}
        if draft.get("state") == "approved":
            try:
                row = C.outbox_row(seed, rec, sender)
                out["approved"].append({**base, "kind": _kind(row["kind"], row["touch"]), "subject": row["subject"],
                                        "body": row["body"]})
            except C.CloserError as e:
                out["changed"].append({**base, "why": str(e)})
        elif draft.get("state") == "drafted":
            try:
                out["drafted"].append(_draft(seed, rec))
            except C.CloserError as e:
                out["changed"].append({**base, "why": str(e)})
        elif st in ("replied", "interested") and C.in_touches(rec):
            words, when = _excerpt(rec)
            out["your_turn"].append({**base, "their_words": words, "replied": when,
                                     "label": ", ".join(rec.get("labels") or [])})
        nd = C.next_due(rec, rules)
        if nd is not None and nd <= today and not draft:
            out["due"].append({**base, "followup": len(C.out_touches(rec, C.COLD)), "of": rules["max_touches"] - 1,
                               "due": nd.isoformat()})
        call = rec.get("call") or {}
        if str(call.get("local", ""))[:10] == d and st not in C.TERMINAL:
            out["calls"].append({**base, "at": call["local"][11:16], "tz": call.get("tz", ""),
                                 "link": call.get("link") or ""})
        for t in C.out_touches(rec):
            if t.get("date") == d:
                out["sent"].append({**base, "kind": _kind(t.get("kind", ""), t.get("n", 1)),
                                    "subject": t.get("subject", "")})
    out["calls"].sort(key=lambda c: c["at"])
    return out


def show(r: dict) -> str:
    """Every draft waiting for a yes, in full: what the person reads before the batch question, so none is left out."""
    if not r["drafted"]:
        return "No drafts are waiting for a yes."
    out = [f"{len(r['drafted'])} email{'' if len(r['drafted']) == 1 else 's'} waiting for your yes, each in full:"]
    for i, x in enumerate(r["drafted"], 1):
        out += ["", f"{i}. To: {x['name']} <{x['email']}>, {x['firm']} ({x['kind']})", f"Subject: {x['subject']}", "",
                x["body"]]
    return "\n".join(out)


def _sent_on(seed: str, pipe: dict, day: str) -> list:
    rows = []
    for rec in pipe["investors"]:
        for t in C.out_touches(rec):
            if t.get("date") != day:
                continue
            text = ""
            if t.get("file") and os.path.exists(os.path.join(seed, t["file"])):
                try:
                    text = C.eml_body(C.read_eml(seed, t["file"])[0])
                except (C.CloserError, ValueError):
                    text = ""
            rows.append({"name": rec.get("name", ""), "firm": rec.get("firm", ""), "email": rec.get("email", ""),
                         "kind": _kind(t.get("kind", ""), t.get("n", 1)), "subject": t.get("subject", ""),
                         "text": text})
    return rows


def _replies_on(pipe: dict, day: str) -> int:
    return sum(1 for rec in pipe["investors"] for t in C.in_touches(rec) if t.get("date") == day)


# ── the page ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def _long(d: str) -> str:
    x = D.fromisoformat(d)
    return f"{x:%a} {x:%b} {x.day}, {x.year}"


def _mail(email: str, subject: str = "") -> str:
    return f"mailto:{email or ''}" + (f"?subject={quote(subject)}" if subject else "")


def _zone(tz: str) -> str:
    """America/New_York reads New York: the short name fits beside the investor's on a phone."""
    return tz.rsplit("/", 1)[-1].replace("_", " ")


def _who(x: dict) -> str:
    return ", ".join(p for p in (x.get("name"), x.get("firm")) if p)


def page_doc(seed: str, today: D) -> dict:
    r = round_(seed, today)
    pipe = C.load_pipe(seed)
    d = r["date"]
    banner = None
    if r["changed"]:
        banner = {"tone": "stop", "text": "%d draft%s changed after it was written or approved: Funder shows it again "
                                          "before it goes anywhere." % (len(r["changed"]), "" if len(r["changed"]) == 1 else "s")}
    elif not r["business_day"]:
        banner = {"tone": "accent", "text": "Today is not a business day: nothing goes out. Next business day: %s."
                                            % _long(r["next_business_day"])}

    def card(x: dict, n: int, buttons: bool) -> dict:
        return {"day": d, "n": n, "title": x["name"], "tag": x["firm"], "meta": [x["kind"], x["subject"]],
                "text": x["body"], "copy": "Copy email" if buttons else None,
                "open": {"label": "Open email", "href": _mail(x["email"], x["subject"])} if buttons else None,
                "done": False}

    approved = [card(x, i, True) for i, x in enumerate(r["approved"], 1)]
    drafted = [{**card(x, i, False), "open": None, "mark": "waits for your yes"}
               for i, x in enumerate(r["drafted"], len(approved) + 1)]
    turn = [{"day": d, "title": x["name"], "tag": x["firm"],
             "meta": [x["label"] or "replied", ("replied %s" % _long(x["replied"])) if x["replied"] else ""],
             "quote": x["their_words"], "text": "Your reply is next: Funder drafts it for your yes.",
             "copy": None, "open": None, "href": _mail(x["email"]), "done": False}
            for x in r["your_turn"]]
    days = [(today - datetime.timedelta(days=k)).isoformat() for k in range(1, DAYS_KEPT)]
    past = []
    for day in days:
        rows = _sent_on(seed, pipe, day)
        replies = _replies_on(pipe, day)
        if not rows and not replies:
            continue
        past.append({"day": day, "label": f"{_long(day)}: {len(rows)} sent, {replies} "
                                          f"repl{'y' if replies == 1 else 'ies'}",
                     "rows": [{"title": _who(x), "href": _mail(x["email"], x["subject"]), "text": x["text"],
                               "status": f"{x['kind']} sent", "done": True} for x in rows]})
    return {
        "title": TITLE,
        "date": _long(d),
        "counts": [[len(r["approved"]), "to send"], [len(r["drafted"]), "for your yes"],
                   [len(r["your_turn"]), "replies"], [len(r["sent"]), "sent"]],
        "banner": banner,
        "sections": [
            {"heading": "Approved, to send", "items": approved,
             "note": "You said yes to these. Each goes from your own mail; Funder records it once it went.",
             "empty": "Nothing approved and waiting."},
            {"heading": "Waiting for your yes", "items": drafted,
             "note": "Funder shows these as one batch in the chat. Nothing goes before your yes.",
             "empty": "No drafts waiting."},
            {"heading": "Your turn", "items": turn, "empty": "No investor is waiting on a reply from you."},
            {"heading": "Follow-ups due", "items": [
                {"row": True, "day": d, "title": _who(x), "href": _mail(x["email"]),
                 "right": f"follow-up {x['followup']} of {x['of']}", "done": False} for x in r["due"]],
             "empty": "No follow-ups due today."},
            {"heading": "Calls today", "items": [
                {"row": True, "day": d, "title": _who(x), "href": x["link"] or _mail(x["email"]),
                 "right": f"{x['at']} {_zone(x['tz'])}".strip(), "done": False} for x in r["calls"]],
             "empty": "No calls today."},
            {"heading": "Sent", "items": [
                {"row": True, "day": d, "title": _who(x), "href": _mail(x["email"], x["subject"]),
                 "right": f"{x['kind']} sent", "done": True} for x in r["sent"]],
             "empty": "Nothing sent yet today."},
        ],
        "past": {"heading": f"The last {DAYS_KEPT} days", "days": past},
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("round", "show", "page"):
        s = sub.add_parser(name)
        s.add_argument("--dir", default="seed", help="the seed folder (default ./seed)")
        s.add_argument("--today", default="", help="YYYY-MM-DD (default: today on this computer)")
        if name == "page":
            s.add_argument("--out", type=Path, default=None, help="default: <seed>/Funder Today.html")
    args = ap.parse_args(argv)
    try:
        today = C.parse_day(args.today) if args.today else D.today()
    except C.CloserError as e:
        print(f"today.py: {e}", file=sys.stderr)
        return 2
    if not os.path.exists(C.pipe_path(args.dir)):
        print(f"No pipeline at {C.pipe_path(args.dir)}: Funder's closer drafts the first emails "
              "(closer.py draft) and starts it.", file=sys.stderr)
        return 2
    try:
        if args.cmd == "round":
            r = round_(args.dir, today)
            print(json.dumps(r, indent=1, ensure_ascii=False))
            print(f"{len(r['approved'])} approved to send, {len(r['drafted'])} waiting for a yes, "
                  f"{len(r['your_turn'])} repl(ies) you owe, {len(r['due'])} follow-up(s) due, "
                  f"{len(r['calls'])} call(s) today, {len(r['sent'])} sent today"
                  + ("" if r["business_day"] else "; not a business day"), file=sys.stderr)
            return 0
        if args.cmd == "show":
            print(show(round_(args.dir, today)))
            return 0
        out = args.out or Path(args.dir) / "Funder Today.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(today_page.render(page_doc(args.dir, today)), encoding="utf-8")
        print(f"{TITLE}: {out}")
        return 0
    except C.CloserError as e:
        print(f"today.py: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

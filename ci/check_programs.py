#!/usr/bin/env python3
"""Gate for the community programs list (data/programs/programs.yaml).

The list holds facts from each program's own pages, each with the page it was read on.
This script makes sure it stays that way:

  * only the allowed fields exist, so no member list, photo or contact field can slip in
    (a field it does not know is an error);
  * every kind, status, topic, audience tag and cost is one the page knows how to show;
  * every fact (what it offers, who can join, how people are chosen) has its own https
    link, and a quote is short;
  * every entry has at least one source, a link to the program, and the day it was checked,
    which is not in the future;
  * a program that is paused, ended, unclear or whose window closed says why, in a status note;
  * a window's opens and closes dates are real dates, in order (the site works out the shown
    status from them every day, so a closed window does not keep saying "open");
  * every source says whether its page could be read as text; an entry none of whose pages
    could be read is "unclear" and says so, and only a "not stated" points to an unread page;
  * nothing links to LinkedIn, Meetup or Eventbrite, or names their addresses in the text: we do
    not open those pages with an AI agent;
  * no en or em dashes, in the entries or in the labels, the house style.

Warnings (they do not fail the build):

  * an entry was last checked more than 120 days ago;
  * an entry holds an email address (a program's generic address is fine; a person's is not).

What it cannot check: whether a fact is true, or whether a name is a person's. Those stay
human checks before a merge. Quotes are compared with the program's pages when the list is
built, not here, because CI does not fetch pages.

Every rule has an id. The self-test plants one case per rule in a clean entry and fails if a
case does not trip exactly its rule, if a rule has no case, or if the clean entry trips anything.

Usage:
  ci/check_programs.py [FILE]       # default: data/programs/programs.yaml
  ci/check_programs.py --self-test
"""
import copy
import datetime
import os
import re
import sys

try:
    import yaml
except ImportError:  # pragma: no cover - CI installs pyyaml
    sys.exit("check_programs.py needs PyYAML: python3 -m pip install pyyaml")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DEFAULT_FILE = os.path.join(ROOT, "data", "programs", "programs.yaml")

RULES = {
    "top-fields": "the file has only the known top-level fields",
    "item-fields": "an entry has only the known fields",
    "required": "an entry has every required field",
    "id": "ids are kebab case and unique",
    "kind": "kind is one of the listed kinds",
    "status": "status is one of the listed statuses",
    "status-note": "a paused, ended, unclear or closed program says why in status_note",
    "topic": "every topic has a label",
    "for": "every audience tag has a label",
    "cost": "cost is free, paid or not stated",
    "fact": "every fact has text and its own https link, and only text, quote and url",
    "quote": "a quote is at most 30 words",
    "url-https": "every link is https",
    "blocked-host": "no link to LinkedIn, Meetup or Eventbrite",
    "sources": "every entry has at least one source with an https link",
    "checked-on": "checked_on is a real date and not in the future",
    "dash": "no en or em dashes",
    "text": "what, audience and when are filled in",
    "when-dates": "when has only text, url, opens, closes and repeats; opens and closes are real dates, closes not before opens; repeats is true or false",
    "apply": "apply is a mapping with only how, url, quote and quote_url",
    "source-fields": "a source has only url, what and read, and read is true or false",
    "unread": "an entry with no readable source is unclear with a note; only a 'not stated' fact points to an unread page",
    "label-dash": "no en or em dashes in the labels of kinds, statuses, topics, audiences and costs",
    "blocked-text": "the text does not name a LinkedIn, Meetup or Eventbrite address",
}
TOP_FIELDS = {"schema_version", "kinds", "kind_notes", "statuses", "status_order", "topics", "for", "costs", "items"}
ITEM_FIELDS = {"id", "name", "owner", "kind", "status", "status_note", "topics", "for", "audience", "regions",
               "cost", "cost_note", "url", "what", "offers", "criteria", "selection", "apply", "when", "term",
               "size", "checked_on", "second_check", "sources"}
REQUIRED = ["id", "name", "owner", "kind", "status", "topics", "audience", "cost", "url", "what", "when",
            "checked_on", "sources"]
BLOCKED = re.compile(r"(^|\.)(linkedin\.com|lnkd\.in|meetup\.com|meetu\.ps)$|(^|\.)eventbrite\.")
BLOCKED_TEXT = re.compile(r"\b(linkedin\.com|lnkd\.in|meetup\.com|meetu\.ps|eventbrite\.[a-z]{2,}(\.[a-z]{2})?)\b", re.I)
DASH = re.compile("[\u2013\u2014]")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")


class Report:
    def __init__(self):
        self.errors, self.warnings = [], []

    def err(self, rule, msg):
        if rule not in RULES:
            raise KeyError(rule)
        self.errors.append((rule, msg))

    def warn(self, msg):
        self.warnings.append(msg)


def as_date(v):
    if isinstance(v, datetime.date):
        return v
    try:
        return datetime.date.fromisoformat(str(v))
    except ValueError:
        return None


def host_of(url):
    m = re.match(r"https?://([^/?#]+)", url or "")
    return (m.group(1).lower() if m else "").split(":")[0]


def check_url(url, where, r):
    if not isinstance(url, str) or not url.startswith("https://"):
        r.err("url-https", f"{where}: link is not https: {url!r}")
        return
    if BLOCKED.search(host_of(url)):
        r.err("blocked-host", f"{where}: link to a site we do not open with an AI agent: {url}")


def walk_strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for v in x.values():
            yield from walk_strings(v)
    elif isinstance(x, list):
        for v in x:
            yield from walk_strings(v)


def check_item(it, i, d, today, r, seen):
    where = f"items[{i}] {it.get('id', '?')}"
    extra = set(it) - ITEM_FIELDS
    if extra:
        r.err("item-fields", f"{where}: unknown fields {sorted(extra)}")
    for k in REQUIRED:
        if k not in it or it[k] in (None, "", []) and k not in ("topics",):
            r.err("required", f"{where}: missing {k}")
    pid = it.get("id", "")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", str(pid)) or pid in seen:
        r.err("id", f"{where}: id {pid!r} is not kebab case or not unique")
    seen.add(pid)
    if it.get("kind") not in (d.get("kinds") or {}):
        r.err("kind", f"{where}: unknown kind {it.get('kind')!r}")
    st = it.get("status")
    if st not in (d.get("statuses") or {}):
        r.err("status", f"{where}: unknown status {st!r}")
    if st in ("paused", "ended", "unclear", "closed") and not it.get("status_note"):
        r.err("status-note", f"{where}: status {st} needs a status_note that says why")
    for t in it.get("topics") or []:
        if t not in (d.get("topics") or {}):
            r.err("topic", f"{where}: topic {t!r} has no label")
    for t in it.get("for") or []:
        if t not in (d.get("for") or {}):
            r.err("for", f"{where}: audience tag {t!r} has no label")
    if it.get("cost") not in ("free", "paid", "not stated"):
        r.err("cost", f"{where}: cost {it.get('cost')!r}")
    for k in ("what", "audience"):
        if not str(it.get(k) or "").strip():
            r.err("text", f"{where}: {k} is empty")
    if not isinstance(it.get("when"), dict) or not str(it["when"].get("text") or "").strip():
        r.err("text", f"{where}: when.text is empty")
    w = it.get("when")
    if isinstance(w, dict):
        wk = {"text", "url", "opens", "closes", "repeats"}
        if set(w) - wk:
            r.err("when-dates", f"{where}: when has unknown fields {sorted(set(w) - wk)}")
        if "repeats" in w and not isinstance(w["repeats"], bool):
            r.err("when-dates", f"{where}: when.repeats is not true or false")
        o, c = (as_date(w[k]) if k in w else False for k in ("opens", "closes"))
        if o is None or c is None:
            r.err("when-dates", f"{where}: when.opens or when.closes is not a date")
        elif o and c and c < o:
            r.err("when-dates", f"{where}: when.closes {c} is before when.opens {o}")
    if "url" in it:
        check_url(it["url"], f"{where} url", r)
    for k in ("offers", "criteria", "selection"):
        for j, f in enumerate(it.get(k) or []):
            fw = f"{where} {k}[{j}]"
            if not isinstance(f, dict) or not str(f.get("text") or "").strip() or set(f) - {"text", "quote", "url"} or "url" not in f:
                r.err("fact", f"{fw}: a fact needs text and url, and only text, quote and url")
                continue
            check_url(f["url"], fw, r)
            if f.get("quote") and len(str(f["quote"]).split()) > 30:
                r.err("quote", f"{fw}: quote is {len(str(f['quote']).split())} words")
    if "apply" in it and (not isinstance(it["apply"], dict) or set(it["apply"]) - {"how", "url", "quote", "quote_url"}):
        r.err("apply", f"{where}: apply is not a mapping of how, url, quote and quote_url")
    for k in ("apply", "when"):
        v = it.get(k)
        if isinstance(v, dict):
            for uk in ("url", "quote_url"):
                if v.get(uk):
                    check_url(v[uk], f"{where} {k}.{uk}", r)
            if v.get("quote") and len(str(v["quote"]).split()) > 30:
                r.err("quote", f"{where} {k}.quote is too long")
    srcs = it.get("sources") or []
    if not srcs:
        r.err("sources", f"{where}: no sources")
    for j, s in enumerate(srcs):
        if not isinstance(s, dict) or not s.get("url"):
            r.err("sources", f"{where} sources[{j}]: no url")
            continue
        check_url(s["url"], f"{where} sources[{j}]", r)
        if set(s) - {"url", "what", "read"} or ("read" in s and not isinstance(s["read"], bool)):
            r.err("source-fields", f"{where} sources[{j}]: a source has only url, what and read (true or false)")
    unread = {s["url"] for s in srcs if isinstance(s, dict) and s.get("read") is False}
    if srcs and all(isinstance(s, dict) and s.get("read") is False for s in srcs) and (st != "unclear" or not it.get("status_note")):
        r.err("unread", f"{where}: none of its pages could be read, so the status is unclear with a note")
    for k in ("offers", "criteria", "selection"):
        for j, f in enumerate(it.get(k) or []):
            if isinstance(f, dict) and f.get("url") in unread and not str(f.get("text", "")).lower().startswith("not stated"):
                r.err("unread", f"{where} {k}[{j}]: the fact points to a page that could not be read")
    for s in walk_strings({k: v for k, v in it.items() if k not in ("url", "sources")}):
        if not s.startswith("https://") and BLOCKED_TEXT.search(s):
            r.err("blocked-text", f"{where}: names {BLOCKED_TEXT.search(s).group(0)} in the text")
            break
    c = as_date(it.get("checked_on"))
    if c is None or c > today:
        r.err("checked-on", f"{where}: checked_on {it.get('checked_on')!r} is not a date or is in the future")
    elif (today - c).days > 120:
        r.warn(f"{where}: last checked {c}, more than 120 days ago")
    for s in walk_strings(it):
        if DASH.search(s):
            r.err("dash", f"{where}: en or em dash in {s[:60]!r}")
            break
    for s in walk_strings({k: v for k, v in it.items() if k not in ("url", "sources")}):
        m = EMAIL.search(s)
        if m:
            r.warn(f"{where}: email address {m.group(0)}: make sure it is the program's generic address")


def check(d, today=None):
    today = today or datetime.date.today()
    r = Report()
    extra = set(d) - TOP_FIELDS
    if extra:
        r.err("top-fields", f"unknown top-level fields {sorted(extra)}")
    for s in walk_strings({k: v for k, v in d.items() if k != "items"}):
        if DASH.search(s):
            r.err("label-dash", f"en or em dash in the label {s[:60]!r}")
            break
    seen = set()
    for i, it in enumerate(d.get("items") or []):
        check_item(it, i, d, today, r, seen)
    return r


BASE_LABELS = {
    "schema_version": 1,
    "kinds": {"expert": "Expert"}, "kind_notes": {}, "statuses": {"open": {}, "unclear": {}},
    "status_order": ["open", "unclear"], "topics": {"ai": "AI"}, "for": {"students": "Students"}, "costs": {},
}
BASE_ITEM = {
    "id": "example-program", "name": "Example Program", "owner": "Example", "kind": "expert", "status": "open",
    "topics": ["ai"], "for": [], "audience": "anyone", "regions": "worldwide", "cost": "free",
    "url": "https://example.org/program", "what": "A program.",
    "offers": [{"text": "Something", "quote": "something good", "url": "https://example.org/program"}],
    "criteria": [], "selection": [], "apply": {"how": "self-apply", "url": "https://example.org/apply"},
    "when": {"text": "not stated"}, "term": "not stated", "size": "not stated", "checked_on": "2027-01-01",
    "second_check": "yes", "sources": [{"url": "https://example.org/program", "what": "program page", "read": True}],
}
CASES = {
    "top-fields": lambda d, it: d.update({"members": []}),
    "item-fields": lambda d, it: it.update({"photo": "x.jpg"}),
    "required": lambda d, it: it.pop("owner"),
    "id": lambda d, it: it.update({"id": "Bad Id"}),
    "kind": lambda d, it: it.update({"kind": "hero"}),
    "status": lambda d, it: it.update({"status": "hidden"}),
    "status-note": lambda d, it: it.update({"status": "unclear"}),
    "topic": lambda d, it: it.update({"topics": ["ai", "blockchain"]}),
    "for": lambda d, it: it.update({"for": ["everyone"]}),
    "cost": lambda d, it: it.update({"cost": "free (no fee mentioned)"}),
    "fact": lambda d, it: it["offers"].append({"text": "No link"}),
    "quote": lambda d, it: it["offers"][0].update({"quote": " ".join(["word"] * 31)}),
    "url-https": lambda d, it: it.update({"url": "http://example.org/program"}),
    "blocked-host": lambda d, it: it["apply"].update({"url": "https://www.meetup.com/some-group/"}),
    "sources": lambda d, it: it.update({"sources": [{"what": "no url"}]}),
    "checked-on": lambda d, it: it.update({"checked_on": "2999-01-01"}),
    "dash": lambda d, it: it.update({"what": "A program \u2014 with a dash."}),
    "text": lambda d, it: it.update({"when": {"text": ""}}),
    "when-dates": lambda d, it: it["when"].update({"opens": "2027-03-15", "closes": "2027-03-01"}),
    "apply": lambda d, it: it.update({"apply": "https://example.org/apply"}),
    "source-fields": lambda d, it: it["sources"][0].update({"read": "yes"}),
    "unread": lambda d, it: it["sources"][0].update({"read": False}),
    "label-dash": lambda d, it: d["kinds"].update({"expert": "Expert \u2013 and recognition"}),
    "blocked-text": lambda d, it: it.update({"what": "A program; join through meetup.com/example-group."}),
}


def self_test():
    today = datetime.date(2027, 1, 1)
    base = dict(copy.deepcopy(BASE_LABELS), items=[copy.deepcopy(BASE_ITEM)])
    r = check(base, today)
    ok = True
    if r.errors:
        print("clean entry trips rules:", r.errors)
        ok = False
    missing = set(RULES) - set(CASES)
    if missing:
        print("rules without a case:", sorted(missing))
        ok = False
    for rule, plant in CASES.items():
        d = copy.deepcopy(base)
        plant(d, d["items"][0])
        got = {e[0] for e in check(d, today).errors}
        if got != {rule}:
            print(f"case {rule}: tripped {sorted(got) or 'nothing'}")
            ok = False
    print("self-test", "passed" if ok else "FAILED", f"({len(CASES)} cases)")
    return 0 if ok else 1


def main(argv):
    if "--self-test" in argv:
        return self_test()
    path = next((a for a in argv[1:] if not a.startswith("-")), DEFAULT_FILE)
    with open(path, encoding="utf-8") as fh:
        d = yaml.safe_load(fh)
    r = check(d)
    for w in r.warnings:
        print("warning:", w)
    for rule, msg in r.errors:
        print(f"error [{rule}]: {msg}")
    n = len(d.get("items") or [])
    print(f"{path}: {n} programs, {len(r.errors)} errors, {len(r.warnings)} warnings")
    return 1 if r.errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

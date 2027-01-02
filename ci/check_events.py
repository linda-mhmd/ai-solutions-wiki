#!/usr/bin/env python3
"""Gate for the AI events list (data/events/events.yaml).

The list holds facts and a link only. This script makes sure it stays that way:

  * only the allowed fields exist, so no description, image, speaker or
    contact field can slip in (a field it does not know is an error);
  * names and cities are short, countries are ISO codes listed in
    data/events/countries.yaml, time zones are real IANA names of a place;
  * dates are real dates, an event does not end before it starts, does not run
    for months, does not start years ahead, and a page was not "checked" in the
    future; every call for speakers has a deadline, except a group's call that its
    organiser keeps open all year;
  * every link is https and points to the event's own page, not to a list or
    search page on an aggregator (matched by host and path, so an organiser's
    own page on luma.com or sessionize.com passes, luma.com/discover does not);
  * nothing on Meetup, Eventbrite or LinkedIn is marked as opened by an AI
    agent: we do not open those pages with an AI agent. Linda opens them in her
    own browser, or the organiser gives the facts.

Warnings (they do not fail the build):

  * an entry was last checked more than 90 days ago;
  * more than 40 per cent of the entries were found through one outside
    source, which says the list leans on someone else's selection.

What it cannot check: whether an event name hides the name of a person, or
whether a fact is true. Those stay human checks before a merge.

Every rule has an id. The self-test runs one planted case per rule from
ci/fixtures/events-bad.yaml, each on its own, and fails if a case does not
trip exactly its rule, if a rule has no case, or if the clean base entry trips
anything. So a rule that is removed or goes soft fails the pull request.

Usage:
  ci/check_events.py [FILE]       # default: data/events/events.yaml
  ci/check_events.py --self-test
"""
import copy
import datetime
import os
import re
import sys

try:
    import yaml
except ImportError:  # pragma: no cover - CI installs pyyaml
    sys.exit("check_events.py needs PyYAML: python3 -m pip install pyyaml")
try:
    from zoneinfo import ZoneInfo
except ImportError:  # pragma: no cover - Python < 3.9
    ZoneInfo = None

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DEFAULT_FILE = os.path.join(ROOT, "data", "events", "events.yaml")
FIXTURE = os.path.join(HERE, "fixtures", "events-bad.yaml")
COUNTRIES_FILE = os.path.join(ROOT, "data", "events", "countries.yaml")

# Every rule the gate enforces. err() refuses an id that is not here, and the
# self-test refuses a rule here that has no planted case.
RULES = {
    "top-key": "a top-level key that is not allowed",
    "schema-version": "schema_version is not 1",
    "shape": "items is not a list, or an entry is not a mapping",
    "unknown-field": "a field that is not allowed (facts and a link only)",
    "required": "a required field is missing",
    "id-format": "id is not kebab-case",
    "id-duplicate": "the same id twice",
    "name-length": "name is empty or longer than 120 characters",
    "enum-kind": "kind is not conference, event or group",
    "enum-attendance": "attendance is not in-person, online or hybrid",
    "enum-cost": "cost is not free, paid, mixed or unknown",
    "enum-organiser_type": "organiser_type is not one of the known kinds",
    "enum-opened_by": "opened_by is not agent, linda or organiser",
    "enum-discovered_via": "discovered_via is not a known source",
    "topics": "topics is empty or holds an unknown topic",
    "languages": "languages holds an unknown code",
    "city-required": "an in-person or hybrid entry has no city",
    "country-required": "an in-person or hybrid entry has no country",
    "city-format": "city is longer than 60 characters or not a place name",
    "country-code": "country is not an ISO 3166-1 alpha-2 code listed in data/events/countries.yaml",
    "time-format": "time is not HH:MM",
    "timezone": "timezone is not a real IANA time zone of a place",
    "dated-required": "a conference or event has no start or end, or an in-person or hybrid one has no timezone",
    "date-format": "start or end is not a date",
    "end-before-start": "the event ends before it starts",
    "too-long": "the event runs longer than 31 days",
    "too-far": "the event starts more than three years from now",
    "group-dates": "a group has a start or end",
    "checked-format": "checked_on is not a date",
    "checked-future": "checked_on is in the future",
    "url-https": "a link does not start with https://",
    "aggregator": "a link points to an aggregator list or search page",
    "human-only-host": "a Meetup, Eventbrite or LinkedIn page marked as opened by an AI agent",
    "cfp-shape": "cfp is not a mapping",
    "cfp-unknown-field": "cfp has a field that is not allowed",
    "cfp-url-required": "cfp has no url",
    "cfp-closes-required": "cfp has no deadline",
    "cfp-closes-format": "cfp closes is not a date",
    "cfp-open-all-year-type": "cfp open_all_year is not true",
    "cfp-open-all-year-group": "a call open all year on an entry that is not a group",
    "cfp-human-only-host": "a call on Meetup, Eventbrite or LinkedIn marked as opened by an AI agent",
    "linda-true": "linda is something other than true",
    "directory-shape": "a directory is not a mapping",
    "directory-unknown-field": "a directory has a field that is not allowed",
    "directory-required": "a directory misses a field",
    "directory-url": "a directory link does not start with https://",
    "directory-human-only-host": "a directory on Meetup, Eventbrite or LinkedIn",
    "directory-checked": "a directory checked_on is not a past date",
}

TOP_KEYS = {"schema_version", "items", "directories"}
ITEM_FIELDS = {
    "id", "name", "kind", "topics", "city", "country", "attendance",
    "start", "end", "time", "timezone", "cost", "organiser_type", "url",
    "cfp", "languages", "checked_on", "opened_by", "discovered_via", "linda",
}
REQUIRED = ["id", "name", "kind", "topics", "attendance", "cost",
            "organiser_type", "url", "checked_on", "opened_by", "discovered_via"]
DATED_KINDS = {"conference", "event"}
CFP_FIELDS = {"url", "closes", "open_all_year"}
DIRECTORY_FIELDS = ["id", "name", "url", "checked_on"]

ENUMS = {
    "kind": {"conference", "event", "group"},
    "attendance": {"in-person", "online", "hybrid"},
    "cost": {"free", "paid", "mixed", "unknown"},
    "organiser_type": {"community", "foundation", "company", "academic",
                       "public", "unknown"},
    "opened_by": {"agent", "linda", "organiser"},
    # Where an entry was first seen. Nothing is copied from these sources:
    # every fact is read on the event's own page, or given by the organiser.
    "discovered_via": {"linda", "organiser", "submission", "confs.tech",
                       "developers.events", "sessionize", "pretalx", "papercall",
                       "web-search", "ai-tinkerers", "aaif", "cncf", "gdg",
                       "global-ai", "aws-community", "dou"},
}
TOPICS = {"ai", "agents", "llm", "mlops", "data", "python", "pytorch",
          "cloud", "cloud-native", "platform-engineering", "devops",
          "open-source", "low-code", "coding", "security", "research",
          "women-in-tech"}
LANGUAGES = {"en", "de", "fr", "es", "it", "nl", "pl", "pt", "sl", "hr",
             "da", "sv", "fi", "cs", "hu", "ro", "el", "sk", "no", "tr",
             "bg", "et", "lt", "lv", "sr", "uk", "ru", "ca", "eu", "gl", "is",
             "ar", "he", "fa", "hi", "bn", "ta", "te", "ur", "zh", "ja", "ko",
             "id", "ms", "th", "vi", "tl", "sw", "am", "yo", "ha", "af"}
# ISO codes with a name and a region, shared with the layouts (the region filter).
with open(COUNTRIES_FILE, encoding="utf-8") as _fh:
    COUNTRIES = {str(k) for k in (yaml.safe_load(_fh) or {})}

ID_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
CITY_RE = re.compile(r"^[^\W\d_](?:[^\W\d_]|[ .'()-])*$")
TIME_RE = re.compile(r"^([01]\d|2[0-3]):[0-5]\d$")
# A zone of a place (Area/Location), not Etc/GMT+1 or UTC.
TZ_PREFIX = re.compile(r"^(Africa|America|Asia|Atlantic|Australia|Europe|Indian|Pacific)/[A-Za-z0-9_+-]+(/[A-Za-z0-9_+-]+)?$")
URL_RE = re.compile(r"^https://([a-z0-9.-]+)(/[^\s]*)?$", re.I)

# Hosts we do not open with an AI agent (their terms or robots.txt shut out
# automated access, or we keep away to be safe). Short links included.
HUMAN_ONLY = [
    re.compile(r"(^|\.)(meetup\.com|meetu\.ps|linkedin\.com|lnkd\.in)$"),
    re.compile(r"(^|\.)eventbrite\.[a-z]{2,3}(\.[a-z]{2})?$"),
]

# Aggregator lists and search pages. A link must point to the event itself.
AGGREGATOR_HOSTS = re.compile(
    r"(^|\.)(confs\.tech|developers\.events|dev\.events|callingallpapers\.com|"
    r"10times\.com|allevents\.in|conferenceindex\.org)$")
AGGREGATOR_PATHS = [
    (re.compile(r"(^|\.)meetup\.com$"),
     re.compile(r"^/([a-z]{2}(-[a-z]{2})?/)?(find|topics|cities)(/|$)", re.I)),
    (re.compile(r"(^|\.)eventbrite\.[a-z.]+$"), re.compile(r"^/(d|b)/", re.I)),
    (re.compile(r"(^|\.)sessionize\.com$"), re.compile(r"^/(app|discover|api)(/|$)", re.I)),
    (re.compile(r"(^|\.)linkedin\.com$"), re.compile(r"^/events/?$", re.I)),
    (re.compile(r"(^|\.)(luma\.com|lu\.ma)$"), re.compile(r"^/(discover|explore|search)(/|$)", re.I)),
]
# Luma's category and city pages are lists too: luma.com/ai, luma.com/vienna.
# An organiser's calendar or event has its own slug. Add a slug when you meet one.
LUMA_LIST_SLUGS = {
    "ai", "tech", "crypto", "arts", "climate", "fitness", "wellness", "food",
    "amsterdam", "athens", "barcelona", "berlin", "brussels", "bucharest",
    "budapest", "copenhagen", "dublin", "edinburgh", "frankfurt", "geneva",
    "hamburg", "helsinki", "istanbul", "kyiv", "lisbon", "london", "lyon",
    "madrid", "manchester", "milan", "munich", "oslo", "paris", "prague",
    "rome", "sofia", "stockholm", "tallinn", "vienna", "vilnius", "warsaw",
    "zagreb", "zurich",
    "nyc", "sf", "la", "seattle", "austin", "boston", "chicago", "denver", "miami",
    "toronto", "vancouver", "montreal", "mexico-city", "sao-paulo", "buenos-aires",
    "bogota", "santiago", "lima", "tokyo", "seoul", "singapore", "hong-kong", "taipei",
    "bangalore", "bengaluru", "mumbai", "delhi", "jakarta", "manila", "bangkok",
    "sydney", "melbourne", "auckland", "dubai", "abu-dhabi", "riyadh", "tel-aviv",
    "cairo", "lagos", "nairobi", "cape-town", "johannesburg", "accra",
}

STALE_DAYS = 90
SOURCE_SHARE = 0.40
MAX_DAYS = 31
MAX_AHEAD_DAYS = 3 * 366


class Report:
    def __init__(self):
        self.errors, self.warnings, self.hits = [], [], set()

    def err(self, rule, msg):
        if rule not in RULES:
            raise KeyError(f"unknown rule id {rule}")
        self.errors.append(f"[{rule}] {msg}")
        self.hits.add(rule)

    def warn(self, msg):
        self.warnings.append(msg)


def as_date(value):
    """YAML gives datetime.date for unquoted ISO dates; accept strings too."""
    if isinstance(value, datetime.datetime):
        return value.date()
    if isinstance(value, datetime.date):
        return value
    if isinstance(value, str):
        try:
            return datetime.date.fromisoformat(value)
        except ValueError:
            return None
    return None


def human_only(host):
    return any(p.search(host) for p in HUMAN_ONLY)


def is_aggregator(host, path):
    if AGGREGATOR_HOSTS.search(host):
        return True
    for host_re, path_re in AGGREGATOR_PATHS:
        if host_re.search(host) and path_re.search(path):
            return True
    if re.search(r"(^|\.)(luma\.com|lu\.ma)$", host):
        slug = path.strip("/").split("/")[0].lower()
        if "/" not in path.strip("/") and slug in LUMA_LIST_SLUGS:
            return True
    return False


def check_url(url, where, r, rule_https="url-https"):
    """Return the host of a good https link, or None."""
    m = URL_RE.match(url) if isinstance(url, str) else None
    if not m:
        r.err(rule_https, f"{where}: link must start with https:// ({url})")
        return None
    host, path = m.group(1).lower(), m.group(2) or "/"
    if rule_https == "url-https" and is_aggregator(host, path.split("?")[0]):
        r.err("aggregator", f"{where}: {url} is an aggregator list, not the event's own page")
    return host


def check_item(item, i, today, r):
    where = f"items[{i}]"
    if not isinstance(item, dict):
        r.err("shape", f"{where}: must be a mapping")
        return
    if isinstance(item.get("id"), str):
        where = f"items[{i}] ({item['id']})"

    for key in item:
        if key not in ITEM_FIELDS:
            r.err("unknown-field", f"{where}: field '{key}' is not allowed (facts and a link only)")
    for key in REQUIRED:
        if key not in item:
            r.err("required", f"{where}: '{key}' is missing")

    if "id" in item and not (isinstance(item["id"], str) and ID_RE.match(item["id"])):
        r.err("id-format", f"{where}: id must be kebab-case")
    if "name" in item and not (isinstance(item["name"], str) and 0 < len(item["name"].strip()) <= 120
                               and "\n" not in item["name"]):
        r.err("name-length", f"{where}: name must be one line of at most 120 characters")

    for key, allowed in ENUMS.items():
        if key in item and item[key] not in allowed:
            r.err(f"enum-{key}", f"{where}: {key} '{item[key]}' is not one of {sorted(allowed)}")

    topics = item.get("topics")
    if "topics" in item and (not isinstance(topics, list) or not topics
                             or any(t not in TOPICS for t in topics)):
        r.err("topics", f"{where}: topics must be a non-empty list from {sorted(TOPICS)}")
    langs = item.get("languages")
    if "languages" in item and (not isinstance(langs, list) or not langs
                                or any(l not in LANGUAGES for l in langs)):
        r.err("languages", f"{where}: languages must be ISO 639-1 codes we know")

    if item.get("attendance") in {"in-person", "hybrid"}:
        if not item.get("city"):
            r.err("city-required", f"{where}: an in-person or hybrid entry needs a city")
        if not item.get("country"):
            r.err("country-required", f"{where}: an in-person or hybrid entry needs a country")
    city = item.get("city")
    if city and not (isinstance(city, str) and len(city) <= 60 and CITY_RE.match(city)):
        r.err("city-format", f"{where}: city must be a place name of at most 60 characters")
    if item.get("country") and item["country"] not in COUNTRIES:
        r.err("country-code", f"{where}: country '{item['country']}' is not an ISO code in data/events/countries.yaml")

    if "time" in item and not (isinstance(item["time"], str) and TIME_RE.match(item["time"])):
        r.err("time-format", f"{where}: time must be HH:MM in 24 hours, quoted (it is shown as am or pm)")
    if "timezone" in item:
        tz = item["timezone"]
        ok = isinstance(tz, str) and TZ_PREFIX.match(tz)
        if ok and ZoneInfo is not None:
            try:
                ZoneInfo(tz)
            except Exception:
                ok = False
        if not ok:
            r.err("timezone", f"{where}: timezone '{tz}' is not a real IANA time zone of a place (Area/Location)")

    kind = item.get("kind")
    start, end = as_date(item.get("start")), as_date(item.get("end"))
    if kind in DATED_KINDS:
        # An online event whose page states no time zone keeps its dates without one;
        # a place has a zone, so in-person and hybrid events need it.
        needed = ("start", "end") if item.get("attendance") == "online" else ("start", "end", "timezone")
        for key in needed:
            if key not in item:
                r.err("dated-required", f"{where}: a {kind} needs '{key}'")
        if ("start" in item and start is None) or ("end" in item and end is None):
            r.err("date-format", f"{where}: start and end must be dates (YYYY-MM-DD)")
        if start and end:
            if end < start:
                r.err("end-before-start", f"{where}: end {end} is before start {start}")
            elif (end - start).days > MAX_DAYS:
                r.err("too-long", f"{where}: runs {(end - start).days} days; list single editions")
        if start and (start - today).days > MAX_AHEAD_DAYS:
            r.err("too-far", f"{where}: starts {start}, more than three years ahead")
    elif kind == "group" and ("start" in item or "end" in item):
        r.err("group-dates", f"{where}: a group has no start or end; list a dated event as its own entry")

    if "checked_on" in item:
        checked = as_date(item["checked_on"])
        if checked is None:
            r.err("checked-format", f"{where}: checked_on is not a date")
        elif checked > today:
            r.err("checked-future", f"{where}: checked_on {checked} is in the future")
        elif (today - checked).days > STALE_DAYS:
            r.warn(f"{where}: last checked {checked}, more than {STALE_DAYS} days ago")

    host = check_url(item["url"], where, r) if "url" in item else None
    agent = item.get("opened_by") == "agent"
    if agent and host and human_only(host):
        r.err("human-only-host", f"{where}: {host} is not opened by an AI agent; "
                                 "use opened_by: linda or organiser")

    if "cfp" in item:
        cfp = item["cfp"]
        if not isinstance(cfp, dict):
            r.err("cfp-shape", f"{where}: cfp must be a mapping with url and closes")
        else:
            for key in cfp:
                if key not in CFP_FIELDS:
                    r.err("cfp-unknown-field", f"{where}: cfp field '{key}' is not allowed")
            if "url" not in cfp:
                r.err("cfp-url-required", f"{where}: cfp needs a url")
            else:
                cfp_host = check_url(cfp["url"], where + " cfp", r)
                if agent and cfp_host and human_only(cfp_host):
                    r.err("cfp-human-only-host", f"{where}: call on {cfp_host} is not opened by an AI agent")
            # A group's call can stay open all year (its organiser says so). closes is then
            # the date the current call on its page runs to, or left out when the page
            # gives none; the 90-day checked_on warning keeps such a call under review.
            all_year = cfp.get("open_all_year") is True and item.get("kind") == "group"
            if "closes" not in cfp:
                if not all_year:
                    r.err("cfp-closes-required", f"{where}: cfp needs a deadline (closes); "
                                                 "leave the call out until one is published")
            elif as_date(cfp["closes"]) is None:
                r.err("cfp-closes-format", f"{where}: cfp closes is not a date")
            elif all_year and as_date(cfp["closes"]) < today:
                r.warn(f"{where}: the current call ran to {as_date(cfp['closes'])}; "
                       "read the call page for the date of the next one")
            if "open_all_year" in cfp:
                if cfp["open_all_year"] is not True:
                    r.err("cfp-open-all-year-type", f"{where}: cfp open_all_year is either true or left out")
                elif item.get("kind") != "group":
                    r.err("cfp-open-all-year-group", f"{where}: only a group's call can be open all year; "
                                                     "a conference has one deadline")

    if "linda" in item and item["linda"] is not True:
        r.err("linda-true", f"{where}: linda is either true or left out")


def check_directory(entry, i, today, r):
    where = f"directories[{i}]"
    if not isinstance(entry, dict):
        r.err("directory-shape", f"{where}: must be a mapping")
        return
    for key in entry:
        if key not in DIRECTORY_FIELDS:
            r.err("directory-unknown-field", f"{where}: field '{key}' is not allowed")
    for key in DIRECTORY_FIELDS:
        if key not in entry:
            r.err("directory-required", f"{where}: '{key}' is missing")
    if "url" in entry:
        host = check_url(entry["url"], where, r, rule_https="directory-url")
        if host and human_only(host):
            r.err("directory-human-only-host", f"{where}: {host} is not opened by an AI agent")
    if "checked_on" in entry:
        checked = as_date(entry["checked_on"])
        if checked is None or checked > today:
            r.err("directory-checked", f"{where}: checked_on is not a past date")


def check(data, today=None):
    """Return a Report for a parsed events file."""
    today = today or datetime.date.today()
    r = Report()
    if not isinstance(data, dict):
        r.err("shape", "the file must be a mapping with schema_version and items")
        return r
    for key in data:
        if key not in TOP_KEYS:
            r.err("top-key", f"top-level key '{key}' is not allowed")
    if data.get("schema_version") != 1:
        r.err("schema-version", "schema_version must be 1")
    items = data.get("items") or []
    if not isinstance(items, list):
        r.err("shape", "items must be a list")
        return r

    seen = set()
    for i, item in enumerate(items):
        check_item(item, i, today, r)
        if isinstance(item, dict) and isinstance(item.get("id"), str):
            if item["id"] in seen:
                r.err("id-duplicate", f"items[{i}]: id '{item['id']}' is used twice")
            seen.add(item["id"])

    # An outside selection is someone else's list of events (a directory, a platform's
    # search page). A web search is our own research, not a list we lean on.
    outside = [it.get("discovered_via") for it in items if isinstance(it, dict)
               and it.get("discovered_via") not in {"linda", "organiser", "submission", "web-search"}]
    if items:
        for s in sorted(set(outside)):
            share = outside.count(s) / len(items)
            if share > SOURCE_SHARE:
                r.warn(f"{share:.0%} of the entries were first seen on {s}; "
                       "the list leans on one outside selection")

    dirs = data.get("directories") or []
    for i, entry in enumerate(dirs if isinstance(dirs, list) else [dirs]):
        check_directory(entry, i, today, r)
    return r


def load(path):
    with open(path, encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def build_case(fx, case):
    """One planted file: the clean base, changed only as the case says."""
    if "raw_file" in case:
        return copy.deepcopy(case["raw_file"])
    data = {"schema_version": 1, "items": [], "directories": []}
    if "items" in case:
        data["items"] = copy.deepcopy(case["items"])
    elif "directory" in case or "directory_raw" in case:
        if "directory_raw" in case:
            data["directories"] = [case["directory_raw"]]
        else:
            d = copy.deepcopy(fx["base_directory"])
            d.update(case["directory"])
            for k in case.get("drop", []):
                d.pop(k, None)
            data["directories"] = [d]
    elif "item_raw" in case:
        data["items"] = [case["item_raw"]]
    else:
        it = copy.deepcopy(fx["base_item"])
        it.update(case.get("item", {}))
        for k in case.get("drop", []):
            it.pop(k, None)
        data["items"] = [it]
    data.update(copy.deepcopy(case.get("top", {})))
    return data


def self_test():
    fx = load(FIXTURE)
    today = datetime.date(2026, 12, 23)
    failures = []

    clean = check({"schema_version": 1, "items": [fx["base_item"]],
                   "directories": [fx["base_directory"]]}, today=today)
    if clean.errors:
        failures.append(f"the clean base trips rules: {clean.errors}")

    covered = set()
    for n, case in enumerate(fx["cases"]):
        expect = case["expect"]
        covered.add(expect)
        if expect not in RULES:
            failures.append(f"case {n} expects an unknown rule '{expect}'")
            continue
        got = check(build_case(fx, case), today=today).hits
        if got != {expect}:
            failures.append(f"case {n} ({case.get('why', expect)}): expected only [{expect}], "
                            f"got {sorted(got) or 'nothing'}")

    for rule in sorted(set(RULES) - covered):
        failures.append(f"rule '{rule}' has no planted case")

    if failures:
        print("self-test FAILED:")
        for f in failures:
            print(f"  - {f}")
        return 1
    print(f"self-test passed: {len(fx['cases'])} planted cases, each trips exactly its rule; "
          f"all {len(RULES)} rules covered; the clean base passes")
    return 0


def main(argv):
    if "--self-test" in argv:
        return self_test()
    path = argv[0] if argv else DEFAULT_FILE
    data = load(path)
    r = check(data)
    rel = os.path.relpath(path, ROOT)
    for w in r.warnings:
        print(f"::warning file={rel}::{w}")
    for e in r.errors:
        print(f"::error file={rel}::{e}")
    n = len(data.get("items") or []) if isinstance(data, dict) else 0
    if r.errors:
        print(f"{len(r.errors)} error(s) in {n} entries.")
        return 1
    print(f"{n} entries pass ({len(r.warnings)} warning(s)).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

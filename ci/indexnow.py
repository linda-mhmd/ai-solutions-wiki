#!/usr/bin/env python3
"""Tell search engines which pages changed, through IndexNow (https://www.indexnow.org/).

IndexNow needs no account. The site proves it owns its key with a file at the site root named
after the key, holding only the key (static/<key>.txt). One submission to api.indexnow.org is
shared with every engine that takes part: the IndexNow FAQ lists Bing, Naver, Seznam.cz, Yandex,
Yep and Amazon. Google is not on that list; it reads the sitemap named in robots.txt.

Used by .github/workflows/deploy.yml:
  ci/indexnow.py key                        print the key found in static/
  ci/indexnow.py changed OLD.xml NEW.xml    print the URLs that are new, have a new lastmod, or left
                                            the sitemap (removed, or now marked noindex)
  ci/indexnow.py submit HOST KEY < urls     POST the URLs (at most 10,000), report the answer
  ci/indexnow.py --self-test

Only pages that changed are sent, as the protocol asks: a page counts as changed when its
sitemap date (last_updated, see hugo.toml) is new. If the old sitemap could not be read, nothing
is sent, rather than every page at once.
"""
import glob, json, os, re, sys, urllib.error, urllib.request, xml.etree.ElementTree as ET

NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
ENDPOINT = "https://api.indexnow.org/indexnow"
MAX_URLS = 10000
KEY_RE = re.compile(r"[A-Za-z0-9-]{8,128}")


def find_key(static_dir="static"):
    keys = []
    for path in glob.glob(os.path.join(static_dir, "*.txt")):
        name = os.path.basename(path)[:-4]
        if KEY_RE.fullmatch(name) and open(path).read().strip() == name:
            keys.append(name)
    if len(keys) != 1:
        raise SystemExit(f"indexnow: expected one key file in {static_dir}/, found {len(keys)}")
    return keys[0]


def read_sitemap(text):
    pages = {}
    root = ET.fromstring(text)
    for url in root.iter(f"{NS}url"):
        loc = url.findtext(f"{NS}loc")
        if loc:
            pages[loc.strip()] = (url.findtext(f"{NS}lastmod") or "").strip()
    return pages


def changed(old_text, new_text):
    try:
        old = read_sitemap(old_text)
    except ET.ParseError:
        return []
    if not old:
        return []
    new = read_sitemap(new_text)
    out = [u for u, m in new.items() if old.get(u) != m]       # new pages and new lastmod
    out += [u for u in old if u not in new]                    # removed, or now noindex
    return out[:MAX_URLS]


def submit(host, key, urls):
    urls = [u for u in urls if u.startswith(f"https://{host}/")][:MAX_URLS]
    if not urls:
        print("indexnow: no changed pages, nothing sent")
        return 0
    body = json.dumps({"host": host, "key": key, "keyLocation": f"https://{host}/{key}.txt",
                       "urlList": urls}).encode()
    req = urllib.request.Request(ENDPOINT, data=body, method="POST",
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            code = r.status
    except urllib.error.HTTPError as e:
        code = e.code
    except OSError as e:
        print(f"::warning::indexnow: request failed: {e}")
        return 0
    if code in (200, 202):
        print(f"indexnow: {len(urls)} changed page(s) sent, answer {code}")
    else:
        # The site is already deployed; a refused submission must not fail the run, but it is shown.
        print(f"::warning::indexnow: {len(urls)} page(s) sent, answer {code}")
    return 0


def self_test():
    def sm(*pairs):
        return ('<?xml version="1.0"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                + "".join(f"<url><loc>{u}</loc><lastmod>{m}</lastmod></url>" for u, m in pairs)
                + "</urlset>")
    a, b, c = "https://x.test/a/", "https://x.test/b/", "https://x.test/c/"
    cases = [
        (changed(sm((a, "1"), (b, "1")), sm((a, "1"), (b, "2"))), [b]),
        (changed(sm((a, "1")), sm((a, "1"), (c, "1"))), [c]),
        (changed(sm((a, "1"), (b, "1")), sm((a, "1"))), [b]),
        (changed("not xml", sm((a, "1"))), []),
        (changed(sm(), sm((a, "1"))), []),
        (changed(sm((a, "1")), sm((a, "1"))), []),
    ]
    bad = [i for i, (got, want) in enumerate(cases) if sorted(got) != sorted(want)]
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, "abcdef12.txt"), "w").write("abcdef12")
        open(os.path.join(d, "llms.txt"), "w").write("# not a key")
        if find_key(d) != "abcdef12":
            bad.append("key")
    print(f"indexnow self-test: {len(cases) + 1 - len(bad)} of {len(cases) + 1} pass")
    return 1 if bad else 0


def main(argv):
    if argv[1:2] == ["--self-test"]:
        return self_test()
    if argv[1:2] == ["key"]:
        print(find_key()); return 0
    if argv[1:2] == ["changed"] and len(argv) == 4:
        old = open(argv[2]).read() if os.path.exists(argv[2]) else ""
        for u in changed(old, open(argv[3]).read()):
            print(u)
        return 0
    if argv[1:2] == ["submit"] and len(argv) == 4:
        return submit(argv[2], argv[3], [l.strip() for l in sys.stdin if l.strip()])
    print(__doc__); return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))

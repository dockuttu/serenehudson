# -*- coding: utf-8 -*-
# tm_scrub.py <built-site-dir> — idempotent post-build pass (identical in serenehudson and serenebarboursville).
#
# Nov 30 2026: BrandShield sent a trademark notice for Cellular Medicine Association (owner of O-Shot®, P-Shot®,
# Priapus Shot®, Vampire Facial®, Vampire Facelift®, Vampire Breast Lift®). Robin asked to remove those names from
# the websites. Our own treatment names are V-Renew PRP (women) and P-Renew PRP (men).
# Order: drop "also known as the O-Shot®" style clauses first, then replace any remaining mention with our own
# name. Never touches URLs or file names. Old /aftercare/o-shot/ and /aftercare/p-shot/ URLs become redirect stubs.
import glob, os, re, sys

SITE = sys.argv[1] if len(sys.argv) > 1 else "bundle/site"
R = r"(?:®|&reg;|&#174;)?"
OP = r"(?:O|P)[- ]?Shot" + R
CLAUSES = [
    (re.compile(r"\s*\((?:often called a |the )?(?:&lsquo;|‘|')?vampire facial(?:&rsquo;|’|')?\)", re.I), ""),
    (re.compile(r"\s*\(also known as the " + OP + r"\)", re.I), ""),
    (re.compile(r" also known as the " + OP + r"\)", re.I), ")"),
    (re.compile(r",? also known as the " + OP + r"(?=\s*(?:&mdash;|—|\.|,|;|<))", re.I), ""),
    (re.compile(r"\s*\(" + OP + r"-type procedure\)", re.I), ""),
    (re.compile(r",? the vampire facial,", re.I), ","),
    (re.compile(r"\s*(?:&amp;|&|/)\s*Vampire Facial", re.I), ""),           # "Collagen Induction Therapy & Vampire Facial"
    (re.compile(r"\s*\|\s*Vampire Facial", re.I), " | PRP"),                # page titles
]
GUARD_L = r"(?<![/\w-])"
GUARD_R = r"(?![\w-]*\.(?:jpe?g|png|webp|gif|svg|pdf))(?![\w-]*/)"
NAMES = [
    (re.compile(GUARD_L + r"O[- ]?Shot" + R + GUARD_R, re.I), "V-Renew PRP"),
    (re.compile(GUARD_L + r"(?:P[- ]Shot|Priapus Shot)" + R + GUARD_R, re.I), "P-Renew PRP"),
    (re.compile(GUARD_L + r"Vampire Facelift" + R + GUARD_R, re.I), "PRP facelift"),
    (re.compile(GUARD_L + r"Vampire Facial" + R + GUARD_R, re.I), "microneedling with PRP"),
    (re.compile(GUARD_L + r"Vampire Breast Lift" + R + GUARD_R, re.I), "PRP breast treatment"),
]
CLEAN = [(re.compile(r"([VP])-Renew PRP PRP\b"), r"\1-Renew PRP"),
         (re.compile(r"([VP])-Renew PRP \(PRP\)"), r"\1-Renew PRP"),
         (re.compile(r"\s*\([VP]-Renew PRP\)"), ""),
         (re.compile(r"also known as the [VP]-Renew PRP"), ""),
         (re.compile(r"\b(?:the|The) ([VP]-Renew PRP)"), r"\1")]
# links to the main site's renamed articles (serenemain gen_site.py SLUG_RENAMES, Nov 30 2026)
URLS = {"/o-shot-prp-womens-wellness/": "/prp-womens-wellness-injection/",
        "/prp-vaginal-rejuvenation-o-shot/": "/prp-womens-wellness-injection/",
        "/p-shot-and-o-shot-treatments/": "/prp-intimate-wellness-treatments/",
        "/p-shot-benefits-men/": "/prp-mens-wellness-benefits/"}
MOVED = {"aftercare/o-shot": "aftercare/v-renew", "aftercare/p-shot": "aftercare/p-renew"}

files = []
for ext in ("html", "js", "xml", "json", "txt"):
    files += glob.glob(os.path.join(SITE, "**", "*." + ext), recursive=True)
n = 0
for f in files:
    try:
        s = open(f, encoding="utf-8").read()
    except Exception:
        continue
    o = s
    for rx, b in CLAUSES + NAMES + CLEAN:
        s = rx.sub(b, s)
    for old, new in MOVED.items():
        s = s.replace("/" + old + "/", "/" + new + "/")
    for old, new in URLS.items():
        s = s.replace(old, new)
    if s != o:
        open(f, "w", encoding="utf-8").write(s); n += 1

# redirect stubs for the old aftercare URLs (the site is served under a path prefix, so use relative links)
stubs = 0
for old, new in MOVED.items():
    if os.path.isdir(os.path.join(SITE, new)):
        d = os.path.join(SITE, old); os.makedirs(d, exist_ok=True)
        target = "../" + new.split("/")[-1] + "/"
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(
            '<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="robots" content="noindex">'
            f'<meta http-equiv="refresh" content="0;url={target}"><title>Redirecting…</title></head>'
            f'<body><p>This page has moved to <a href="{target}">{target}</a>.</p></body></html>')
        stubs += 1

left = 0
for f in glob.glob(os.path.join(SITE, "**", "*.html"), recursive=True):
    s = open(f, encoding="utf-8").read()
    if re.search(GUARD_L + r"(?:O[- ]?Shot|P[- ]Shot|Priapus Shot|Vampire Fac)" , s, re.I):
        left += 1
print("tm_scrub: updated %d file(s), %d redirect stub(s), %d page(s) still mention a CMA trademark" % (n, stubs, left))

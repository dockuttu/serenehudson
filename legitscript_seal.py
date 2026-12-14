# -*- coding: utf-8 -*-
"""legitscript_seal.py - add the official LegitScript certification seal to every page footer,
and (Dec 14 2026, Robin's request) a small seal next to the main Book buttons on each page.

    python3 legitscript_seal.py bundle/site

Serene Med Spa (serenemedspas.com) was approved by LegitScript on Dec 3 2026. LegitScript emailed the
seal code to robinaroramd@serenemedspas.com; it is used here exactly as given: their hosted image
(static.legitscript.com, not copied or resized, as LegitScript asks) linked to the public verification
page for serenemedspas.com. Runs after hipaa_badge.py and sits just below that badge.
The same file is copied into serenehudson and serenebarboursville. Idempotent.
"""
import os
import re
import sys

SITE = sys.argv[1] if len(sys.argv) > 1 else "bundle/site"
MARKER = 'id="legitscript-seal"'

SEAL = ('<a href="https://www.legitscript.com/websites/?checker_keywords=serenemedspas.com" target="_blank" '
        'rel="noopener" title="Verify LegitScript Approval for www.serenemedspas.com" '
        'style="flex:0 0 auto;line-height:0">'
        '<img src="https://static.legitscript.com/seals/49350623.png" '
        'alt="Verify Approval for www.serenemedspas.com" width="73" height="79" loading="lazy" style="display:block;width:73px;height:79px;filter:none !important;opacity:1 !important" /></a>')

BLOCK = (
    '<div %s style="max-width:1100px;margin:14px auto 0;padding:0 20px;display:flex;'
    'gap:14px;align-items:center;color:inherit">%s'
    '<p style="margin:0;font-size:15px;font-weight:600;line-height:1.45;color:inherit">'
    '<strong>LegitScript Certified</strong> &middot; Serene Med Spa is reviewed and approved by LegitScript, '
    'the independent standard for safe, legitimate healthcare providers online &middot; '
    '<a href="https://www.legitscript.com/websites/?checker_keywords=serenemedspas.com" target="_blank" '
    'rel="noopener" style="color:inherit;text-decoration:underline">Verify our certification</a></p></div>'
) % (MARKER, SEAL)


VERIFY = "https://www.legitscript.com/websites/?checker_keywords=serenemedspas.com"

# Small trust chip placed on its own line just under a row of buttons that includes a Book button
# (same official seal image, not resized). The outer div is block-level so it inherits the row's
# alignment (centered sections stay centered); flex-basis:100% drops it to a new line inside flex rows.
CTA_MARK = "ls-cta-seal"
CTA_CHIP = (
    '<div class="%s" style="flex-basis:100%%;width:100%%;margin:16px 0 0">'
    '<span style="display:inline-flex;align-items:center;gap:10px;vertical-align:middle;text-align:left;'
    'font-size:15px;font-weight:600;line-height:1.3;color:inherit">%s'
    '<span><strong>LegitScript Certified</strong><br>'
    '<a href="%s" target="_blank" rel="noopener" style="color:inherit;text-decoration:underline;font-weight:600">'
    'Verify our certification</a></span></span></div>'
) % (CTA_MARK, SEAL, VERIFY)

# Any button-styled link, and the subset that books (Mangomint booking or the on-page #book section).
ANY_BTN = re.compile(r'<a\b[^>]*class="[^"]*\bbtn\b[^"]*"[^>]*>(?:(?!</a>).){0,200}</a>', re.S | re.I)
IS_BOOK = re.compile(r'href="(?:https://booking\.mangomint\.com/[^"]*|/?#book)"', re.I)
GAP = re.compile(r'^\s*$')
MAX_GROUPS = 3


def inject_cta(doc):
    """Put CTA_CHIP under up to MAX_GROUPS button rows (below the site header) that contain a Book button."""
    if CTA_MARK in doc:
        return doc, False
    start = doc.find("</header>")
    start = start + 9 if start != -1 else 0
    end = doc.rfind("<footer")
    end = end if end != -1 else len(doc)
    groups = []   # [start, end, has_book]
    for m in ANY_BTN.finditer(doc, start, end):
        book = bool(IS_BOOK.search(m.group(0)[:m.group(0).find(">") + 1]))
        if groups and GAP.match(doc[groups[-1][1]:m.start()]):
            groups[-1][1] = m.end(); groups[-1][2] = groups[-1][2] or book
        else:
            groups.append([m.start(), m.end(), book])
    groups = [g for g in groups if g[2]][:MAX_GROUPS]
    if not groups:
        return doc, False
    out, last = [], 0
    for _, e, _b in groups:
        out.append(doc[last:e]); out.append(CTA_CHIP); last = e
    out.append(doc[last:])
    return "".join(out), True


def inject(doc):
    changed = False
    if MARKER not in doc:
        i = doc.rfind("</footer>")
        if i != -1:
            doc = doc[:i] + BLOCK + doc[i:]
            changed = True
    doc, c2 = inject_cta(doc)
    return doc, (changed or c2)


def main():
    if not os.path.isdir(SITE):
        print("legitscript_seal: no such directory:", SITE)
        return
    done = skipped = 0
    for root, _, files in os.walk(SITE):
        for f in files:
            if not f.endswith(".html"):
                continue
            p = os.path.join(root, f)
            try:
                doc = open(p, encoding="utf-8").read()
            except Exception:
                continue
            new, changed = inject(doc)
            if changed:
                open(p, "w", encoding="utf-8").write(new)
                done += 1
            else:
                skipped += 1
    print("legitscript_seal: added to %d pages (%d skipped: already there or no footer)" % (done, skipped))


if __name__ == "__main__":
    main()

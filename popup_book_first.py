#!/usr/bin/env python3
"""New Client Special popup: after the form is sent, lead straight into booking.

Dec 2026 (Robin): people who fill in the popup were told "check your email" and many waited for our
text before booking. Now the success state says the 20% off is saved and puts one big
"Pick My Time" button in front of them. The form (and the Zoho lead + follow-up texts) is unchanged.

Runs on bundle/site/popup.js after patch_static_consult.py. Idempotent.
"""
import os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "bundle", "site")
P = os.path.join(ROOT, "popup.js")
if not os.path.exists(P):
    print("popup_book_first: no popup.js, skipped"); sys.exit(0)
js = open(P, encoding="utf-8").read()
if "np-done" in js:
    print("popup_book_first: already applied"); sys.exit(0)

OLD = re.compile(r"""zf\.outerHTML = '<div class="np-ok">.*?</div>';""")
NEW = (
    """zf.outerHTML = '<div class="np-ok"><b>&#10003; You&rsquo;re in. Your 20% off is saved under your name.</b>"""
    """Pick your free consultation time now. It takes about a minute.</div>';\n"""
    """          var card = ov.querySelector(".np-card"); if (card) card.classList.add("np-done");\n"""
    """          var bk = ov.querySelector("a.np-btn"); if (bk) { bk.innerHTML = "Pick My Time &rsaquo;"; bk.classList.add("np-go"); try { bk.focus(); } catch (x) {} }"""
)
js, k = OLD.subn(lambda m: NEW, js, count=1)
if k != 1:
    sys.exit("popup_book_first: success line not found in popup.js")

CSS_ANCHOR = '".np-btn:hover{filter:brightness(1.04)}",'
CSS_NEW = (CSS_ANCHOR + '\n'
    '      ".np-ok b{display:block;font-size:1.06rem;margin-bottom:6px}",\n'
    '      ".np-done .np-sub,.np-done .np-exp,.np-done .np-exist,.np-done .np-consent{display:none}",\n'
    '      ".np-go{font-size:1.14rem;padding:18px 20px;margin-top:14px;box-shadow:0 8px 22px rgba(201,79,116,.35)}",')
if CSS_ANCHOR not in js:
    sys.exit("popup_book_first: style anchor not found in popup.js")
js = js.replace(CSS_ANCHOR, CSS_NEW, 1)
open(P, "w", encoding="utf-8").write(js)
print("popup_book_first: popup now leads into booking after the form")

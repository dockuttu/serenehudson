#!/usr/bin/env python3
"""consult_book_first.py - build step (Dec 2026): on every built page, the consult form's
thank-you block leads with a big "Pick My Time" booking button instead of "we'll reach out".
Catches pages whose form block was not regenerated from common.py. Idempotent."""
import os, re
PAT = re.compile(
    r'<h3>Thank you &mdash; we got your request\.</h3>\s*'
    r'<p>A member of our team will reach out within one business day\. Prefer not to wait\? '
    r'<a href="([^"]+)" target="_blank" rel="noopener">Book online now</a> or ')
def new(m):
    return ('<h3>You&rsquo;re in &mdash; pick your time now.</h3>\n'
            '        <p>We have your request. Choosing a time takes about a minute.</p>\n'
            '        <p><a class="btn zf-book" href="%s" target="_blank" rel="noopener" style="display:inline-block;font-size:1.1rem;padding:16px 34px;margin:6px 0 10px">Pick My Time &rsaquo;</a></p>\n'
            '        <p style="font-size:.92em;opacity:.85">Prefer to talk first? We&rsquo;ll also reach out within one business day, or '
            % m.group(1))
n = left = 0
for dp, dn, fn in os.walk("bundle/site"):
    for f in fn:
        if not f.endswith(".html"): continue
        p = os.path.join(dp, f)
        s = open(p, encoding="utf-8").read()
        if "we got your request.</h3>" not in s: continue
        t, k = PAT.subn(new, s)
        if k: open(p, "w", encoding="utf-8").write(t); n += 1
        if "we got your request.</h3>" in t: left += 1; print("  !! old thank-you wording still in", p)
print("consult_book_first: %d page(s) updated, %d left on old wording" % (n, left))

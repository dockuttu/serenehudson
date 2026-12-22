#!/usr/bin/env python3
"""journal_signup.py - "The Long View" weekly-note sign-up box (Dec 2026).
Adds one sign-up box above the footer on the pages named in PAGES. Name + email only. Posts in the
background to the serenemedspas.com lead relay tagged "Journal sign-up", which stores it in Zoho as
email-only / do-not-text. Idempotent. Usage: python3 journal_signup.py bundle/site"""
import os, sys

def box(host):
    return '''<section id="journal-signup" style="background:#f3ece6;padding:46px 18px">
<div style="max-width:660px;margin:0 auto;text-align:center">
<div style="font-size:14px;letter-spacing:2px;text-transform:uppercase;font-weight:700;color:#8a6a2f;margin-bottom:8px">The Long View</div>
<h2 style="margin:0 0 10px;color:#184d54">Get Dr. Arora&rsquo;s weekly note</h2>
<p style="margin:0 auto 20px;max-width:540px;font-size:18px;line-height:1.55;font-weight:500;color:#1a1f21">One short email every Sunday on aging well, written by Robin Arora, MD. Plain facts, no hype. Unsubscribe any time.</p>
<form id="lv-form" action="https://serenemedspas.com/api/lead" method="POST" accept-charset="UTF-8" novalidate style="display:flex;flex-wrap:wrap;gap:10px;justify-content:center">
<input type="hidden" name="actionType" value="TGVhZHM=">
<input type="hidden" name="Lead Status" value="Contacted">
<input type="hidden" name="LEADCF1" value="Journal sign-up: %s">
<input type="text" name="aG9uZXlwb3Q" value="" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0">
<input type="text" name="First Name" maxlength="40" placeholder="First name" aria-label="First name" autocomplete="given-name" required style="flex:1 1 150px;min-width:0;padding:14px 16px;font-size:17px;color:#1a1f21;border:1.5px solid #b9aa9c;border-radius:10px;background:#fff">
<input type="text" name="Last Name" maxlength="40" placeholder="Last name" aria-label="Last name" autocomplete="family-name" required style="flex:1 1 150px;min-width:0;padding:14px 16px;font-size:17px;color:#1a1f21;border:1.5px solid #b9aa9c;border-radius:10px;background:#fff">
<input type="email" name="Email" maxlength="100" placeholder="Email" aria-label="Email" autocomplete="email" inputmode="email" required style="flex:2 1 240px;min-width:0;padding:14px 16px;font-size:17px;color:#1a1f21;border:1.5px solid #b9aa9c;border-radius:10px;background:#fff">
<button type="submit" style="flex:1 1 100%%;padding:15px 22px;font-size:18px;font-weight:700;color:#fff;background:#184d54;border:0;border-radius:28px;cursor:pointer">Send me the weekly note</button>
<span id="lv-err" role="alert" style="flex:1 1 100%%;font-size:16px;font-weight:600;color:#a3312a"></span>
</form>
<p id="lv-done" hidden style="margin:6px 0 0;font-size:19px;font-weight:700;color:#184d54">&#10003; You&rsquo;re on the list. Watch for the next note on Sunday morning.</p>
<p style="margin:14px 0 0;font-size:14px;line-height:1.5;color:#3d4649">We only use your email to send the note. We never sell your information.</p>
</div>
<script>(function(){var f=document.getElementById("lv-form");if(!f)return;f.addEventListener("submit",function(e){e.preventDefault();var er=document.getElementById("lv-err"),g=function(n){return f.querySelector('[name="'+n+'"]')};er.textContent="";if(!g("First Name").value.trim()||!g("Last Name").value.trim()){er.textContent="Please enter your first and last name.";return}if(!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]{2,}$/.test(g("Email").value.trim())){er.textContent="Please enter a valid email address.";return}var b=f.querySelector("button");b.disabled=true;b.textContent="Sending...";var done=function(){f.hidden=true;f.style.display="none";document.getElementById("lv-done").hidden=false};try{fetch(f.action,{method:"POST",mode:"no-cors",headers:{"Content-Type":"application/x-www-form-urlencoded"},body:new URLSearchParams(new FormData(f)).toString()}).then(done,function(){b.disabled=false;b.textContent="Send me the weekly note";er.textContent="That did not go through. Please try again."})}catch(x){f.submit()}})})();</script>
</section>
''' % host

if __name__ == "__main__":
    root = sys.argv[1]; host = sys.argv[2]; pages = sys.argv[3:]
    n = 0
    for rel in pages:
        p = os.path.join(root, rel, "index.html") if rel else os.path.join(root, "index.html")
        if not os.path.exists(p): print("  journal_signup: no page", p); continue
        s = open(p, encoding="utf-8").read()
        if 'id="journal-signup"' in s: continue
        i = s.rfind("<footer")
        if i < 0: print("  journal_signup: no footer in", p); continue
        open(p, "w", encoding="utf-8").write(s[:i] + box(host) + s[i:]); n += 1
    print("journal_signup: box added to %d page(s)" % n)

# -*- coding: utf-8 -*-
# Shared components for all Hudson pages (nav mega-menu, footer, areas-served, schema)
LOGO = "https://serenemedspas.com/wp-content/uploads/2024/11/Serene_Logo-1024x574.png"
# ---- Mangomint online booking: deep links to the right consultation ----
MM = "https://booking.mangomint.com/serenemedspa?serviceId=%s"
BOOK = MM % 321                      # Free Consultation — default "Book" everywhere
BOOK_MAP = {
 "ultherapy": MM % 322,             # Ultherapy Consultation
 "halo": MM % 444,                  # Sciton Halo Hybrid Laser - Full Face (Nov 1 2026)
 "sciton-moxi": MM % 446,           # Sciton BBL HEROic + MOXI - Same Visit (Nov 1 2026)
 "medical-facials": MM % 323,       # Acne Consultation
 "emsculpt-neo": MM % 324, "evolve-x": MM % 324, "bodytite": MM % 324, "facetite": MM % 324, "quantumrf": MM % 324, "accutite": MM % 324,
 "forma": MM % 324, "liposuction": MM % 324, "lipomelt": MM % 324,   # Body Contouring Consultation
 "mens-sexual-wellness": MM % 325, "womens-sexual-wellness": MM % 325,  # Sexual Wellness Consultation
 "weight-loss": MM % 326,           # Weight Loss Consultation
 "alma-duo": MM % 325,   # Sexual Wellness Consultation
 "hormone-optimization": MM % 327,  # Hormone (Biöte) Consultation
 # ---- treatment services (book the treatment directly) ----
 "botox": MM % 328,                 # Wrinkle Relaxer (Botox · Dysport · Xeomin · Daxxify)
 "fillers": MM % 329, "lip-filler": MM % 329, "cheek-filler": MM % 329,
 "under-eye-filler": MM % 329, "jawline-filler": MM % 329, "chin-filler": MM % 329,  # Dermal Filler
 "skinvive": MM % 330,              # Skinvive
 "sculptra": MM % 331,              # Sculptra
 "kybella": MM % 332,               # Kybella (per vial)
 "thread-lift": MM % 337,           # PDO Thread Lift
 "pdrn": MM % 116, "microneedling": MM % 16,   # Vampire Facial   # Microneedling with PDRN (direct booking, Nov 2 2026)
 "spider-veins": MM % 338, "under-eye-prp": MM % 333, "kenalog": MM % 334, "laser-hair-removal": MM % 339,          # Spider Vein Sclerotherapy
}
def book_for(slug): return BOOK_MAP.get(slug, BOOK)

# category -> list of (slug, label)
CATEGORIES = [
 ("Injectables", [
   ("botox","Botox"), ("fillers","Dermal Fillers"), ("lip-filler","Lip Filler"),
   ("cheek-filler","Cheek Filler"), ("under-eye-filler","Under-Eye Filler"),
   ("jawline-filler","Jawline Filler"), ("chin-filler","Chin Filler"),
   ("skinvive","Skinvive"), ("kybella","Kybella"), ("sculptra","Sculptra"),
   ("under-eye-prp","Under-Eye PRP / PRF"), ("kenalog","Kenalog Injections"),
 ]),
 ("Skin & Facials", [
   ("morpheus8","Morpheus8"), ("define","Define by InMode"), ("ultherapy","Ultherapy"), ("laser-facial","Laser Facial"), ("chemical-peels","Chemical Peels"),
   ("hydrafacial","HydraFacial"), ("diamondglow","DiamondGlow"),
   ("medical-facials","Medical Facials"), ("hyperpigmentation","Hyperpigmentation & Melasma"),
 ]),
 ("Laser", [
   ("laser-skin","Laser Skin Resurfacing"), ("halo","Halo Hybrid Laser"), ("sciton-moxi","MOXI"), ("opus-plasma","Opus Plasma"), ("harmony-bio-boost","Harmony Bio-Boost"), ("photofacial","BBL &amp; IPL Photofacial"), ("lumecca","Lumecca Peak IPL"), ("optimasmax","OptimasMAX by InMode"),
   ("laser-hair-removal","Laser Hair Removal"), ("laser-tattoo-removal","Laser Tattoo Removal"),
   ("laser-nail-fungus","Laser Nail Fungus"),
 ]),
 ("Body &amp; Contouring", [
   ("emsculpt-neo","EMSCULPT NEO"), ("evolve-x","EvolveX"), ("bodytite","BodyTite"),
   ("facetite","FaceTite"), ("accutite","AccuTite"), ("quantumrf","QuantumRF"), ("forma","Forma Skin Tightening"),
   ("liposuction","Liposuction &amp; Fat Transfer"), ("lipomelt","Lipomelt (Red Light)"),
   ("weight-loss","Medical Weight Loss"), ("sculptra-bbl","Sculptra BBL"),
 ]),
 ("Regenerative &amp; Hair", [
   ("microneedling","Microneedling &amp; PRP"), ("pdrn","PDRN Salmon DNA"), ("thread-lift","PDO Thread Lift"),
   ("prp-hair-restoration","Hair Restoration"), ("alma-ted","Alma TED Hair Restoration"),
 ]),
 ("Wellness", [
   ("house-calls","House Calls &amp; Botox Parties"),
   ("iv-therapy","IV Therapy"),
   ("longevity","Longevity &amp; NAD+"),
   ("hormone-optimization","Hormone Optimization"),
   ("alma-duo","Alma Duo Shockwave"), ("mens-sexual-wellness","Men's Sexual Wellness"), ("womens-sexual-wellness","Women's Sexual Wellness"),
   ("spider-veins","Spider Vein Treatment"),
 ]),
]

ALL_SLUGS = [s for _,items in CATEGORIES for s,_ in items]

# local SEO
AREA_TOWNS = ["Hudson","Stow","Cuyahoga Falls","Twinsburg","Aurora","Streetsboro","Macedonia","Kent","Tallmadge","Northfield", "Akron", "Solon"]
CITY_LINKS = {"Akron":"/med-spa-akron-oh/", "Stow":"/med-spa-stow-oh/", "Cuyahoga Falls":"/med-spa-cuyahoga-falls-oh/", "Twinsburg":"/med-spa-twinsburg-oh/", "Solon":"/med-spa-solon-oh/", "Aurora":"/med-spa-aurora-oh/", "Kent":"/med-spa-kent-oh/", "Streetsboro":"/med-spa-streetsboro-oh/", "Macedonia":"/med-spa-macedonia-oh/", "Brecksville":"/med-spa-brecksville-oh/", "Medina":"/med-spa-medina-oh/", "Chagrin Falls":"/med-spa-chagrin-falls-oh/"}
def _area_tag(t):
    return ('<a href="%s">%s</a>' % (CITY_LINKS[t], t)) if t in CITY_LINKS else ('<span>%s</span>' % t)
AREA_SERVED = (
  [{"@type":"AdministrativeArea","name":n+" County, OH"} for n in ["Summit","Portage","Cuyahoga","Geauga"]] +
  [{"@type":"City","name":t+", OH"} for t in ["Hudson","Stow","Cuyahoga Falls","Twinsburg","Aurora","Streetsboro","Macedonia","Kent"]]
)

def _mega():
    cols=[]
    for cat, items in CATEGORIES:
        links = "".join('<a href="/%s/">%s</a>' % (s,l) for s,l in items)
        cols.append('<div class="mcol"><h5>%s</h5>%s</div>' % (cat, links))
    return '<div class="mega">%s</div>' % "".join(cols)

NAV = '''<header>
  <div class="wrap nav">
    <a href="/"><img src="%s" alt="Serene Med Spa — Hudson"></a>
    <ul>
      <li class="has-drop"><a href="/#services">Treatments &#9662;</a>
        %s
      </li>
      <li><a href="/pricing/">Pricing</a></li>
      <li><a href="/shop/">Shop</a></li>
      <li><a href="/before-after/">Gallery</a></li>
      <li class="has-drop"><a href="#" onclick="return false">Locations &#9662;</a>
        <div class="mega loc-mini">
          <a href="https://hudson.serenemedspas.com/">Hudson, OH</a>
          <a href="https://barboursville.serenemedspas.com/">Barboursville, WV</a>
        </div>
      </li>
      <li class="has-drop"><a href="#" onclick="return false">About &#9662;</a>
        <div class="mega loc-mini">
          <a href="/#about">About Serene</a>
          <a href="/#reviews">Reviews</a>
          <a href="https://blog.serenemedspas.com/">Blog</a>
          <a href="/#consult">Contact</a>
        </div>
      </li>
    </ul>
    <a class="btn nav-book" href="%s" target="_blank" rel="noopener">Book Now</a>
    <button class="menu-toggle" aria-label="Menu" onclick="var u=document.querySelector('.nav ul');u.style.display=u.style.display==='flex'?'none':'flex'">&#9776;</button>
  </div>
</header>''' % (LOGO, _mega(), BOOK)

# curated footer treatments (flagship)
_FOOT_ITEMS = [("botox","Botox"),("fillers","Dermal Fillers"),("lip-filler","Lip Filler"),
  ("morpheus8","Morpheus8"),("emsculpt-neo","EMSCULPT NEO"),("laser-hair-removal","Laser Hair Removal"),
  ("hydrafacial","HydraFacial"),("microneedling","Microneedling"),("weight-loss","Medical Weight Loss")]
FOOTER_TREAT = '''      <div>
        <h4>Treatments</h4>
        <ul>
%s
          <li><a href="/#services">All Treatments</a></li>
        </ul>
      </div>''' % "\n".join('          <li><a href="/%s/">%s</a></li>'%(s,l) for s,l in _FOOT_ITEMS)

FOOTER = '''<footer>
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <img src="%s" alt="Serene Med Spa" style="filter:brightness(0) invert(1)">
        <p style="max-width:320px">Physician-led medical spa &amp; wellness in Hudson, Ohio, proudly serving Summit, Portage, Cuyahoga &amp; Geauga counties. Natural results, personalized plans, and care you can trust.</p>
      </div>
%s
      <div>
        <h4>Contact</h4>
        <ul>
          <li>50 W Streetsboro St, Ste 2</li>
          <li>Hudson, OH 44236</li>
          <li><a href="tel:+13304605915">(330) 460-5915</a></li>
          <li><a href="%s" target="_blank" rel="noopener">Book Now</a></li>
          <li><a href="/xperience-rewards/">Xperience+ Rewards</a></li>
          <li style="margin-top:10px;font-weight:600">Also in Barboursville, WV</li>
          <li><a href="https://serenemedspas.com/locations/huntington-barboursville-wv/">Visit our WV location &rsaquo;</a></li>
          <li style="margin-top:10px;font-weight:600">Telehealth with Dr. Arora</li>
          <li><a href="tel:+13307752452">(330) 775-2452</a></li>
          <li><a href="sms:+13307752452">Text us: (330) 775-2452</a></li>
          <li><a href="https://spruce.care/serene-telehealth" target="_blank" rel="noopener">Message Dr. Arora securely &rsaquo;</a></li>
        </ul>
      </div>
    </div>
    <div class="foot-areas">Areas we serve: <a href="/med-spa-akron-oh/">Akron</a> &middot; <a href="/med-spa-stow-oh/">Stow</a> &middot; <a href="/med-spa-cuyahoga-falls-oh/">Cuyahoga Falls</a> &middot; <a href="/med-spa-twinsburg-oh/">Twinsburg</a> &middot; <a href="/med-spa-solon-oh/">Solon</a> &middot; <a href="/med-spa-aurora-oh/">Aurora</a> &middot; <a href="/med-spa-kent-oh/">Kent</a> &middot; <a href="/med-spa-streetsboro-oh/">Streetsboro</a> &middot; <a href="/med-spa-macedonia-oh/">Macedonia</a> &middot; <a href="/med-spa-brecksville-oh/">Brecksville</a> &middot; <a href="/med-spa-medina-oh/">Medina</a> &middot; <a href="/med-spa-chagrin-falls-oh/">Chagrin Falls</a></div>
    <div class="foot-bottom">&copy; 2026 Serene Med Spa, Hudson OH. All rights reserved.</div>
  </div>
</footer>''' % (LOGO, FOOTER_TREAT, BOOK)

def areas_section(treatment="care"):
    tags = "".join(_area_tag(t) for t in AREA_TOWNS)
    return '''<section class="areas" id="areas">
  <div class="wrap reveal" style="text-align:center">
    <div class="eyebrow" style="justify-content:center">Proudly Serving</div>
    <h2>Hudson &amp; the Surrounding Communities</h2>
    <p style="max-width:680px;margin:0 auto 22px;color:var(--muted)">Conveniently located in Hudson, Serene Med Spa welcomes patients seeking %s from across Summit, Portage, Cuyahoga, and Geauga counties &mdash; including the communities below and the greater Akron&ndash;Cleveland area.</p>
    <div class="area-tags">%s</div>
  </div>
</section>''' % (treatment, tags)

# ---- engagement components (sticky bar, stats, brands, financing, reviews) ----
STICKY_BAR = '''<div class="mbar">
  <a class="mbar-call" href="tel:+13304605915">&#9742;&nbsp; Call</a>
  <a class="mbar-book" href="%s" target="_blank" rel="noopener">Book Now</a>
</div>''' % BOOK

exec(open("tech_logos.py").read())  # Alma device logos (tech_strip / device_badge / TECH_CSS)
TECH_STRIP = tech_strip(["alma","harmony-bio-boost","opus-plasma","alma-ted","alma-duo"]) + tech_strip(["botox-cosmetic","juvederm","skinvive","kybella","diamondglow","alle"], "Injectables &amp; Skin &middot; Allergan Platinum Partner") + tech_strip(["evolvex","ignite","define","optimasmax","lumecca-peak","fusion","forma","empowerrf","morpheus8","morpheus8-burst","morpheus8v","formav"], "InMode &middot; Morpheus8 Verified Provider") + tech_strip(["biote","obagi"], "Hormones &amp; Medical-Grade Skincare")

PARTNER_BADGES = '''<div class="partners reveal">
      <a href="/ultherapy/" title="Ultherapy PRIME provider"><img src="/img/badges/ultherapy-prime.png" alt="Ultherapy PRIME provider" class="badge-wide" loading="lazy"></a>
      <a href="/xperience-rewards/" title="Merz Aesthetics ELITE+ Provider"><img src="/img/badges/merz-elite-plus.png" alt="Merz Aesthetics ELITE+ Provider" class="badge-round" loading="lazy" width="260" height="260"></a>
      <a href="/xperience-rewards/" title="Xperience+ Rewards Program"><img src="/img/badges/xperience-plus.png" alt="Xperience+ Rewards Program by Merz Aesthetics" class="badge-xp" loading="lazy"></a>
      <a href="/hormone-optimization/" title="Biote Certified Provider"><img src="/img/badges/biote-certified-provider.webp" alt="Biote Certified Provider" class="badge-round" loading="lazy"></a>
      <a href="/morpheus8/" title="InMode Morpheus8 Verified Provider"><img src="/img/badges/inmode-morpheus8-verified.png" alt="InMode Morpheus8 Verified Provider" class="badge-round" loading="lazy"></a>
      <span title="Allergan Partner Privileges — Platinum 2026"><img src="/img/badges/allergan-app-platinum-2026.png" alt="Allergan Partner Privileges — Platinum Partner 2026" class="badge-app" loading="lazy"></span>
      <span title="Galderma ASPIRE Member 2026"><img src="/img/badges/galderma-aspire-member-2026.png" alt="Galderma ASPIRE Member 2026 — Galderma Practice Rewards" class="badge-round" loading="lazy" width="440" height="440"></span>
    </div>'''

STATS_BRANDS = '''<section class="stats">
  <div class="wrap">
    <div class="stat-row reveal">
      <div class="stat"><b data-count="2">0</b><span>Board-Certified Physicians</span></div>
      <div class="stat"><b>5&#9733;</b><span>Google-Rated Care</span></div>
      <div class="stat"><b data-count="100" data-suffix="%">0</b><span>Physician-Led</span></div>
      <div class="stat"><b data-count="39" data-suffix="+">0</b><span>Treatments Offered</span></div>
    </div>
    <div class="brands reveal">
      <span>Botox</span><span>Juv&eacute;derm</span><span>Sculptra</span><span>Morpheus8</span><span>HydraFacial</span><span>Bi&ouml;te</span>
    </div>
    ''' + PARTNER_BADGES + '''
    ''' + TECH_STRIP + '''
  </div>
</section>'''

FINANCE_BAND = '''<div class="finance"><div class="wrap reveal">
  <span>&#128179; Flexible financing &amp; membership options available &mdash; ask us about the best fit at your visit.</span>
  <a class="btn btn-outline" href="%s" target="_blank" rel="noopener">Book a Consultation</a>
</div></div>''' % BOOK

REVIEWS_SECTION = '''<section class="tint-blush" id="reviews">
  <div class="wrap">
    <div class="section-head reveal"><div class="eyebrow">Loved by Hudson</div><h2>What Our Patients Say</h2></div>
    <div class="rev-grid">
      <div class="rev reveal"><div class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div><p>"Dr. Shweta Arora is skilled with fillers &amp; Botox. She listens to your concerns and looks at your face to see what is needed! I look and feel 10 yrs younger after the first visit. She starts conservatively which is nice if it&rsquo;s your first time."</p><div class="who">&mdash; Dbeauty Angel</div></div>
      <div class="rev reveal"><div class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div><p>"Dr Arora is the best! So considerate and patient. Took the time to answer my many questions without trying to rush me out. Extremely thorough and knowledgeable. I recommend emphatically. He does not disappoint."</p><div class="who">&mdash; Roseann Cerrito</div></div>
      <div class="rev reveal"><div class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div><p>"Great service and great staff. Very helpful with any questions. I always leave feeling taken care of and looking my best."</p><div class="who">&mdash; Christopher Cross</div></div>
    </div>
    <p class="rev-note">&#9733;&#9733;&#9733;&#9733;&#9733; Verified reviews from our patients on Google</p>
  </div>
</section>'''

# ---- per-treatment aftercare ----
exec(open("aftercare_data.py").read())  # AFTERCARE, AC_ALIAS

# ---- Google review CTA (shown at the end of the aftercare block) ----
# Hudson Business Profile review link, from Google Business Profile > Ask for reviews.
GOOGLE_REVIEW_URL = "https://g.page/r/CT5jS0zOs22oEBM/review"
REVIEW_CTA = ('    <div class="reveal serene-review-cta" style="margin:28px 0 4px;padding:24px 22px;border-radius:14px;'
  'background:#f3f7f5;border:1px solid #cfe0d8;text-align:center">'
  '<p style="font-size:23px;font-weight:800;color:#0f2f26;margin:0 0 6px">How was your visit?</p>'
  '<p style="font-size:18px;font-weight:500;color:#1a1a1a;margin:0 0 16px">'
  'If we took good care of you, a quick Google review helps other people in Hudson find us. It takes about thirty seconds.</p>'
  '<p style="margin:0"><a href="%s" target="_blank" rel="noopener" '
  'style="display:inline-block;padding:13px 28px;border-radius:999px;background:#1f5c4a;color:#fff;'
  'font-weight:700;font-size:18px;text-decoration:none">Leave a Google review</a></p></div>') % GOOGLE_REVIEW_URL

def aftercare_html(slug):
    key = AC_ALIAS.get(slug)
    if not key or key not in AFTERCARE: return ""
    d = AFTERCARE[key]
    cols = "\n".join(
      '      <div class="ac-col reveal"><h3>%s</h3><ul>%s</ul></div>'
      % (h, "".join("<li>%s</li>" % b for b in bl)) for h, bl in d["cols"])
    parts = ['<section class="aftercare" id="aftercare">',
      '  <div class="wrap">',
      '    <div class="section-head reveal"><div class="eyebrow">After Your Visit</div><h2>Aftercare</h2><p>%s</p></div>' % d["intro"],
      '    <div class="ac-grid">', cols, '    </div>']
    if d.get("normal"):
        parts.append('    <div class="ac-strip reveal"><span class="ac-lbl">What&rsquo;s normal</span><div class="ac-tags">%s</div></div>'
                     % "".join("<span>%s</span>" % n for n in d["normal"]))
    if d.get("urgent"):
        parts.append('    <div class="ac-strip ac-alert reveal"><span class="ac-lbl">&#9888; Call your provider if you experience</span><div class="ac-tags">%s</div></div>'
                     % "".join("<span>%s</span>" % u for u in d["urgent"]))
    if d.get("results"):
        parts.append('    <p class="ac-results reveal"><strong>Results:</strong> %s</p>' % d["results"])
    parts.append('    <p class="ac-note">General guidance from Serene Med Spa &mdash; always follow the specific instructions your provider gives you. Questions? Call <a href="tel:+13304605915">(330)&nbsp;460-5915</a>.</p>')
    parts += ['  </div>', '</section>']
    return "\n".join(parts)

# ---- real-photo hero mapping (per-slug -> /img file) ----
HERO_MAP = {
 "botox":"botox-inject","fillers":"filler-inject","lip-filler":"lip-inject",
 "cheek-filler":"filler-inject","under-eye-filler":"filler-inject","jawline-filler":"filler-inject",
 "chin-filler":"filler-inject","skinvive":"filler-inject","kybella":"filler-inject","sculptra":"filler-inject",
 "morpheus8":"morpheus8","ultherapy":"morpheus8","laser-facial":"laser","chemical-peels":"facial-2","hydrafacial":"hydrafacial",
 "diamondglow":"facial-4","medical-facials":"facial-room","hyperpigmentation":"skin-analysis",
 "laser-skin":"laser","harmony-bio-boost":"laser","opus-plasma":"laser","photofacial":"laser","laser-hair-removal":"laser","laser-tattoo-removal":"laser",
 "laser-nail-fungus":"laser","emsculpt-neo":"room-1","evolve-x":"morpheus8","bodytite":"morpheus8",
 "facetite":"morpheus8","forma":"morpheus8","liposuction":"dr-arora","lipomelt":"morpheus8","weight-loss":"dr-arora",
 "microneedling":"morpheus8","pdrn":"morpheus8","thread-lift":"filler-inject","under-eye-prp":"filler-inject","kenalog":"botox-inject","sculptra-bbl":"dr-arora","prp-hair-restoration":"hair-ted","alma-ted":"hair-ted",
 "iv-therapy":"facial-room","longevity":"room-1","peptide-therapy":"skin-analysis","hormone-optimization":"dr-arora",
 "mens-sexual-wellness":"dr-arora","alma-duo":"dr-arora","womens-sexual-wellness":"dr-arora","spider-veins":"laser",
}
def hero_for(slug):
    return HERO_MAP.get(slug, "facial-3")

# ---- Real Results before/after gallery ----
RESULTS_SECTION = '''<section class="results" id="results">
  <div class="wrap">
    <div class="section-head reveal"><div class="eyebrow">Real Patients</div><h2>Real Results</h2></div>
    <div class="res-grid">
      <figure class="res reveal"><img loading="lazy" src="/img/ba-forehead.jpg" alt="Before and after wrinkle-relaxer treatment at Serene Med Spa Hudson"><figcaption>Wrinkle Relaxer &mdash; Before &amp; After</figcaption></figure>
      <figure class="res reveal"><img loading="lazy" src="/img/ba-cheek.jpg" alt="Before and after dermal filler at Serene Med Spa Hudson"><figcaption>Dermal Filler &mdash; Before &amp; After</figcaption></figure>
      <figure class="res reveal"><img loading="lazy" src="/img/ba-lip.jpg" alt="Before and after lip filler at Serene Med Spa Hudson"><figcaption>Lip Filler &mdash; Before &amp; After</figcaption></figure>
      <figure class="res reveal"><img loading="lazy" src="/img/m8-result.jpg" alt="Before and after Morpheus8 skin resurfacing"><figcaption>Morpheus8 &mdash; Before &amp; After</figcaption></figure>
    </div>
    <p class="rev-note">Individual results may vary. Photos of our own patients, shared with consent.</p>
  </div>
</section>'''

# ---- HubSpot lead form (Request a Consultation) ----
CONSULT_SECTION = '''<section class="consult" id="consult">
  <div class="wrap">
    <div class="section-head reveal"><div class="eyebrow">Get In Touch</div><h2>Request a Consultation</h2><p>Tell us what you&rsquo;re interested in and our team will reach out to schedule your visit.</p></div>
    <div class="consult-card reveal">
      <form class="zf" id="zf-consult" action="https://crm.zoho.com/crm/WebToLeadForm" method="POST" accept-charset="UTF-8" novalidate>
        <input type="hidden" name="xnQsjsdp" value="e5385e377b2acd984e8f99f482fa523aca74fd504e9c95efc8f36b5a40b54096">
        <input type="hidden" name="xmIwtLD" value="9f219afdcf0277dcbbad173fdabd75a85b737bcdda8af4aa1007d742d3cd723b2400a4d60636f5a7bcfe7cb9f07f7852">
        <input type="hidden" name="actionType" value="TGVhZHM=">
        <input type="hidden" name="returnURL" value="https://hudson.serenemedspas.com/thank-you/">
        <input type="hidden" name="zc_gad" id="zc_gad" value="">
        <input type="hidden" name="Lead Status" value="Not Contacted">
        <input type="hidden" name="LEADCF1" id="zf-src" value="Website form: hudson.serenemedspas.com">
        <input type="text" name="aG9uZXlwb3Q" value="" tabindex="-1" autocomplete="off" class="zf-hp" aria-hidden="true">
        <div class="zf-grid">
          <div class="zf-field"><label for="zf-fn">First name</label><input type="text" id="zf-fn" name="First Name" maxlength="40" autocomplete="given-name"></div>
          <div class="zf-field"><label for="zf-ln">Last name <span>*</span></label><input type="text" id="zf-ln" name="Last Name" maxlength="80" required autocomplete="family-name"></div>
          <div class="zf-field"><label for="zf-em">Email <span>*</span></label><input type="email" id="zf-em" name="Email" maxlength="100" required autocomplete="email" inputmode="email"></div>
          <div class="zf-field"><label for="zf-ph">Phone <span>*</span></label><input type="tel" id="zf-ph" name="Phone" maxlength="30" required autocomplete="tel" inputmode="tel"></div>
          <div class="zf-field zf-full"><label for="zf-loc">Preferred location</label><select id="zf-loc" name="LEADCF3"><option value="Hudson, OH" selected>Hudson, OH</option><option value="Barboursville, WV">Barboursville, WV</option></select></div>
          <div class="zf-field zf-full"><label for="zf-msg">What are you interested in?</label><textarea id="zf-msg" name="Description" rows="4" placeholder="e.g. Botox for forehead lines, a weight-loss consult, Morpheus8 &hellip;"></textarea></div><p class="zf-field zf-full zf-privacy" style="margin:-4px 0 0;font-size:13px;line-height:1.45;color:#6b5a68">Please don&rsquo;t include medical details here. For health questions or medical information, use our <a href="https://form.jotform.com/262783362495064" target="_blank" rel="noopener">secure form</a>.</p>
        </div>
        <p class="zf-fine">By submitting, you agree to be contacted by Serene Med Spa about your request. We never sell your information.</p>
        <div class="zf-actions"><button type="submit" class="btn zf-btn">Request Consultation</button><span class="zf-err" id="zf-err" role="alert"></span></div>
      </form>
      <div class="zf-done" id="zf-done" hidden>
        <div class="zf-done-icon">&#10003;</div>
        <h3>You&rsquo;re in &mdash; pick your time now.</h3>
        <p>We have your request. Choosing a time takes about a minute.</p>
        <p><a class="btn zf-book" href="%(book)s" target="_blank" rel="noopener" style="display:inline-block;font-size:1.1rem;padding:16px 34px;margin:6px 0 10px">Pick My Time &rsaquo;</a></p>
        <p style="font-size:.92em;opacity:.85">Prefer to talk first? We&rsquo;ll also reach out within one business day, or call <a href="%(tel)s">%(phone)s</a>.</p>
      </div>
    </div>
  </div>
  <script>
  (function(){
    var f=document.getElementById('zf-consult'); if(!f) return;
    var src=document.getElementById('zf-src'); if(src) src.value='Website form: '+location.host+location.pathname;
    var err=document.getElementById('zf-err'), btn=f.querySelector('.zf-btn');
    f.addEventListener('submit',function(e){
      e.preventDefault(); err.textContent='';
      var bad=[].slice.call(f.querySelectorAll('[required]')).filter(function(i){return !i.value.trim();});
      var em=document.getElementById('zf-em');
      if(bad.length){bad[0].focus();err.textContent='Please fill in the required fields.';return;}
      if(!/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(em.value.trim())){em.focus();err.textContent='Please enter a valid email address.';return;}
      btn.disabled=true; btn.textContent='Sending\u2026';
      var data=new FormData(f);
      fetch(f.action,{method:'POST',body:new URLSearchParams(data),mode:'no-cors',credentials:'omit'}).then(function(){
        f.hidden=true; var d=document.getElementById('zf-done'); d.hidden=false; d.scrollIntoView({behavior:'smooth',block:'center'});
        try{ if(window.gtag){ gtag('event','generate_lead',{event_category:'form',event_label:'consult'}); } }catch(x){}
      }).catch(function(){ f.submit(); });
    });
  })();
  </script>
</section>''' % dict(book=BOOK, tel="tel:+13304605915", phone="(330)&nbsp;460-5915")

SCRIPTS = '''<script>
  document.querySelectorAll('.faq button').forEach(function(b){b.addEventListener('click',function(){var f=b.parentElement,ans=f.querySelector('.ans'),open=f.classList.contains('open');document.querySelectorAll('.faq').forEach(function(x){x.classList.remove('open');x.querySelector('.ans').style.maxHeight=null;});if(!open){f.classList.add('open');ans.style.maxHeight=ans.scrollHeight+'px';}});});
  var io=new IntersectionObserver(function(e){e.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target);}});},{threshold:.12});
  document.querySelectorAll('.reveal').forEach(function(el){io.observe(el);});
  (function(){var done=false;function run(){if(done)return;var s=document.querySelector('.stats');if(!s)return;var r=s.getBoundingClientRect();if(r.top<innerHeight-40&&r.bottom>0){done=true;document.querySelectorAll('.stat b[data-count]').forEach(function(el){var t=+el.getAttribute('data-count'),suf=el.getAttribute('data-suffix')||'',c=0,step=Math.max(1,Math.ceil(t/45));var iv=setInterval(function(){c+=step;if(c>=t){c=t;clearInterval(iv);}el.textContent=c+suf;},22);});}}
  addEventListener('scroll',run,{passive:true});addEventListener('load',run);run();})();
</script>
<script src="/popup.js" defer></script>
<script>function loadScript(a){var b=document.getElementsByTagName("head")[0],c=document.createElement("script");c.type="text/javascript",c.src="https://tracker.metricool.com/resources/be.js",c.onreadystatechange=a,c.onload=a,b.appendChild(c)}loadScript(function(){beTracker.t({hash:"4fad2d9c5cf1e8aa5074457e8e5dfbdc"})});</script>'''
print("common loaded:", len(ALL_SLUGS), "services")

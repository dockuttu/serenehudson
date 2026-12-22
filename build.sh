#!/usr/bin/env bash
# build.sh — regenerate the entire Hudson site into bundle/site/
# Pure Python 3 stdlib, no external deps. Idempotent: safe to run repeatedly.
set -euo pipefail
cd "$(dirname "$0")"

echo "==> Building service pages"
python3 gen_pages.py
python3 build_cities.py
python3 build_aftercare.py        # /aftercare/ hub + 25 per-treatment post-care pages
python3 build_service_cities.py   # service+city landing pages (Search Console gap: ranked ~30, zero clicks)

echo "==> Building section pages"
python3 build_pricing.py
python3 build_obagi_shop.py   # Obagi store: /shop/, /shop/<product>/, /cart/, /obagi/, shop.js (old build_shop.py retired)
python3 build_merchant_feed.py  # Google Merchant Center: /merchant/obagi-products.xml + obagi-local-inventory.tsv
# blog moved to blog.serenemedspas.com (repo sereneblog); old /blog/ URLs 301 via bundle/nginx.conf
rm -rf bundle/site/blog 2>/dev/null || true
python3 fix_blog_links.py
python3 build_gallery.py
python3 build_housecalls.py
python3 build_hydration.py
python3 build_rewards.py
python3 build_easypay.py    # /easy-pay/ (Cherry + CareCredit) + Easy Pay styles
python3 build_labs.py        # /labs/ test guide pages
# NOTE: build_peptides.py is intentionally NOT run — the peptides page stays
# hidden (noindex/unlinked) until LegitScript certification clears. To bring it
# back later, add:  python3 build_peptides.py

echo "==> SEO trim (titles <=60, descriptions <=155)"
python3 seo_trim.py

echo "==> Generating sitemap.xml (indexable pages only)"
python3 build_thankyou.py
python3 patch_static_consult.py   # hand-built pages + popup.js -> Zoho form
python3 popup_book_first.py       # popup: after the form, lead straight into booking (Dec 2026)
python3 build_sitemap.py

echo "==> Cache-bust styles.css"
python3 complimentary_pass.py bundle/site   # "free consultation" -> "complimentary, no-commitment consultation"
python3 cachebust.py

# Sanity gate: the homepage must exist and be non-trivial, or we refuse to ship.
if [ ! -s bundle/site/index.html ] || [ "$(wc -c < bundle/site/index.html)" -lt 2000 ]; then
  echo "!!! build sanity check FAILED: bundle/site/index.html missing or too small" >&2
  exit 1
fi

echo "==> Build complete: $(find bundle/site -type f | wc -l) files in bundle/site/"

echo "==> Google Ads tag"
python3 build_wl_ads.py bundle/site   # ads-only /medical-weight-loss/ (noindex, no drug names)
python3 inject_gtag.py bundle/site
python3 inject_meta_pixel.py bundle/site   # Meta pixel 475660982946848

echo "==> Page guard (nav <-> built pages <-> deep links)"
python3 easypay_inject.py bundle/site   # Easy Pay band + nav/footer links on every page
python3 shop_inject.py bundle/site      # cart button (shop.js) + Shop nav/footer links on every page
python3 site_logos.py bundle/site      # brand/device logo strips + badges on every page (incl. hand-built)
python3 home_badges.py bundle/site      # Biote badge on the homepage
python3 tattoo_pricing.py bundle/site   # tattoo size guide + prices + 5+1 offer on /laser-tattoo-removal/
python3 home_obagi.py bundle/site       # Obagi authorized-provider logo + skincare band on the homepage
python3 home_merz.py bundle/site        # Merz Aesthetics ELITE+ provider status on the homepage
python3 complimentary_pass.py bundle/site   # again, for pages injected after cache-bust
python3 fix_charset.py bundle/site      # <meta charset> must be in the first 1024 bytes
python3 nav_longevity.py bundle/site   # Longevity link in static pages' mega-menu
python3 footer_telehealth.py bundle/site  # Serene telehealth (Spruce) lines in footers of hand-built pages
python3 seo_polish.py bundle/site
python3 seo_tech.py bundle/site      # schema cleanup + founder entities, default og:image, branded 404
python3 form_guard_inject.py bundle/site   # spam screening on lead forms + popup source tag
python3 local_sections.py bundle/site     # location-specific block on the top treatment pages
python3 hudson_copy.py bundle/site        # Hudson-written copy on the 10 most-searched treatment pages (Dec 2026 SEO: stop mirroring Barboursville)
python3 review_cta_inject.py bundle/site   # Google review ask at the end of every aftercare block
python3 ultherapy_results.py bundle/site   # Ultherapy PRIME before/after (Merz photos)
python3 lip_results.py bundle/site       # Lip filler before/after (Serene patients, Nov 2026)
python3 video_embeds.py bundle/site hudson   # Vimeo 'Watch' sections (Alma/SKNLAB videos) on treatment pages
python3 build_ads_pages.py bundle/site || echo "build_ads_pages: WARNING residual drug terms on an /lp/ page (see above)"   # LAST: ads-only /lp/* copies (noindex, no drug names) for Google Ads
python3 check_pages.py

echo "==> SEO targeting (final titles/descriptions for search)"
python3 seo_targeting.py bundle/site


echo "==> Phase 3: prefix + v2 shell (serenemedspas.com/hudson/)"
python3 v2_merge.py bundle/site
python3 lp_resanitize.py bundle/site || echo "lp_resanitize: WARNING residual drug terms on an /lp/ page (see above)"   # AFTER v2_merge: the main-site shell re-adds Botox/Dysport to /lp/ ad pages

# Nov 1 2026: Sciton Halo/BBL/MOXI arrived in Hudson — MOXI page and MOXI/BBL aftercare stubs removed; real pages build again.

echo "==> Text option before every Call option (Mangomint texting numbers)"
python3 add_text_links.py bundle/site || echo "add_text_links: WARNING (see above)"

echo "==> ABIM board-certification badge in every footer (after v2_merge, which rebuilds the shell)"
python3 abim_badge.py bundle/site
echo "==> HIPAA-compliant patient forms badge in every footer (after v2_merge, which rebuilds the shell)"
python3 hipaa_badge.py bundle/site /privacy-practices/ || echo "!!! hipaa_badge failed (continuing)" >&2
echo "==> LegitScript certification seal in every footer (just below the HIPAA badge)"
python3 legitscript_seal.py bundle/site || echo "!!! legitscript_seal failed (continuing)" >&2

echo "==> Offer landing pages for Google Ads (stripped-down, noindex; must run LAST)"
python3 build_offer_lp.py bundle/site hudson

echo "==> Women's intimate-wellness pages: hide promo + deal bars, add consult/price line, phone Book Now -> private consult (Nov 10 2026)"
python3 private_pages_focus.py bundle/site

echo "==> Remove CMA trademark names (O-Shot, P-Shot, Vampire Facial) from the built site (trademark notice, Nov 30 2026)"
python3 tm_scrub.py bundle/site

echo "==> Consult form thank-you leads with a Pick My Time booking button on every page (Dec 2026)"
python3 consult_book_first.py

echo "==> The Long View weekly-note sign-up box on the home and longevity pages (Dec 2026)"
python3 journal_signup.py bundle/site serenemedspas.com "" longevity

echo "==> Lead forms post to the serenemedspas.com /api/lead relay, not Zoho directly (bot filter, Nov 9 2026; must stay last)"
python3 lead_relay_rewrite.py bundle/site

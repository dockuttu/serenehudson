# -*- coding: utf-8 -*-
import os, json
exec(open("common.py").read())  # NAV, FOOTER, SCRIPTS, LOGO, BOOK, CONSULT_SECTION
URL="https://hudson.serenemedspas.com/pricing/"

from pricing_links import linked as _plink   # price rows link to their treatment page (see pricing_links.py)

def row(name, val, unit=""):
    u = ' <span class="unit">%s</span>' % unit if unit else ""
    if val is None:  # free
        val_html = '<span class="price-free">Free</span>'
    else:
        val_html = val + u
    return '<div class="price-row"><span class="price-name">%s</span><span class="price-lead"></span><span class="price-val">%s</span></div>' % (_plink(name), val_html)

def sub(t): return '<div class="sub">%s</div>' % _plink(t)

def rowaka(name, aka, val, unit=""):
    u = ' <span class="unit">%s</span>' % unit if unit else ""
    nm = '%s<span style="display:block;font-size:.76rem;color:var(--muted);font-weight:400;margin-top:2px">also known as the %s</span>' % (_plink(name), aka)
    return '<div class="price-row"><span class="price-name">%s</span><span class="price-lead"></span><span class="price-val">%s%s</span></div>' % (nm, val, u)

# ---- categories: (title, inner_html) ----
CATS=[]

CATS.append(("Injectables", sub("Dermal Fillers &mdash; Juv&eacute;derm") +
  row("Lip Filler &mdash; Full Syringe (1 mL)","$500")+row("Lip Filler &mdash; Half Syringe (0.5 mL, Mini Pout)","$300")+'<div class="price-row" style="border:0"><span class="price-name" style="font-size:.85rem;color:var(--ink)">Lip filler uses Juv&eacute;derm Volbella XC or Ultra XC &mdash; <a href="https://blog.serenemedspas.com/full-syringe-lip-filler-cost-barboursville-wv/" style="text-decoration:underline">which is right for you?</a></span></div>'+row("Cheek Filler","$500","/syringe")+
  row("Under-Eye Filler","$500","/syringe")+row("Jawline Filler","$500","/syringe")+row("Hand Filler","$500","/syringe")+
  row("Radiesse","$500","/syringe")+row("3 Juv&eacute;derm Fillers","$1,400")+
  sub("Neurotoxins")+
  row("Botox","$10","/unit")+row("Xeomin","$10","/unit")+row("Dysport","$3.99","/unit")+row("Daxxify","$10","/unit")+
  row("Shoulder Slimming Botox","$10","/unit")+row("Baby Botox","$200","/ 20 units")+
  sub("Collagen &amp; Biostimulators")+
  row("Sculptra","$700","/vial")+row("Sculptra &mdash; 6 vials ($600/vial)","$3,600")+row("Sculptra &mdash; 8 vials ($575/vial)","$4,600")+row("Skinvive","$400","/syringe")+row("Under-Eye PRP","$400")+row("Under-Eye PRF","$600")+
  row("Kybella Fat Dissolver","$600","/vial")+row("Filler Reversal","$150+")+row("Kenalog Steroid Injection (scar / cyst)","$75")))

CATS.append(("Weight Loss &amp; Wellness",
  row("Medical Weight Loss Visit &mdash; Brand-Name Medication","$75","/month")+row("Compounded Semaglutide Program (medication included)","From $150","/month")+row("Compounded Tirzepatide Program (medication included)","From $300","/month")+
  row("Bi&ouml;te Hormone Therapy &mdash; Female","$405")+row("Bi&ouml;te Hormone Therapy &mdash; Male","$465&ndash;$645")+
  row("IV Vitamin Infusions","From $99")+
  sub("Vitamin &amp; Lipo Shots")+row("Vitamin B12 Injection","$25")+row("Lipo-B Injection (MIC + B12)","$25")+row("Amino Blend Injection","$25")+row("Lipo Shot Pack (5)","$99")+
  row("Hyperhidrosis Treatment","$400")+row("Morpheus8 Hyperhidrosis","$600")+
  row("Teeth Grinding Treatment","$360+")+
  '<div class="price-row" style="border:0"><span class="price-name" style="font-size:.8rem;color:var(--muted)">Brand-name medication: when appropriate, the prescription goes to the manufacturer&rsquo;s self-pay pharmacy (or your own pharmacy if insured) and you pay the pharmacy directly; the $75 monthly visit covers your care. Compounded semaglutide and tirzepatide: prepared by an FDA-registered 503B outsourcing pharmacy, medication included, priced by dose. Compounded medications are not FDA-approved. Medical screening required.</span><span class="price-lead"></span><span class="price-val"></span></div>'))

CATS.append(("Longevity &amp; NAD+",
  row("Niagen&reg; IV &mdash; 500mg","$499")+row("Niagen&reg; IV &mdash; 250mg","$299")+
  row("Niagen&reg; Injection (50mg)","$55")+row("Niagen&reg; Injection Series (10)","$499")+
  row("NAD+ IV &mdash; 250mg","$199")+row("NAD+ IV &mdash; 500mg","$299")+row("NAD+ Injection (50mg)","$35")+
  row("Longevity Drip","$149")+row("Glow Drip","$149")+
  sub("Monthly Programs")+row("Longevity Consultation","$99")+row("Sermorelin &mdash; Injectable (Rx)","$199","/mo")+row("NAD+ &amp; Sermorelin (Rx)","$279","/mo")+
  sub("Add-On Injections")+row("Glutathione","$35")+row("Tri-Immune Boost","$35")+row("CoQ10","$25")+row("Vitamin D3","$25")+row("Biotin","$25")+row("Anti-Nausea","$25")+
  '<div class="price-row" style="border:0"><span class="price-name" style="font-size:.8rem;color:var(--muted)">Prepared by a licensed compounding pharmacy; compounded products are not FDA-approved. Items marked (Rx) are prescribed after your consultation and shipped to you by the pharmacy. Medical screening required. <a href="/longevity/">Learn more</a></span><span class="price-lead"></span><span class="price-val"></span></div>'))

# TATTOO_PRICING — per-session by size; 6-pack = buy 5, 6th free (same tattoo)
TATTOO_HTML = ('<div class="sub"><a href="/laser-tattoo-removal/" class="price-link">Laser Tattoo Removal (PICO)</a> &mdash; per session / 6-session package (buy 5, 6th free, same tattoo)</div>'+
  """<table class="lhr-table"><thead><tr><th>Tattoo size</th><th>Per session</th><th>Package of 6</th></tr></thead><tbody>
  <tr><td>Micro &mdash; under 1 sq in (fits under a quarter)</td><td>$125</td><td>$625</td></tr>
  <tr><td>Small &mdash; 1&ndash;4 sq in (up to a 2&times;2&Prime; passport photo)</td><td>$150</td><td>$750</td></tr>
  <tr><td>Medium &mdash; 5&ndash;9 sq in (credit card up to a 3&times;3&Prime; Post-it)</td><td>$250</td><td>$1,250</td></tr>
  <tr><td>Large &mdash; 10&ndash;16 sq in (up to a dollar bill)</td><td>$400</td><td>$2,000</td></tr>
  <tr><td>Bigger than a dollar bill (sleeves, back pieces)</td><td colspan="2">Quoted at your complimentary, no-commitment consultation</td></tr>
  <tr><td>Tattoo Removal Consultation (no commitment)</td><td colspan="2"><span class="price-free">Complimentary</span></td></tr>
  </tbody></table>""")

CATS.append(("Laser &amp; Skin",
  row("Lumecca Peak IPL &mdash; Full Face","$400")+row("Lumecca Peak IPL &mdash; Series of 3","$1,050")+row("Lumecca Peak &mdash; Add Neck or Chest","$150")+row("Laser Facial","$400")+row("Laser Nail Fungus","$150+")+row("Depigmentation Treatment","$200+")+
  row("VI Chemical Peels","$250+")+
  sub("PDO Threads")+row("PDO Threads Consultation","Complimentary")+row("Neck Lift with PDO Threads","$900")+row("PDO Thread Lift &mdash; 3-Vector Face Lift","$1,200")+row("Nasolabial Fold Thread Lift","$1,200")+row("Fox Eye (Foxtail) Lift","$800")+row("Under-Eye PDO Rejuvenation","$600")+row("Submental (Double Chin) Tightening","$450")+row("Vermillion Border Lip Definition","$300")+row("PDO Smooth Threads (collagen) &mdash; add-on","$250","/area")+
    row("Sciton Halo &mdash; Full Face (holiday price through Dec 31, reg. $1,399)","$1,199")+row("Sciton Halo + BBL HEROic &mdash; same visit (holiday price through Dec 31, reg. $1,799)","$1,399")+row("Sciton BBL HEROic Photofacial","$400")+row("Sciton MOXI","$500")+row("BBL + MOXI &mdash; same visit (through Dec 31, reg. $900)","$750")+
  row("CoolPeel","$400")+row("Deka CO&sup2; Laser &mdash; Fractional Resurfacing","$600")+row("Deka CO&sup2; Laser &mdash; Full Resurfacing (Maximum Strength)","$1,000")+row("Opus Plasma","$400")+sub("Ultherapy PRIME &mdash; Hudson")+'<div class="price-row" style="border:0"><span class="price-name" style="font-size:.85rem;color:var(--ink)">&#9654; <a href="/ultherapy/#studio3" style="text-decoration:underline">Watch Dr. Arora&rsquo;s live demo on WSAZ Studio 3</a> &mdash; Studio 3 special: 20% off Ultherapy through Nov 30, 2026.</span></div>'+row("Full Face + Neck","$2,900")+row("Full Face","$2,200")+row("Lower Face + Neck","$2,400")+row("Lower Face (Jowls)","$1,650")+row("Neck / Under-Chin","$1,400")+row("Brow Lift","$850")+row("D&eacute;collet&eacute; add-on","$500")+
  '<div class="sub"><a href="/laser-hair-removal/" class="price-link">Laser Hair Removal (InMode OptimasMAX &amp; Alma Harmony)</a> &mdash; per session / 6-session package (buy 5, 6th free)</div>'+
  '''<table class="lhr-table"><thead><tr><th>Area</th><th>Per session</th><th>Package of 6</th></tr></thead><tbody>
  <tr><td>Side Burns</td><td>$49</td><td>$245</td></tr>
  <tr><td>Areola</td><td>$49</td><td>$245</td></tr>
  <tr><td>Upper Lip</td><td>$49</td><td>$245</td></tr>
  <tr><td>Chin</td><td>$49</td><td>$245</td></tr>
  <tr><td>Hands</td><td>$60</td><td>$300</td></tr>
  <tr><td>Bikini Line</td><td>$69</td><td>$345</td></tr>
  <tr><td>Underarms</td><td>$75</td><td>$375</td></tr>
  <tr><td>Neck (+ Beard Line)</td><td>$79</td><td>$395</td></tr>
  <tr><td>Shoulders</td><td>$79</td><td>$395</td></tr>
  <tr><td>Brazilian</td><td>$89</td><td>$445</td></tr>
  <tr><td>Full Face</td><td>$99</td><td>$495</td></tr>
  <tr><td>Ears</td><td>$99</td><td>$495</td></tr>
  <tr><td>Stomach</td><td>$129</td><td>$645</td></tr>
  <tr><td>Half Arms</td><td>$129</td><td>$645</td></tr>
  <tr><td>Upper Legs</td><td>$129</td><td>$645</td></tr>
  <tr><td>Lower Legs</td><td>$129</td><td>$645</td></tr>
  <tr><td>Full Arms</td><td>$199</td><td>$995</td></tr>
  <tr><td>Full Back</td><td>$199</td><td>$995</td></tr>
  <tr><td>Chest + Abdomen</td><td>$199</td><td>$995</td></tr>
  <tr><td>Full Legs</td><td>$199</td><td>$995</td></tr>
  <tr><td>Full Body</td><td>$510</td><td>$2,550</td></tr>
  </tbody></table>'''+TATTOO_HTML))

CATS.append(("Acne Clinic",
  row("Acne Consultation (new &amp; follow-up)",None)+row("Acne Peel","$100")+row("Acne Back Peel","$150")))

CATS.append(("Hair, Face &amp; Body", sub("Hair Restoration")+
  row("PRP Hair Restoration","$500","/tx")+row("PRP Hair Restoration &mdash; series of 3, prepaid","$1,200")+row("Alma TED","$300","/tx")+
  sub("Facials")+row("HydraFacial","$149")+row("DiamondGlow","$149")+row("Facials &amp; Dermaplaning","$100+")+
  sub("Body Treatments")+row("Microneedling","$200")+row("Microneedling with PRP (Vampire Facial)","$299")+row("Vampire Facial &mdash; Series of 3","$799 &middot; <a href=\"https://clients.mangomint.com/serenemedspa/packages/41\" target=\"_blank\" rel=\"noopener\">buy online</a>")+row("Microneedling with PDRN (Salmon DNA)","$299")+
  row("Morpheus8 RF","$600","/tx")+row("Morpheus8 RF &mdash; Series of 3","$1,700")+
  row("Spider Vein","$300+","/session")+row("Sculptra BBL &mdash; 8 vials","$6,000")+row("EvolveX Body Contouring","$149","/tx")+row("EvolveX &mdash; Series of 6","$799")+row("Define &mdash; Chin or Cheek (with Forma)","$175","/tx")+row("Define &mdash; Series of 6 (one zone)","$899")+row("Define &mdash; Chin + Cheek (with Forma)","$300","/tx")+row("Define &mdash; Series of 6 (chin + cheek)","$1,200")+row("AccuTite","From $1,500")+row("QuantumRF","From $2,500")+row("FaceTite","From $3,500")+row("BodyTite","From $4,000","/area")+
  row("EMSCULPT NEO","$400","/tx")+row("EMSCULPT NEO &mdash; Package of 4","$1,500")))

CATS.append(("Sexual Wellness", sub("Female Wellness")+
  row("V-Renew PRP","$800")+row("VTone (Muscle Strengthening)","$350","/tx")+row("VTone &mdash; Series of 6","$1,500")+
  row("Morpheus8V (Remodeling)","$800")+row("Morpheus8V &mdash; Series of 3","$2,100")+
  row("FormaV (Tightening)","$500")+row("FormaV &mdash; Series of 3","$1,350")+
  row("EmpowerRF Complete &mdash; Morpheus8V &times;3, FormaV &times;3, VTone &times;6","$4,200")+
  sub("Male Wellness")+row("P-Renew PRP","$1,200")+row("Alma Duo","$500","/tx")+row("Grow Girth","$800","/syringe")))

_HIDDEN_PEPTIDES = (("Peptide Therapy", sub("Priced monthly unless noted")+
  row("BPC-157","$150","/mo")+row("TB-500","$200","/mo")+row("Wolverine Stack (BPC-157 + TB-500)","$450","/mo")+
  row("CJC-1295 + Ipamorelin","$225","/mo")+row("Sermorelin","$150","/mo")+row("Tesamorelin","$250","/mo")+
  row("GHK-Cu (Copper Peptide)","$150","/mo")+row("PT-141 / Bremelanotide","$150","/vial")+
  row("Ipamorelin","$165","/mo")+row("Thymosin Alpha-1","$200","/mo")+row("Semax","$140","/mo")+row("Selank","$140","/mo")+
  row("NAD+","$250","/vial")+row("Glutathione","$50","IV add-on")+
  '<div class="price-row" style="border:0"><span class="price-name" style="font-size:.8rem;color:var(--muted)">Semaglutide &amp; Tirzepatide priced under Weight Loss &amp; Wellness.</span><span class="price-lead"></span><span class="price-val"></span></div>'))

CATS.append(("IV Infusions", 
  row("Serene Quench+","$99")+row("Serene Recovery &amp; Performance Pro","$99")+row("Serene Immune Armor","$99")+
  row("Myer&rsquo;s Cocktail","$149")+
  row("Serene Beauty Glow","$99")+row("Serene Reboot Relief","$99")+row("Serene Brain Boost","$99")+
  row("Serene PMS Ease","$99")+row("Serene Get-Up-&amp;-Go","$99")))

import re as _re
def _slug(t): return "cat-"+_re.sub(r'[^a-z0-9]+','-', _re.sub(r'&[a-z]+;','',t).lower()).strip('-')
cats_html="\n".join('<div class="price-cat reveal" id="%s"><h3>%s</h3>%s</div>'%(_slug(t),t,inner) for t,inner in CATS)
jump_html='<div class="price-jump reveal">'+"".join('<a href="#%s">%s</a>'%(_slug(t),t) for t,_ in CATS)+'</div>'

# Offer schema (headline priced services)
OFFERS=[("Sciton Halo",1199),("Sciton BBL HEROic",400),("Sciton MOXI",500),("Botox",10),("Dermal Fillers",500),("Lip Filler - Full Syringe (1 mL)",500),("Lip Filler - Half Syringe (0.5 mL)",300),("Sculptra",700),("Kybella",600),
 ("Morpheus8 RF",600),("Ultherapy PRIME",950),("HydraFacial",149),("DiamondGlow",149),("Microneedling with PRP (Vampire Facial)",299),
 ("Laser Hair Removal",49),("Laser Tattoo Removal",125),("EMSCULPT NEO",400),("EMSCULPT NEO — Package of 4",1500),("Lumecca Peak IPL",400),("Lumecca Peak IPL — Series of 3",1050),("EvolveX",149),("EvolveX — Series of 6",799),("Define",175),("Define — Series of 6",899),("AccuTite",1500),("QuantumRF",2500),("FaceTite",3500),("BodyTite",4000),("IV Vitamin Infusion",99),
 ("Medical Weight Loss Visit",75),("Niagen IV 500mg",499),("NAD+ IV 500mg",299),("PRP Hair Restoration",500)]
offer_schema={"@context":"https://schema.org","@type":"OfferCatalog","name":"Serene Med Spa Hudson — Menu & Pricing","url":URL,
 "itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":n},"price":str(p),"priceCurrency":"USD"} for n,p in OFFERS]}

crumb={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
 {"@type":"ListItem","position":1,"name":"Home","item":"https://hudson.serenemedspas.com/"},
 {"@type":"ListItem","position":2,"name":"Pricing","item":URL}]}

HTML=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Pricing &amp; Menu | Serene Med Spa, Hudson OH</title>
<meta name="description" content="Serene Med Spa Hudson pricing: Botox from $10/unit, dermal fillers, Morpheus8, laser, HydraFacial, weight loss, IV infusions &amp; more. Physician-led care in Hudson, OH.">
<link rel="canonical" href="{URL}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="geo.region" content="US-OH"><meta name="geo.placename" content="Hudson, Ohio">
<meta property="og:type" content="website">
<meta property="og:title" content="Menu &amp; Pricing &mdash; Serene Med Spa, Hudson OH">
<meta property="og:description" content="Physician-led med spa pricing in Hudson, Ohio &mdash; injectables, laser, body, wellness &amp; more.">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{LOGO}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Jost:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">
<link rel="icon" type="image/png" sizes="96x96" href="/favicon-96.png">
<link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<script type="application/ld+json">
{json.dumps(crumb)}
</script>
<script type="application/ld+json">
{json.dumps(offer_schema)}
</script>
<style>.price-link{{color:inherit;text-decoration:none;border-bottom:1px dotted rgba(0,0,0,.35)}}.price-link:hover{{color:var(--forest,#1f4f45);border-bottom-color:currentColor}}.sub .price-link{{border-bottom:0;text-decoration:underline;text-decoration-style:dotted}}</style></head>
<body>

<div class="promo">&#10024; <strong>Menu &amp; Pricing</strong> &mdash; ask about current specials, memberships &amp; package savings. <a href="{BOOK}" target="_blank" rel="noopener">Book a consultation</a> &#10024;</div>

{NAV}

<section class="svc-hero">
  <div class="wrap">
    <div class="crumbs"><a href="/">Home</a> &nbsp;&#8250;&nbsp; Pricing</div>
    <div class="svc-hero-grid">
      <div class="svc-hero-txt">
        <div class="eyebrow">Transparent, Physician-Led</div>
        <h1>Menu &amp; Pricing</h1>
        <p>Our full treatment menu at the Hudson location. Prices are a starting point &mdash; your exact plan and final pricing are confirmed during your consultation. Package &amp; membership savings available.</p>
        <a class="btn" href="{BOOK}" target="_blank" rel="noopener">Book a Consultation</a>
        <a class="btn btn-outline" href="tel:+13304605915">Call (330) 460-5915</a>
      </div>
      <div class="svc-hero-media"><img src="/img/facial-2.jpg" alt="Serene Med Spa treatment menu &amp; pricing, Hudson Ohio" width="800" height="800"></div>
    </div>
  </div>
</section>

<section class="tint-blush">
  <div class="wrap">
    {jump_html}
    <div class="price-cats">
{cats_html}
    </div>
    <p class="price-note">Prices shown are starting points and may vary based on your individual treatment plan, product amount, and areas treated. Final pricing is confirmed at your consultation. Package, membership, and financing options are available &mdash; ask our team for details. Pricing subject to change.</p>
  </div>
</section>

{CONSULT_SECTION}

{FOOTER}

{SCRIPTS}
</body>
</html>
'''
os.makedirs("bundle/site/pricing", exist_ok=True)
open("bundle/site/pricing/index.html","w").write(HTML)
print("pricing page written:", len(HTML), "bytes;", len(CATS), "categories")

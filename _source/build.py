#!/usr/bin/env python3
"""Build Aking Lupa (akinglupa.com). Run: python3 _source/build.py
Writes the HTML pages to the repo root. Assets live in /assets.
The homepage illustration is drawn by _source/make_hero.py."""
import os, datetime, html, hashlib, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://akinglupa.com"
CHECKED = "4 December 2026"
# Google tag: paste the ID here (G-XXXXXXX or GTM-XXXXXXX). Empty = no analytics.
GA_ID = "GTM-KHHHXND5"

# ---------- navigation ----------
START = [("who-can-own-land.html", "Citizenship and ownership"), ("ways-to-get-land.html", "Ways to acquire land"), ("youth.html", "For the youth")]
GUIDES = [("types-of-land.html", "Types of land"), ("buying-safely.html", "Buying safely"),
          ("taxes-and-fees.html", "Taxes and fees"), ("red-flags.html", "Red flags"),
          ("caring-for-your-land.html", "Caring for your land"), ("templates.html", "Templates"),
          ("glossary.html", "Glossary")]
CHEVRON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'
BURGER = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'

# ---------- official sources: key -> (full title, url, short label) ----------
S = {
    "const": ("1987 Constitution, Article XII (National Economy and Patrimony), Official Gazette", "https://www.officialgazette.gov.ph/constitutions/1987-constitution/", "1987 Constitution, Art. XII"),
    "bp185": ("Batas Pambansa Blg. 185 (former natural-born Filipinos, residential land), Supreme Court E-Library", "https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/25/14791", "BP 185"),
    "ra8179": ("Republic Act 8179 (amending the Foreign Investments Act; land for business use), lawphil", "https://lawphil.net/statutes/repacts/ra1996/pdf/ra_8179_1996.pdf", "RA 8179"),
    "chicago": ("Land ownership by former Filipino citizens, Philippine Consulate General in Chicago", "https://chicagopcg.dfa.gov.ph/land-ownership-by-former-filipino-citizens", "PCG Chicago"),
    "ra9225": ("Republic Act 9225, Citizenship Retention and Re-acquisition Act of 2003, lawphil", "https://lawphil.net/statutes/repacts/ra2003/ra_9225_2003.html", "RA 9225"),
    "cfo": ("Dual Citizenship Primer, Commission on Filipinos Overseas", "https://cms-cdn.e.gov.ph/CFO/pdf/24.%20DUAL-CIT-PRIMER-FINAL.pdf", "CFO primer"),
    "dcemb": ("Dual citizenship application, Philippine Embassy in Washington DC", "https://philippineembassy-dc.org/dual-citizenship-application", "Embassy, Washington DC"),
    "abuja": ("Re-acquisition of citizenship under RA 9225 (incl. dependents under 18), Philippine Embassy in Abuja", "https://abujape.dfa.gov.ph/consular-services/reacquisition-citizenship-ra9225", "Embassy, Abuja"),
    "ra11573": ("Republic Act 11573 (land titling and agricultural free patents), lawphil", "https://www.lawphil.net/statutes/repacts/ra2021/ra_11573_2021.html", "RA 11573"),
    "pna": ("CENRO to process agricultural free patents within 120 days, Philippine News Agency", "https://www.pna.gov.ph/articles/1149397", "PNA on RA 11573"),
    "bataan": ("New land titling law removes many restrictions (residential free patent, 10 years), Provincial Government of Bataan", "https://bataan.gov.ph/news/new-land-titling-law-removes-many-restrictions", "Bataan PENRO/CENRO"),
    "lmb": ("Land Management Bureau, DENR", "https://lmb.gov.ph", "Land Management Bureau"),
    "pd1529": ("Presidential Decree 1529, Property Registration Decree, lawphil", "https://lawphil.net/statutes/presdecs/pd1978/pd_1529_1978.html", "PD 1529"),
    "lra": ("Land Registration Authority", "https://lra.gov.ph", "LRA"),
    "ra4726": ("Republic Act 4726, Condominium Act, lawphil", "https://lawphil.net/statutes/repacts/ra1966/ra_4726_1966.html", "RA 4726"),
    "ra7652": ("Republic Act 7652, Investors' Lease Act (refers non-investor leases to PD 471), lawphil", "https://lawphil.net/statutes/repacts/ra1993/pdf/ra_7652_1993.pdf", "RA 7652"),
    "ra12252": ("Republic Act 12252 (2025), amending the Investors' Lease Act, lawphil", "https://lawphil.net/statutes/repacts/ra2025/ra_12252_2025.html", "RA 12252"),
    "muller": ("Muller v. Muller, G.R. No. 149615, 29 August 2006, Supreme Court decision (ChanRobles)", "https://chanrobles.com/scdecisions/jurisprudence2006/aug2006/gr_149615_2006.php", "Muller v. Muller (2006)"),
    "ca108": ("Commonwealth Act 108, Anti-Dummy Law, Securities and Exchange Commission", "https://appointment.sec.gov.ph/wp-content/uploads/2020/01/Anti-Dummy-Law-Commonwealth-Act-108.pdf", "Anti-Dummy Law"),
    "ra10963": ("Republic Act 10963 (TRAIN law: estate, donor's and capital gains tax), lawphil", "https://lawphil.net/statutes/repacts/ra2017/ra_10963_2017.html", "RA 10963 (TRAIN)"),
    "bir": ("Bureau of Internal Revenue", "https://www.bir.gov.ph", "BIR"),
    "ra7160": ("Republic Act 7160, Local Government Code (transfer tax, real property tax), lawphil", "https://lawphil.net/statutes/repacts/ra1991/ra_7160_1991.html", "Local Government Code"),
    "pd1067": ("Presidential Decree 1067, Water Code (Article 51 easements), lawphil", "https://lawphil.net/statutes/presdecs/pd1976/pd_1067_1976.html", "Water Code, Art. 51"),
    "ra6657": ("Republic Act 6657, Comprehensive Agrarian Reform Law, lawphil", "https://lawphil.net/statutes/repacts/ra1988/ra_6657_1988.html", "RA 6657"),
    "dar": ("Department of Agrarian Reform", "https://www.dar.gov.ph", "DAR"),
    "ra8371": ("Republic Act 8371, Indigenous Peoples' Rights Act, lawphil", "https://lawphil.net/statutes/repacts/ra1997/ra_8371_1997.html", "RA 8371 (IPRA)"),
    "rule74": ("Rules of Court, Rule 74, Section 1 (extrajudicial settlement and publication)", None, "Rules of Court, Rule 74"),
    "yfc": ("Young Farmers Challenge: competitive grants for 18 to 30 year olds, Department of Agriculture", "https://da.gov.ph/?p=80281", "DA Young Farmers Challenge"),
    "yfc2025": ("YFC 2025: launch of the Young Farmers Challenge Batch 2025, Department of Agriculture", "https://www.da.gov.ph/yfc-2025-the-future-of-farming-is-young-and-bold/", "DA, YFC 2025"),
    "kaya": ("Young agripreneurs' access to credit (KAYA and Agri-Negosyo loans), Department of Agriculture", "https://www.da.gov.ph/pinoy-youth-build-agri-enterprises-in-support-of-pbbm-admins-food-security-agenda/", "DA on KAYA loans"),
    "mc49": ("DA Memorandum Circular 49 (2024), Young Farmers Challenge guidelines (average farmer age)", "https://da.gov.ph/wp-content/uploads/2025/01/mc49_s2024.pdf", "DA MC 49, s. 2024"),
    "ati4h": ("4-H Club youth program, Agricultural Training Institute", "https://ati2.da.gov.ph/ati-main/content/node/494", "ATI 4-H Club"),
    "famcode": ("Family Code of the Philippines (Executive Order 209), Article 225 on parents as guardians of a minor's property, lawphil", "https://lawphil.net/executive/execord/eo1987/eo_209_1987.html", "Family Code, Art. 225"),
    "starlink": ("Starlink internet service now in the Philippines (residential service across the country), The Philippine Star, Feb 2023", "https://philstar.com/headlines/2023/02/23/2246967/elon-musks-starlink-internet-service-now-philippines", "Philstar on Starlink"),
    "globestar": ("Globe launches Starlink satellite-to-mobile service in the Philippines, Globe Telecom, June 2026", "https://www.globe.com.ph/about-us/newsroom/corporate/globe-launches-starlink-satellite-to-mobile-in-ph", "Globe Starlink"),
    "fmr": ("Farm-to-market road network: about 131,000 km needed, about 70,000 km built, Department of Agriculture", "https://www.da.gov.ph/gallery/inspection-of-fmr-projects-in-davao-region-october-24-2025/", "DA on farm-to-market roads"),
    "nwrb": ("Water Code: NWRB water permit procedures (permit needed to appropriate water, incl. groundwater), NWRB", "https://doe.gov.ph/sites/default/files/pdf/e_ipo/2_nwrb_presentation.pdf", "NWRB water permits"),
    "ra6809": ("Republic Act 6809 (age of majority is 18), lawphil", "https://lawphil.net/statutes/repacts/ra1989/ra_6809_1989.html", "RA 6809"),
}

def e(s):
    return html.escape(s, quote=True)

def link(k):
    t, u, short = S[k]
    return '<a href="%s" rel="noopener">%s</a>' % (e(u), e(short)) if u else e(short)

def cite(*keys):
    """Small source line placed right under the claim it supports."""
    return '<span class="cite">Source: %s</span>' % ", ".join(link(k) for k in keys)

def sources(*keys):
    items = "".join(("<li><a href=\"%s\" rel=\"noopener\">%s</a></li>" % (e(S[k][1]), e(S[k][0]))) if S[k][1] else "<li>%s</li>" % e(S[k][0]) for k in keys)
    return ('<aside class="sources" aria-labelledby="src-h"><h2 id="src-h">Sources for this page</h2><ul>%s</ul>'
            '<p class="checked">Last checked %s. Laws, fees and office procedures change; confirm with the office before you pay or sign.</p></aside>') % (items, CHECKED)

def next_steps(meaning, prepare, who, ask, after):
    def ul(x):
        return "<ul>%s</ul>" % "".join("<li>%s</li>" % i for i in x) if isinstance(x, list) else x
    return ('<section class="next" aria-labelledby="next-h"><h2 id="next-h">Your next steps</h2><dl>'
            '<dt>What this means</dt><dd>%s</dd><dt>Prepare or check</dt><dd>%s</dd><dt>Who to approach</dt><dd>%s</dd>'
            '<dt>What to ask</dt><dd>%s</dd><dt>What comes next</dt><dd>%s</dd></dl></section>') % (meaning, ul(prepare), ul(who), ul(ask), after)

def fig(img, alt):
    return ('<figure class="ill"><img src="/assets/img/%s" alt="%s" width="640" height="360" loading="lazy" decoding="async">'
            '<figcaption>Illustration</figcaption></figure>') % (img, e(alt))

def case(label, body, fine):
    return '<div class="case"><span class="label">%s</span>%s<p class="fine">%s</p></div>' % (label, body, fine)

def analytics():
    """Google tag exactly as provided by Google Analytics for this site."""
    if not GA_ID:
        return ""
    return ('<script async src="https://www.googletagmanager.com/gtm.js?id=%s"></script>\n'
            '<script>\n  window.dataLayer = window.dataLayer || [];\n  function gtag(){dataLayer.push(arguments);}\n  gtag(\'js\', new Date());\n</script>' % GA_ID)

def nav_html(current):
    def sub(id_, label, items):
        inside = current in [h for h, _ in items]
        links = "".join('<li><a href="/%s"%s>%s</a></li>' % (h, ' aria-current="page"' if h == current else "", t) for h, t in items)
        return ('<li class="has-sub%s"><button class="sub-toggle" type="button" aria-expanded="false" aria-controls="%s">%s%s</button>'
                '<span class="sub-head" aria-hidden="true">%s</span><ul class="sub" id="%s">%s</ul></li>') % (
                    " in-section" if inside else "", id_, label, CHEVRON, label, id_, links)
    def top(h, t, cls=""):
        return '<li><a href="/%s"%s%s>%s</a></li>' % (h, ' class="%s"' % cls if cls else "", ' aria-current="page"' if h == current else "", t)
    return ('<nav class="site-nav" id="site-nav" aria-label="Main"><ul class="menu">%s%s%s%s</ul></nav>' % (
        sub("sub-start", "Start Here", START), sub("sub-guides", "Land Guides", GUIDES),
        top("bakit-lupa.html", "Why Land Matters"), top("checklist.html", "Checklist", "cta")))

def page(fname, title, desc, body, current=None, faq=None):
    url = SITE + "/" + ("" if fname == "index.html" else fname)
    full_title = title if fname == "index.html" else "%s · Aking Lupa" % title
    doc = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Aking Lupa">
<meta name="theme-color" content="#3F6B3A">
<link rel="icon" href="/assets/img/logo.svg" type="image/svg+xml">
<script>document.documentElement.className+=' js';</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bitter:wght@700;800&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v={css_v}">
{ga}
{schema}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="head-row">
    <a class="brand" href="/"><img src="/assets/img/logo.svg" alt="" width="36" height="36"><span>Aking Lupa</span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav">{burger}<span class="menu-label">Menu</span></button>
    {nav_desktop}
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-foot">
  <div class="wrap">
    <div>
      <p class="fname">Aking Lupa</p>
      <p style="margin:0;max-width:560px">Gabay sa pagkakaroon at pangangalaga ng sariling lupa. A free educational guide, <strong>not legal advice</strong>. For your own situation, talk to a local lawyer and a licensed geodetic engineer.</p>
    </div>
    <nav aria-label="Footer">
      <a href="/about.html">About</a><a href="/sources.html">Sources</a><a href="/privacy.html">Privacy</a><a href="/glossary.html">Glossary</a>
    </nav>
  </div>
</footer>
<script src="/assets/app.js?v={js_v}" defer></script>
</body>
</html>
""".format(title=e(full_title), desc=e(desc), url=url, ga=analytics(), burger=BURGER, nav_desktop=nav_html(current), body=body, css_v=CSS_V, js_v=JS_V, schema=schema_for(fname, title, desc, faq))
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8") as f:
        f.write(doc)
    return fname

def head(title, lead, crumb=True):
    c = '<p class="crumbs"><a href="/">Home</a> › %s</p>' % title if crumb else ""
    return '<div class="page-head">%s<h1>%s</h1><p class="lead">%s</p></div>' % (c, title, lead)

def ver(path):
    """Short content hash so browsers and the CDN fetch a fresh copy after every change."""
    with open(os.path.join(ROOT, path), "rb") as f:
        return hashlib.sha1(f.read()).hexdigest()[:8]
CSS_V, JS_V = ver("assets/style.css"), ver("assets/app.js")

PUBLISHED = "2026-12-04"
MODIFIED = "2026-12-04"
ORG = {"@type": "Organization", "@id": SITE + "/#org", "name": "Aking Lupa", "url": SITE + "/",
       "logo": SITE + "/assets/img/logo.svg",
       "description": "A free educational guide to land ownership in the Philippines for balikbayans, former Filipinos and their families."}
FOUNDER = {"@type": "Person", "@id": SITE + "/#founder", "name": "Ram", "description": "Balikbayan and founder of Aking Lupa"}

def quick(pairs):
    """Visible 'In short' answers. The same pairs feed the page's FAQPage structured data."""
    rows = "".join("<dt>%s</dt><dd>%s</dd>" % (q, a) for q, a in pairs)
    return '<section class="quick" aria-labelledby="quick-h"><h2 id="quick-h">In short</h2><dl>%s</dl></section>' % rows

def strip_tags(t):
    import re
    return html.unescape(re.sub(r"<[^>]+>", "", t))

def schema_for(fname, title, desc, faq):
    if fname == "404.html":
        return ""
    url = SITE + "/" + ("" if fname == "index.html" else fname)
    graph = []
    if fname == "index.html":
        graph += [ORG, FOUNDER,
                  {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Aking Lupa",
                   "description": desc, "inLanguage": "en", "publisher": {"@id": SITE + "/#org"}}]
    else:
        graph.append({"@type": "Article", "@id": url + "#article", "headline": title, "description": desc,
                      "url": url, "inLanguage": "en", "datePublished": PUBLISHED, "dateModified": MODIFIED,
                      "author": {"@id": SITE + "/#founder"}, "publisher": {"@id": SITE + "/#org"},
                      "isPartOf": {"@id": SITE + "/#website"}, "mainEntityOfPage": url})
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": title, "item": url}]})
        graph += [ORG, FOUNDER]
    if faq:
        graph.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
            {"@type": "Question", "name": strip_tags(q), "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in faq]})
    data = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    return '<script type="application/ld+json">%s</script>' % data

QA_WHO = [
 ("Can a former natural-born Filipino buy land in the Philippines?", "Yes, within limits: up to 1,000 m² of urban land or 1 hectare of rural land for a residence (BP 185), or up to 5,000 m² urban or 3 hectares rural for business or other purposes (RA 8179)."),
 ("Can dual citizens own land without those limits?", "Yes. A natural-born Filipino who reacquires citizenship under RA 9225 is a Philippine citizen again, so the BP 185 and RA 8179 area limits no longer apply. Other land rules still do."),
 ("Can a foreigner own land in the Philippines?", "No, except by hereditary succession. Options to discuss with a lawyer include a condominium unit (within the 40% foreign-ownership cap) or a lease."),
 ("If land is titled to my Filipino spouse, do I own it as the foreign spouse?", "No. It belongs to the Filipino spouse, and the Supreme Court has refused foreign spouses' claims to be reimbursed for such land (Muller v. Muller, 2006)."),
]
QA_TYPES = [
 ("Is a tax declaration the same as a land title?", "No. A tax declaration is the Assessor's record for collecting real property tax. It is not a title and doesn't by itself prove ownership."),
 ("What public land can be privately owned?", "Only land classified alienable and disposable (A&D). Forest land, timberland, mangroves and protected areas can't be privately owned."),
 ("How close to the water can I build?", "Under the Water Code, a strip along seas, rivers and lakes is reserved for public use: 3 meters in urban areas, 20 meters in agricultural areas and 40 meters in forest areas."),
]
QA_WAYS = [
 ("What are the main ways to acquire land in the Philippines?", "Inheritance, buying private land, and (for qualified long-time occupants) a free patent on public land."),
 ("Is inheriting land automatic?", "No. The estate has to be settled, the 6% estate tax paid and every heir accounted for before the title can be transferred."),
 ("Who qualifies for an agricultural free patent?", "A natural-born Filipino owning no more than 12 hectares who has continuously occupied and cultivated alienable and disposable public land for at least 20 years. The patent can cover up to 12 hectares (RA 11573)."),
]
QA_BUY = [
 ("What is the first step when buying land in the Philippines?", "Ask for the documents before talking price, then get a certified true copy of the title from the Registry of Deeds yourself and compare it with the seller's copy."),
 ("Who should help me buy land?", "A local lawyer, a licensed geodetic engineer and a notary public. Visit the barangay as well."),
 ("When is the land legally mine?", "When the Registry of Deeds issues a new Transfer Certificate of Title (TCT) in your name, after the taxes are paid and the BIR issues the CAR."),
]
QA_CHECK = [
 ("Does completing the checklist mean the land is legally cleared?", "No. It records which documents you have and which you compared with the issuing office. Have a lawyer review them before you sign or pay."),
 ("Where is my checklist progress saved?", "Only in your own browser on that device. Nothing is sent anywhere."),
]
QA_TAX = [
 ("What taxes are due when land is sold in the Philippines?", "Capital gains tax (6%) and documentary stamp tax (1.5%) to the BIR, local transfer tax (up to 0.5% in provinces, up to 0.75% in Metro Manila) and registration fees. Rates apply to the highest of the selling price, zonal value and tax declaration value."),
 ("What tax applies when land is inherited?", "Estate tax of 6% of the net estate for deaths from 1 January 2018, generally filed within one year of death."),
 ("What is amilyar?", "The annual real property tax, paid to the city or municipal treasurer based on the assessed value in the tax declaration."),
]
QA_FLAGS = [
 ("Should I walk away if the land only has a tax declaration?", "Not automatically, but it needs much more checking: ask why there is no title and confirm the land is alienable and disposable with the CENRO."),
 ("Can one sibling sell the family lot?", "Not alone. If the owner has died, the estate must be settled and every heir must sign or authorize the sale."),
]
QA_CARE = [
 ("Can someone take my titled land by living on it for years?", "No. Title to registered land can't be acquired by prescription or adverse possession (PD 1529, Section 47). Removing an occupant can still take time, so put caretaker arrangements in writing."),
 ("What should I do every year?", "Pay the amilyar, keep the receipts, keep the tax declaration in your name and check your boundary markers."),
]
PAGES = []

# ===================== HOME =====================
PAGES.append(page("index.html", "Aking Lupa · A guide to owning land in the Philippines for balikbayans",
"A free, practical guide for balikbayans, former Filipinos and their families: who can own land in the Philippines, what to check before buying, and how to care for land you hope to pass on.",
"""<div class="wrap">
<section class="hero" aria-labelledby="hero-h">
  <div>
    <p class="tagline">Gabay sa pagkakaroon at pangangalaga ng sariling lupa.</p>
    <h1 id="hero-h"><span>A place to call your own.</span> <span>A legacy to bring home.</span></h1>
    <p class="lead">A free, practical guide for balikbayans, former Filipinos, and families back home. Understand who can own land, what to check before buying, and how to care for what you hope to pass on.</p>
    <div class="btn-row"><a class="btn" href="#start">Find your starting point</a><a class="btn ghost" href="/checklist.html">Before-you-buy checklist</a></div>
  </div>
  <figure class="hero-art"><img src="/assets/img/hero.svg" alt="Illustration of a Filipino family walking a path through their planted land toward a simple raised house among coconut and banana trees" width="1200" height="760" fetchpriority="high"></figure>
</section>

<section class="section" id="start" aria-labelledby="start-h">
  <span id="who"></span>
  <h2 id="start-h">Your journey starts with your citizenship</h2>
  <p class="section-intro">Your citizenship helps determine which ownership rules apply. Choose your situation to explore the relevant guide.</p>
  <div class="grid">
    <a class="card path" href="/who-can-own-land.html#former"><span class="label-chip">Former Filipino citizens</span><h3>I was born Filipino and am now a foreign citizen</h3><p>Understand the rules for former natural-born Filipinos and what reacquiring Philippine citizenship may change.</p><span class="go">Read the guide →</span></a>
    <a class="card path" href="/who-can-own-land.html#filipino"><span class="label-chip">Filipino and dual citizens</span><h3>I&rsquo;m a Filipino or dual citizen</h3><p>Learn what to check before acquiring land and how to navigate the documents and transfer process.</p><span class="go">Read the guide →</span></a>
    <a class="card path" href="/who-can-own-land.html#foreign"><span class="label-chip">Foreign nationals</span><h3>I&rsquo;m a foreign national with family in the Philippines</h3><p>Understand ownership restrictions and the options to discuss with a qualified professional.</p><span class="go">Read the guide →</span></a>
  </div>
</section>

<section class="section split" aria-label="About this guide">
  <div class="founder">
    <h2>Built from a balikbayan&rsquo;s perspective</h2>
    <p>Aking Lupa grew out of my own experience as a balikbayan navigating land ownership in the Philippines. I created it to make the questions, documents, and next steps easier for other families to understand.</p>
    <p>This is about having a place to belong, caring for what we own, and preparing something meaningful for the next generation.</p>
    <p class="sig">— Ram, founder of Aking Lupa</p>
  </div>
  <div class="why">
    <h2>More than a place to build</h2>
    <p>Land can hold a home, a livelihood, and a family&rsquo;s memories. Understanding how to acquire it responsibly and care for it is part of preparing what we leave to the next generation.</p>
    <a class="text-link" href="/bakit-lupa.html">Why land matters →</a>
  </div>
</section>

<section class="section youth-cta" aria-labelledby="youth-h">
  <div>
    <p class="kicker">Para sa kabataan</p>
    <h2 id="youth-h">For the youth: your future is the land you tend today</h2>
    <p>You don't have to wait for "someday" or leave to build a life somewhere else. With solar power, pumped water and Starlink, you can have both the tech and the agri: work and save for a few years, get a small lot, build in stages, then move there.</p>
  </div>
  <a class="btn" href="/youth.html">For the youth →</a>
</section>

<section class="section" aria-labelledby="ways-h">
  <h2 id="ways-h">Ways to acquire land</h2>
  <p class="section-intro">Most families acquire land in one of three ways. Each has its own papers, taxes and things to watch.</p>
  <div class="grid">
    <a class="card" href="/ways-to-get-land.html#inherit"><span class="num">1</span><h3>Inheritance</h3><p>Family land can pass to you as an heir, but only after the estate is settled, the estate tax is paid and every heir is accounted for.</p><span class="go">How it works →</span></a>
    <a class="card" href="/ways-to-get-land.html#buy"><span class="num">2</span><h3>Buying private land</h3><p>Check the title at the Registry of Deeds and walk the boundaries before any money changes hands.</p><span class="go">How it works →</span></a>
    <a class="card" href="/ways-to-get-land.html#patent"><span class="num">3</span><h3>Free patent on public land</h3><p>Only for natural-born Filipinos with long, continuous occupation and cultivation of public land that is classified alienable and disposable.</p><span class="go">How it works →</span></a>
  </div>
</section>

<section class="band" aria-labelledby="band-h">
  <div>
    <p class="kicker">Before you buy</p>
    <h2 id="band-h">13 documents to collect and check</h2>
    <p>Track which papers you have and which you've compared with the issuing office. Saved in your own browser; nothing is sent anywhere.</p>
  </div>
  <a class="btn" href="/checklist.html">Open the checklist</a>
</section>

<section class="section" aria-labelledby="guides-h">
  <h2 id="guides-h">Practical guides</h2>
  <div class="grid">
    <a class="card" href="/types-of-land.html"><h3>Types of land</h3><p>Titles, tax declarations, A&amp;D land, land reform awards and waterfront strips.</p><span class="go">Read →</span></a>
    <a class="card" href="/buying-safely.html"><h3>Buying safely</h3><p>The order to do things in, from the first visit to a title in your name.</p><span class="go">Read →</span></a>
    <a class="card" href="/taxes-and-fees.html"><h3>Taxes and fees</h3><p>What's due when land is sold or inherited, and who usually pays.</p><span class="go">Read →</span></a>
    <a class="card" href="/red-flags.html"><h3>Red flags</h3><p>Warning signs that mean: stop and check before you pay.</p><span class="go">Read →</span></a>
    <a class="card" href="/caring-for-your-land.html"><h3>Caring for your land</h3><p>Taxes, boundaries, caretakers and passing land on.</p><span class="go">Read →</span></a>
    <a class="card" href="/templates.html"><h3>Ready-to-send messages</h3><p>For sellers, the barangay, relatives and surveyors, in Tagalog and English.</p><span class="go">Read →</span></a>
  </div>
</section>
</div>""", current="index.html"))

# ===================== WHO CAN OWN =====================
PAGES.append(page("who-can-own-land.html", "Citizenship and land ownership in the Philippines",
"Who can own land in the Philippines: the limits for former natural-born Filipinos (BP 185, RA 8179), dual citizenship under RA 9225, Filipino citizens, and options for foreign nationals.",
'<div class="wrap narrow">' + head("Citizenship and ownership",
"Owning private land in the Philippines is generally reserved to Filipino citizens and to corporations at least 60% Filipino-owned. Former natural-born Filipinos have a limited exception. Dual citizens are Filipino citizens.") +
cite("const") + quick(QA_WHO) + """
<nav class="btn-row no-print" aria-label="On this page" style="margin:var(--s2) 0"><a class="btn small ghost" href="#former">Former Filipinos</a><a class="btn small ghost" href="#dual">Dual citizenship</a><a class="btn small ghost" href="#filipino">Filipino citizens</a><a class="btn small ghost" href="#foreign">Foreign nationals</a></nav>

<section id="former">
<h2>Can a former Filipino buy land in the Philippines?</h2>
<p>A natural-born Filipino who lost Philippine citizenship can still acquire private land, but only within set areas. Which limit applies depends on what the land is for.</p>
<div class="table-box"><table>
<thead><tr><th>Purpose</th><th>Urban land</th><th>Rural land</th><th>Law</th></tr></thead>
<tbody>
<tr><td><strong>Residence</strong></td><td>up to 1,000 m²</td><td>up to 1 hectare</td><td>BP 185</td></tr>
<tr><td><strong>Business or other purposes</strong></td><td>up to 5,000 m²</td><td>up to 3 hectares</td><td>RA 8179</td></tr>
</tbody></table></div>
""" + cite("bp185", "ra8179", "chicago") + """
<ul>
<li><strong>Urban or rural, not both.</strong> Under each law, someone who has acquired urban land can't also acquire rural land, and the other way around.</li>
<li><strong>Up to two lots</strong> for residence under BP 185, in different cities or municipalities, as long as the total stays within the limit.</li>
<li><strong>Married couples:</strong> if both spouses are former Filipinos, their combined land still has to fit within the limit.</li>
<li>These limits are for <strong>buying</strong> (being a "transferee"). Inheritance is different: the Constitution allows land to pass by hereditary succession.</li>
</ul>
<p>Expect to prove that you were natural-born, usually with your PSA birth certificate and old Philippine passport. The Registry of Deeds may ask for more.</p>
</section>

<section id="dual">
<h2>Does dual citizenship remove the limits?</h2>
<p>Under Republic Act 9225, a natural-born Filipino who became a citizen of another country can reacquire Philippine citizenship by taking an oath of allegiance, without being required to renounce the other citizenship. As a Philippine citizen again, the BP 185 and RA 8179 area limits no longer apply to you. Other rules (such as land reform and public-land rules) still do.</p>
""" + cite("ra9225", "cfo") + """
<ol class="steps">
<li><strong>Apply to the right office</strong><p>Abroad: the Philippine embassy or consulate covering where you live. In the Philippines: the Bureau of Immigration.</p></li>
<li><strong>Prepare proof you were natural-born</strong><p>Usually your PSA birth certificate and old Philippine passport, plus proof of your foreign naturalization. Each post publishes its own list and fee.</p></li>
<li><strong>Take the Oath of Allegiance</strong><p>After your petition is approved.</p></li>
<li><strong>Keep your papers safe</strong><p>You'll receive your Oath, an Order of Approval and an Identification Certificate from the Bureau of Immigration. Sellers, banks and the Registry of Deeds may ask to see them.</p></li>
</ol>
""" + cite("dcemb", "abuja") + """
<p>Unmarried children under 18 can usually be included as dependents.</p>
""" + cite("abuja") + """
</section>

<section id="filipino">
<h2>What should Filipino and dual citizens check?</h2>
<p>You can own private land without the BP 185 or RA 8179 limits. The age of majority, when you can sign contracts on your own, is <strong>18</strong>.</p>
""" + cite("const", "ra6809") + """
<p>Citizenship is only the first question. What matters next is the land itself and the papers: is it titled, is the seller really the owner, are there heirs, mortgages or occupants? Start with <a href="/types-of-land.html">Types of land</a> and <a href="/buying-safely.html">Buying safely</a>.</p>
</section>

<section id="foreign">
<h2>Can a foreigner own land in the Philippines?</h2>
<p>A foreign national can't acquire private land in the Philippines, except by hereditary succession. These are options people commonly discuss with a lawyer:</p>
""" + cite("const") + """
<div class="grid">
<div class="card"><h3>A condominium unit</h3><p>Foreign ownership is allowed as long as foreign owners together hold no more than 40% of the condominium project.</p>""" + cite("ra4726").replace('class="cite"', 'class="cite" style="margin:0"') + """</div>
<div class="card"><h3>A lease</h3><p>Leases of private land to foreigners who aren't registered investors fall under Presidential Decree 471 (commonly 25 years, renewable for 25). Registered foreign investors can lease longer, up to 99 years under RA 12252 (2025), subject to its conditions.</p>""" + cite("ra7652", "ra12252").replace('class="cite"', 'class="cite" style="margin:0"') + """</div>
</div>
<h3>Does land in a Filipino spouse's name belong to the foreign spouse?</h3>
<p>Land bought during the marriage and titled to the Filipino spouse belongs to the Filipino spouse. The foreign spouse does not gain ownership. In <em>Muller v. Muller</em> (2006), the Supreme Court refused a foreign husband's claim to be reimbursed for land he had paid for in his Filipino wife's name. Get independent legal advice before putting money into land you can't own.</p>
""" + cite("muller", "const") + """
<div class="warn"><span class="label">Don't use a "dummy"</span><p>Putting land in a Filipino's or a company's name while a foreigner secretly owns or controls it violates the Anti-Dummy Law. The arrangement can be void, and the people involved can face criminal charges.</p>""" + cite("ca108") + """</div>
</section>
""" + next_steps(
"Your citizenship decides which limits apply. Former Filipinos can buy within set areas; dual citizens can buy like any Filipino; foreign nationals can't buy land but have other options.",
["Your PSA birth certificate and old Philippine passport", "If you plan to reacquire citizenship: your embassy's or consulate's checklist and fee", "The intended use of the land (residence or business) and whether it's urban or rural"],
["A Philippine embassy or consulate, or the Bureau of Immigration (dual citizenship)", "A local lawyer, for your specific situation"],
["Is this land urban or rural under BP 185?", "Which documents will the Registry of Deeds need from me as a former Filipino or dual citizen?", "For foreign spouses: what are the risks of each option for my family?"],
'Once you know which rules apply, read <a href="/types-of-land.html">Types of land</a> and then <a href="/buying-safely.html">Buying safely</a>.') +
sources("const", "bp185", "ra8179", "chicago", "ra9225", "cfo", "dcemb", "abuja", "ra6809", "ra4726", "ra7652", "ra12252", "muller", "ca108") + "</div>",
current="who-can-own-land.html", faq=QA_WHO))

# ===================== TYPES OF LAND =====================
PAGES.append(page("types-of-land.html", "Types of land and papers in the Philippines",
"Titles (OCT, TCT) versus tax declarations, alienable and disposable public land, land reform awards (CLOA, EP), ancestral domains and waterfront easements, explained.",
'<div class="wrap narrow">' + head("Types of land",
"In the Philippines, what you're buying is as much a set of papers as it is soil. The papers tell you how secure ownership will be.") + quick(QA_TYPES) +
fig("farm.svg", "Rice fields with coconut trees and a carabao") + """
<h2>Titled land</h2>
<p>A <strong>title</strong> is registered with the Registry of Deeds under the Torrens system. An <strong>Original Certificate of Title (OCT)</strong> is the first title ever issued for a piece of land; a <strong>Transfer Certificate of Title (TCT)</strong> is issued each time titled land changes hands.</p>
<p>Titled land is the most secure form of ownership. One example: the law says no one acquires title to registered land just by occupying it for a long time (by "prescription" or "adverse possession").</p>
""" + cite("pd1529") + """
<p>A title is still only as good as the facts behind it. A forged deed, an unsettled estate or an unregistered claim can still cause problems, which is why you check the certified true copy and the people involved, not just the paper you're shown.</p>

<h2>Is a tax declaration the same as a title?</h2>
<p>A <strong>tax declaration</strong> ("tax dec") is issued by the city or provincial Assessor so the local government can collect real property tax (amilyar). It shows that someone has declared the land and, often, paid tax on it. <strong>A tax declaration is not a title</strong> and does not by itself prove ownership.</p>
<p>A lot of rural land is held this way. Long, continuous possession and tax payments can support an application for a title later, if the land is alienable and disposable. But there is no central register for tax declarations, and conflicting claims over the same area do happen, so it needs far more checking.</p>

<h2>Which public land can be privately owned?</h2>
<p>Land that has never been titled belongs to the State until it is granted. Only land classified <strong>alienable and disposable (A&amp;D)</strong> can become private property. Forest land, timberland, mangroves and protected areas can't be privately owned, however long someone has occupied them.</p>
<p>To check, ask the <strong>CENRO</strong> (Community Environment and Natural Resources Office, part of the DENR) for a certification of land classification for the exact lot.</p>
""" + cite("const", "lmb") + """

<h2>Land reform awards (CLOA and EP)</h2>
<p>Land awarded to farmer-beneficiaries under agrarian reform carries a Certificate of Land Ownership Award (CLOA) or an Emancipation Patent (EP). Under RA 6657, awarded land can't be sold or transferred for 10 years except by hereditary succession or to the government, the Land Bank or other qualified beneficiaries. Even after that, conditions can apply. Check with the <strong>Department of Agrarian Reform (DAR)</strong> before you consider buying.</p>
""" + cite("ra6657", "dar") + """

<h2>Ancestral domains</h2>
<p>Under the Indigenous Peoples' Rights Act, ancestral domains belong to the indigenous community and are generally not for sale to outsiders. If the area might be covered, ask the National Commission on Indigenous Peoples (NCIP).</p>
""" + cite("ra8371") + """

<h2>How close to the shore or a river can I build?</h2>
""" + fig("beach.svg", "A small house on a beachfront lot with a marker flag on the sand") + """
<p>Along the banks of rivers and streams and the shores of seas and lakes, a strip of land is subject to an easement of public use under the Water Code. Building or fencing inside it isn't allowed.</p>
<div class="table-box"><table>
<thead><tr><th>Area classification</th><th>Width of the strip</th></tr></thead>
<tbody><tr><td>Urban</td><td>3 meters</td></tr><tr><td>Agricultural</td><td>20 meters</td></tr><tr><td>Forest</td><td>40 meters</td></tr></tbody>
</table></div>
""" + cite("pd1067") + """
<p>So the area you can build on may be smaller than the lot. Ask the municipal or city planning office how the area is classified, and the CENRO where the strip is measured from.</p>
""" + next_steps(
"Before talking price, find out what kind of land and paper you're dealing with: a title, a tax declaration only, public land, a land reform award or ancestral land.",
["The title number or tax declaration number", "The lot number and location (for the CENRO and DAR)", "A sketch or survey plan, if there is one"],
["Registry of Deeds (titles)", "City or municipal Assessor (tax declarations)", "CENRO (land classification)", "DAR municipal office (land reform)", "NCIP (ancestral domains)"],
["Is this lot titled? If not, why not?", "Is it alienable and disposable? Can I get a certification?", "Is it covered by agrarian reform or an ancestral domain claim?", "For waterfront land: how is this area classified, and where does the easement start?"],
'Use the <a href="/checklist.html">checklist</a> to track the papers, then follow <a href="/buying-safely.html">Buying safely</a>.') +
sources("pd1529", "lra", "const", "lmb", "ra6657", "dar", "ra8371", "pd1067") + "</div>",
current="types-of-land.html", faq=QA_TYPES))

# ===================== WAYS TO GET LAND =====================
PAGES.append(page("ways-to-get-land.html", "Ways to acquire land in the Philippines",
"Inheriting family land, buying private land, or applying for a free patent on public land: what each involves, the papers, and the taxes.",
'<div class="wrap narrow">' + head("Ways to acquire land",
"Most families acquire land through inheritance, a purchase, or (for long-time occupants) a free patent on public land. Each has its own papers, taxes and pitfalls.") + quick(QA_WAYS) + """
<nav class="btn-row no-print" aria-label="On this page" style="margin:var(--s2) 0"><a class="btn small ghost" href="#inherit">Inheritance</a><a class="btn small ghost" href="#buy">Buying</a><a class="btn small ghost" href="#patent">Free patent</a></nav>

<section id="inherit">
<h2>1. Inheritance</h2>
<p>Many families have land in the province that nobody has looked after in years. Relatives abroad or in the city may not want the paperwork, and the land often ends up cared for by whoever shows interest.</p>
<p>Inheriting land is not automatic, and it is rarely quick. The estate has to be settled, the estate tax paid, and every heir accounted for before the title can move. Disagreements or missing heirs can take years.</p>
<p><strong>Start by asking.</strong> Talk with your parents, Lolo and Lola, titos and titas: what land does the family have, where are the papers, and who has been paying the amilyar?</p>
<h3>How inherited land usually moves to the heirs</h3>
<ol class="steps">
<li><strong>Gather the papers</strong><p>Death certificate; the title or tax declaration; birth and marriage certificates showing who the heirs are.</p></li>
<li><strong>Settle the estate</strong><p>If there's no will, no outstanding debts, and all heirs are of age (or properly represented) and agree, they can sign a notarized <strong>extrajudicial settlement</strong>. Notice of it must be published in a newspaper of general circulation once a week for three consecutive weeks. If the heirs don't agree, or there's a will, it goes to court.</p>""" + cite("rule74") + """</li>
<li><strong>Pay the estate tax</strong><p>For deaths from 1 January 2018, estate tax is 6% of the net estate. The return is generally due within one year of death.</p>""" + cite("ra10963", "bir") + """</li>
<li><strong>Transfer the title</strong><p>With the BIR's Certificate Authorizing Registration (CAR), the Registry of Deeds issues new titles; then update the tax declaration with the Assessor.</p></li>
</ol>
<div class="note"><p>If some heirs want to give up their share, ask a lawyer how to do it. Depending on how a waiver is written, it can be taxed like a donation.</p></div>
""" + case("Founder's family · Aklan", "<p>The founder's grandmother owned land in Aklan. The family moved to Manila and later to the United States, lost touch with the property, and it was eventually sold. The lesson the family took from it: ask your elders about family land while they can still tell you.</p>", "Shared by the founder. Not a rule.") + """
</section>

<section id="buy">
<h2>2. Buying private land</h2>
""" + fig("creator.svg", "Two young people filming their vegetable farm with a phone on a tripod") + """
<p>This is the most common path, and the one with the most traps. In short:</p>
<ol>
<li>Ask for the papers before you discuss price.</li>
<li>Get a certified true copy of the title from the Registry of Deeds yourself.</li>
<li>Visit the barangay, and walk the boundaries with a licensed geodetic engineer.</li>
<li>Have a local lawyer prepare the contract; sign a notarized Deed of Absolute Sale on full payment.</li>
<li>Pay the taxes on time, get the CAR, and register the new title in your name.</li>
</ol>
<p><a class="btn" href="/buying-safely.html">Buying safely, step by step</a></p>
</section>

<section id="patent">
<h2>3. Who can get a free patent on public land?</h2>
<p>The State still grants public land through <strong>free patents</strong>, but this is not "free land for anyone." Under RA 11573 (2021), an <strong>agricultural free patent</strong> is for a <strong>natural-born Filipino</strong> who doesn't own more than 12 hectares and who, personally or through predecessors, has <strong>continuously occupied and cultivated</strong> alienable and disposable agricultural public land for <strong>at least 20 years</strong> before applying. The patent can cover up to 12 hectares.</p>
""" + cite("ra11573") + """
<p>Residential free patents have their own rules, including at least 10 years of occupation and smaller area limits.</p>
""" + cite("bataan") + """
<p>Applications are filed with the CENRO or PENRO. Expect to need an approved survey, proof of possession (such as tax declarations, tax receipts and affidavits from neighbours), and certification that the land is A&amp;D. The law directs CENRO or PENRO to process applications within 120 days.</p>
""" + cite("pna") + """
<div class="warn"><span class="label">Not a route for newcomers</span><p>Occupying vacant public land today doesn't create a patent claim next year. The long, continuous occupation and cultivation is the heart of the application.</p></div>
</section>
""" + next_steps(
"Work out which path fits your family: land already in the family, a purchase, or a long-held claim to public land.",
["For inheritance: death certificate, title or tax dec, and proof of who the heirs are", "For buying: the seller's documents (see the checklist)", "For a free patent: proof of at least 20 years of occupation and cultivation, and tax records"],
["A local lawyer (estate settlement, contracts)", "BIR Revenue District Office (estate tax, CAR)", "CENRO or PENRO (free patents)"],
["Who are all the legal heirs, and do they agree?", "What's the deadline and amount for the estate tax in our case?", "Is this land A&D, and is there a pending application or claim on it?"],
'Choose your path, then use the <a href="/checklist.html">checklist</a> and <a href="/taxes-and-fees.html">Taxes and fees</a>.') +
sources("rule74", "ra10963", "bir", "ra11573", "bataan", "pna", "lmb") + "</div>",
current="ways-to-get-land.html", faq=QA_WAYS))

# ===================== BUYING SAFELY =====================
PAGES.append(page("buying-safely.html", "Buying land safely in the Philippines, step by step",
"How to buy private land in the Philippines carefully: documents to request, checking the title at the Registry of Deeds, the barangay visit, the deed of sale, taxes, the CAR and the new title.",
'<div class="wrap narrow">' + head("Buying safely, step by step",
"Look at the papers before you look at the view. Here is a sensible order, from the first visit to a title in your name.") + quick(QA_BUY) +
fig("papers.svg", "A land title with a seal next to a survey map with corner markers") + """
<ol class="steps">
<li><strong>Ask for the papers first</strong><p>Before discussing price, ask for a copy of the <strong>title</strong> (or tax declaration), the <strong>latest tax declaration</strong>, a <strong>real property tax clearance</strong> or this year's receipt, and the owner's <strong>valid IDs</strong>. The names must match the title.</p></li>
<li><strong>Get the title from the Registry of Deeds yourself</strong><p>Request a <strong>certified true copy</strong> from the Registry of Deeds for the province or city. Compare it with the seller's copy, and read the back pages (the <strong>memorandum of encumbrances</strong>) for mortgages, court cases (<em>lis pendens</em>), adverse claims and anything that doesn't match.</p></li>
<li><strong>Confirm the land on the ground</strong><p>Hire a licensed <strong>geodetic engineer</strong> to find the corner markers (muhon) and compare the boundaries with the technical description and the official survey. If the land is untitled, ask the CENRO to certify its classification.</p></li>
<li><strong>Visit the barangay</strong><p>Ask: Does this seller actually control the land? Are there boundary disputes? Is anyone living on or farming it? Occupants and tenants can tie up land for a long time.</p></li>
<li><strong>Confirm who has authority to sell</strong><p>If the registered owner has died, the estate has to be settled and all heirs must sign or authorize one person through a notarized <strong>Special Power of Attorney (SPA)</strong>. An SPA signed abroad must be properly notarized and authenticated for use in the Philippines. If the owner is married, the spouse's consent is usually needed. A lawyer should check every signer's authority.</p></li>
<li><strong>Have a local lawyer prepare the contract</strong><p>A <strong>Contract to Sell</strong> is common for installments: ownership stays with the seller until you finish paying. A <strong>Deed of Absolute Sale</strong> transfers ownership once paid, and must be <strong>notarized</strong> to be registered.</p></li>
<li><strong>Pay the transfer taxes on time</strong><p>Capital gains tax and documentary stamp tax are paid to the BIR; the BIR then issues the <strong>Certificate Authorizing Registration (CAR)</strong>. The local transfer tax is paid to the provincial or city treasurer. See <a href="/taxes-and-fees.html">Taxes and fees</a>.</p></li>
<li><strong>Register, then update the tax declaration</strong><p>Bring the notarized deed, CAR, owner's duplicate title, tax clearances and receipts to the Registry of Deeds, which cancels the old title and issues a new <strong>TCT in your name</strong>. Then ask the Assessor for a new tax declaration in your name.</p></li>
</ol>
""" + cite("pd1529", "bir", "ra7160") + """
<div class="good"><span class="label">Tip: agree in writing who pays which tax</span><p>Some buyers agree with the seller to withhold the capital gains tax from the price and pay it to the BIR directly, so the CAR isn't delayed by a missed deadline. Whatever you agree, put it in the deed and have your lawyer review it.</p></div>
<div class="warn"><span class="label">If the title has a mortgage</span><p>Don't pay the seller in full first. Your lawyer can arrange for part of the price to settle the loan directly, so the lender releases the owner's duplicate title and a cancellation of mortgage can be annotated.</p></div>

<h2>Who should be on your side</h2>
<ul>
<li><strong>A local lawyer</strong> who knows that area's Registry of Deeds and Assessor. Ask for the scope and fee in writing.</li>
<li><strong>A licensed geodetic engineer</strong> for the survey and boundaries.</li>
<li><strong>A notary public</strong> for the deed and any SPA.</li>
</ul>

<div class="case"><span class="label">Example (hypothetical)</span><p>A buyer is shown a photocopy of a title. The certified true copy from the Registry of Deeds shows the registered owner died years ago and the estate was never settled. Before anything can be signed, all the heirs must be identified, the estate settled, and either every heir signs the deed or they authorize one person through an SPA.</p><p class="fine">An illustration of a common situation, not a real case.</p></div>
""" + next_steps(
"A sale is only safe when the title, the land on the ground and the people signing all check out, and the transfer is registered in your name.",
["The 13 documents on the checklist", "Your IDs and proof of citizenship", "Funds for taxes and fees, not just the price"],
["Registry of Deeds (certified true copy, registration)", "Licensed geodetic engineer", "Barangay hall", "Local lawyer and notary", "BIR Revenue District Office", "Assessor and Treasurer"],
["Does the certified true copy match the seller's copy, including the back pages?", "Do the corner markers match the technical description?", "Who must sign, and does each signer have authority?", "Who pays each tax, and by when?"],
'Track your documents on the <a href="/checklist.html">checklist</a>. After registration, see <a href="/caring-for-your-land.html">Caring for your land</a>.') +
'<p class="no-print"><a class="btn" href="/checklist.html">Open the checklist</a></p>' +
sources("pd1529", "lra", "bir", "ra7160", "lmb") + "</div>",
current="buying-safely.html", faq=QA_BUY))

# ===================== CHECKLIST =====================
# Item ids c1..c13 are kept from v1 so saved ticks carry over. "v" ids are new (verification step).
CHECK = [
 ("Part 1 · What the official records say", [
  ("c1", "Owner's duplicate copy of the title (OCT or TCT)", "The title the seller holds, on LRA security paper.", "Compare names, title number, lot and area with the certified true copy (next item)."),
  ("c2", "Certified true copy of the title", "Requested by you from the Registry of Deeds.", "Registry of Deeds: confirm the title is current and matches the owner's copy."),
  ("c3", "Back pages: memorandum of encumbrances", "Mortgages, lis pendens (court cases), adverse claims, liens.", "Read on the certified true copy; ask your lawyer about anything annotated."),
  ("c6", "Approved survey plan and cadastral map", "Shows where the lot sits on the official map.", "Your geodetic engineer compares it with DENR records and the land on the ground."),
  ("c8", "Land classification certification", "Shows the land is alienable and disposable, not forest. Essential for untitled land.", "CENRO for the area."),
 ]),
 ("Part 2 · Taxes and local records", [
  ("c4", "Latest tax declaration", "From the Assessor: owner, area and classification.", "Assessor's office: confirm it's the latest and matches the title."),
  ("c5", "Real property tax clearance or receipts", "Amilyar paid up to the current year.", "City or municipal Treasurer."),
  ("c7", "Technical description and boundary check", "Bearings and distances of the boundaries.", "Licensed geodetic engineer, on site, with the corner markers."),
  ("c9", "BIR Certificate Authorizing Registration (CAR)", "Comes after the sale, once transfer taxes are paid.", "BIR Revenue District Office."),
 ]),
 ("Part 3 · The people and the deal", [
  ("c10", "Notarized Deed of Absolute Sale", "Correct names, lot, area and price; signed by all owners and spouses.", "Your lawyer reviews it before signing."),
  ("c11", "Special Power of Attorney, if anyone signs for others", "From each owner or heir not signing personally.", "Your lawyer checks the SPA's wording, notarization and authentication."),
  ("c12", "Barangay certification", "No boundary disputes or occupants known to the barangay.", "Barangay hall; ask the DAR municipal office if there could be farm tenants."),
  ("c13", "Valid IDs of all signers, and a vicinity map", "IDs matching the title; a sketch of how to reach the land.", "Compare IDs with the title and the deed."),
 ]),
]
n = 0
items = ""
for part, rows in CHECK:
    items += '<h2 class="layer">%s</h2><ol class="checklist">' % part
    for cid, t, what, ver in rows:
        n += 1
        items += ('<li><h3>%d. %s</h3><p class="what">%s</p><p class="verify"><strong>Check with:</strong> %s</p>'
                  '<div class="ticks"><label for="%s"><input type="checkbox" id="%s" data-kind="have"> I have this document</label>'
                  '<label for="%sv"><input type="checkbox" id="%sv" data-kind="verify"> Compared with the source office</label></div>'
                  '<span class="notes-line" aria-hidden="true"></span></li>') % (n, t, what, ver, cid, cid, cid, cid)
    items += "</ol>"
PAGES.append(page("checklist.html", "Before-you-buy checklist: 13 land documents",
"A printable checklist of 13 documents to collect and check before buying land in the Philippines. Progress is saved in your own browser.",
'<div class="wrap narrow">' + head("Before-you-buy checklist",
"Thirteen documents to collect and check. If one is missing or doesn't match, stop and find out why before you pay.") + quick(QA_CHECK) + """
<p class="print-only">Aking Lupa · akinglupa.com/checklist.html · Printed checklist</p>
<div class="warn"><span class="label">Collecting is not the same as clearing</span><p>Ticking a box only records that you have a paper, or that you compared it with the office that issued it. It does not mean the title or the sale has been legally cleared. Have a lawyer review the documents before you sign or pay.</p></div>
<div class="progress-box no-print" aria-live="polite">
<p style="margin:0;font-weight:700">Documents collected: <span data-count="have">0 of 13</span></p>
<div class="progress" aria-hidden="true"><span data-progress="have"></span></div>
<p style="margin:var(--s2) 0 0;font-weight:700">Compared with the source office: <span data-count="verify">0 of 13</span></p>
<div class="progress v" aria-hidden="true"><span data-progress="verify"></span></div>
<p class="fine">Your ticks are saved in this browser on this device only (local storage). They aren't sent anywhere, won't appear on your other devices, and are deleted if you clear your browser data.</p>
</div>
<div data-checklist>""" + items + """</div>
<div class="btn-row" style="margin-top:var(--s5)"><button class="btn ghost small" type="button" data-print>Print this checklist</button><button class="btn ghost small" type="button" data-reset>Clear my ticks</button></div>
<p style="margin-top:var(--s5)">For untitled (tax declaration) land, items 1–3 won't exist; items 4, 5, 7 and 8 become even more important.</p>
""" + next_steps(
"The checklist helps you organize the documents. The decisions about whether the land is safe to buy should be made with a lawyer and a geodetic engineer.",
"Print this page or keep it open on your phone while you collect papers.",
["Registry of Deeds", "Assessor and Treasurer", "CENRO", "Barangay hall", "Licensed geodetic engineer", "Local lawyer"],
["Which of these documents are missing, and why?", "Does every document name the same owner, lot and area?"],
'When all 13 are in hand and checked, follow the transfer steps in <a href="/buying-safely.html">Buying safely</a>.') +
sources("pd1529", "lra", "lmb", "bir", "ra7160") + "</div>",
current="checklist.html", faq=QA_CHECK))

# ===================== TAXES =====================
PAGES.append(page("taxes-and-fees.html", "Taxes and fees on land in the Philippines",
"Capital gains tax, documentary stamp tax, local transfer tax, registration fees, estate tax, donor's tax and annual real property tax (amilyar) explained.",
'<div class="wrap narrow">' + head("Taxes and fees",
"What's due when land is sold or inherited, who usually pays, and why deadlines matter.") + quick(QA_TAX) + """
<h2>What taxes are due when land is sold?</h2>
<p>The BIR taxes below are computed on the <strong>highest</strong> of: the price in the deed, the BIR zonal value, and the fair market value in the tax declaration.</p>
<div class="table-box"><table>
<thead><tr><th>Tax or fee</th><th>Rate</th><th>Paid to</th><th>Customarily paid by</th></tr></thead>
<tbody>
<tr><td>Capital gains tax (land held as a capital asset)</td><td>6%</td><td>BIR</td><td>Seller</td></tr>
<tr><td>Documentary stamp tax</td><td>1.5%</td><td>BIR</td><td>Buyer</td></tr>
<tr><td>Local transfer tax</td><td>Up to 0.5% (provinces); up to 0.75% (Metro Manila cities and municipalities)</td><td>Provincial or city treasurer</td><td>Buyer</td></tr>
<tr><td>Registration fees</td><td>Per the LRA fee schedule, based on value</td><td>Registry of Deeds</td><td>Buyer</td></tr>
</tbody></table></div>
""" + cite("ra10963", "bir", "ra7160", "lra") + """
<p>"Customarily paid by" is custom, not law. The deed can allocate the taxes differently, so agree on it in writing.</p>
<p><strong>Deadlines:</strong> capital gains tax is generally due within 30 days of the sale. The documentary stamp tax has its own deadline. Confirm both with the BIR Revenue District Office (RDO) for the property, because late payment adds surcharges and interest, and the BIR won't issue the CAR until everything is paid.</p>

<h3>Example</h3>
<p>Price in the deed ₱800,000; zonal value ₱1,000,000; tax declaration value ₱600,000. The highest is ₱1,000,000:</p>
<ul>
<li>Capital gains tax: 6% × ₱1,000,000 = <strong>₱60,000</strong></li>
<li>Documentary stamp tax: 1.5% × ₱1,000,000 = <strong>₱15,000</strong></li>
<li>Transfer tax at 0.5% (outside Metro Manila): <strong>₱5,000</strong> (your province's ordinance sets the actual rate and base)</li>
</ul>
<p>Add registration fees and professional fees (lawyer, notary, geodetic engineer).</p>

<h2>What taxes apply when land is inherited or given?</h2>
<p><strong>Estate tax</strong> is 6% of the net estate for deaths from 1 January 2018, with the return generally due within one year of death. <strong>Donor's tax</strong> on gifts is also 6% (of gifts above the yearly exemption). Transfer tax and registration fees still apply when the title moves.</p>
""" + cite("ra10963", "bir") + """

<h2>What is amilyar, and when is it paid?</h2>
<p>Paid to the city or municipal treasurer, based on the assessed value in the tax declaration, at a rate set by the local government within limits in the Local Government Code. Many local governments give a discount for early payment. Unpaid amilyar accumulates interest, and the local government can eventually sell delinquent property at public auction.</p>
""" + cite("ra7160") + next_steps(
"Taxes are part of the cost of land. Late payment delays the title and adds penalties.",
["The zonal value (from the BIR RDO) and the tax declaration value", "A written agreement on who pays each tax", "Funds for taxes and fees on top of the price"],
["BIR Revenue District Office for the property's location", "Provincial or city treasurer (transfer tax, amilyar)", "Registry of Deeds (registration fees)"],
["What's the zonal value for this lot?", "What are the exact deadlines and documents for capital gains and documentary stamp tax?", "What is this province's or city's transfer tax rate?"],
'After the CAR is issued, register the transfer: see <a href="/buying-safely.html">Buying safely</a>, step 8.') +
sources("ra10963", "bir", "ra7160", "lra") + "</div>",
current="taxes-and-fees.html", faq=QA_TAX))

# ===================== RED FLAGS =====================
FLAGS = [
 ("\"Wala pang titulo, pero may tax dec.\"", "A tax declaration is not a title. Ask why there's no title, check the land classification with the CENRO, and expect much more checking.", "pd1529"),
 ("The seller only has a photocopy", "Request a certified true copy from the Registry of Deeds yourself. Photocopies can be altered.", "lra"),
 ("The name on the title isn't the seller's", "Ask how they have authority to sell: a settled estate, an SPA, or an earlier sale that was never registered. Have your lawyer check.", None),
 ("One relative selling the family lot", "If the owner has died, every heir must sign or authorize the sale. A sale without them can be challenged later.", "rule74"),
 ("Pressure to pay a large deposit today", "A genuine seller can wait while you check. Don't pay a significant amount before the Registry of Deeds check.", None),
 ("People living on or farming the land", "Ask the barangay who they are, and ask DAR about possible farm tenants. Removing occupants can take a long time.", "ra6657"),
 ("Land by the sea, a river, or in the hills", "Check the waterfront easement and whether the area is forest or protected land.", "pd1067"),
 ("\"It's a land reform award, but you can buy it\"", "Awarded land has strict limits on transfer. Check with DAR first.", "ra6657"),
 ("A deal that needs a \"dummy\"", "Putting land in a Filipino's name for a foreigner who really controls it is illegal, and the deal can be void.", "ca108"),
 ("The boundaries are \"more or less\"", "Hire a licensed geodetic engineer and find the corner markers before you pay.", None),
 ("Unpaid amilyar", "Back taxes stay with the property. Agree how they'll be paid before the transfer.", "ra7160"),
 ("Someone offers to \"fix\" the papers quickly", "Fixers and falsified documents tend to go together. Deal with the offices directly.", None),
]
PAGES.append(page("red-flags.html", "Red flags when buying land in the Philippines",
"Warning signs when buying land in the Philippines: tax declaration only, photocopied titles, missing heirs, occupants, land reform awards, dummies and fixers.",
'<div class="wrap narrow">' + head("Red flags",
"None of these automatically means \"don't buy.\" Each one means: stop and check before you pay.") + quick(QA_FLAGS) +
"".join('<div class="warn"><p><strong>%s</strong><br>%s</p>%s</div>' % (t, d, cite(k) if k else "") for t, d, k in FLAGS) +
next_steps(
"A red flag is a reason to slow down and verify, usually with a professional.",
["Write down which red flags apply to this lot", "Gather the related documents from the checklist"],
["Your local lawyer", "The office related to the flag (Registry of Deeds, CENRO, DAR, barangay)"],
["What exactly is missing or doesn't match?", "Can it be fixed before the sale, and who pays to fix it?"],
'Use the <a href="/checklist.html">checklist</a>, then follow <a href="/buying-safely.html">Buying safely</a>.') +
sources("pd1529", "lra", "rule74", "pd1067", "ra6657", "ca108", "ra7160") + "</div>",
current="red-flags.html", faq=QA_FLAGS))

# ===================== CARING =====================
PAGES.append(page("caring-for-your-land.html", "Caring for your land in the Philippines",
"Keeping land secure once it's yours: paying amilyar, keeping the tax declaration current, marking boundaries, written caretaker arrangements, and planning how land passes on.",
'<div class="wrap narrow">' + head("Caring for your land",
"Pangangalaga. Getting the title is a beginning. These habits help keep land secure and in the family.") + quick(QA_CARE) +
fig("compound.svg", "A family compound with three houses around a shared yard and a fence") + """
<h2>Keep the papers and taxes current</h2>
<ul>
<li>Pay the <strong>amilyar</strong> every year and keep the receipts.</li>
<li>Make sure the <strong>tax declaration is in your name</strong>, not the previous owner's.</li>
<li>Store the owner's duplicate title safely, with a scanned copy, and make sure someone you trust knows where it is.</li>
</ul>
""" + cite("ra7160") + """
<h2>Mark and watch your boundaries</h2>
<ul>
<li>Keep the corner markers (muhon) visible; ask a geodetic engineer to restore missing ones.</li>
<li>A fence and a simple sign help neighbours know where the land ends.</li>
<li>Visit regularly, or have someone you trust do so.</li>
</ul>
<h2>Caretakers and people on your land</h2>
<p>If someone lives on your land to watch or work it, put the arrangement <strong>in writing</strong>: who they are, that they're there with your permission, what they do, and what happens when the arrangement ends. Ask a lawyer to prepare it. If they'll farm the land, talk to DAR as well, because agricultural tenants have rights under agrarian law.</p>
""" + cite("ra6657") + """
<div class="good"><span class="label">Good to know</span><p>No one acquires title to registered land just by occupying it for a long time. Even so, removing an occupant can take time and money, so clear written arrangements are worth it.</p>""" + cite("pd1529") + """</div>
<h2>Plan how the land passes on</h2>
<p>Titles kept "until I'm gone" can turn into years of family disagreement and an estate that's hard to settle. While everyone is able, talk as a family about the land, and ask a lawyer about the options, such as a will, a donation during your lifetime (donor's tax is 6% of gifts above the yearly exemption), or co-ownership arrangements.</p>
""" + cite("ra10963") + next_steps(
"Caring for land means keeping the taxes, records, boundaries and family plans in order.",
["Amilyar receipts and the current tax declaration", "A safe place for the owner's duplicate title", "A written agreement for any caretaker"],
["City or municipal Treasurer and Assessor", "Licensed geodetic engineer (markers)", "Local lawyer (caretaker agreement, estate planning)", "DAR (if the land is farmed by others)"],
["Is my tax declaration in my name and up to date?", "Are all corner markers in place?", "What's the best way for our family to plan for passing on this land?"],
'Share the <a href="/templates.html">message templates</a> with family when you start these conversations.') +
sources("ra7160", "pd1529", "ra6657", "dar", "ra10963") + "</div>",
current="caring-for-your-land.html", faq=QA_CARE))

# ===================== TEMPLATES =====================
TPL = [
 ("t1", "To a seller: asking for the papers",
"""Hi po [SELLER NAME],

Interesado po kami sa lote ninyo sa [BARANGAY, TOWN]. Bago po kami mag-usap tungkol sa presyo, puwede po ba naming makita ang mga sumusunod?

1. Kopya ng titulo (TCT o OCT), harap at likod
2. Pinakabagong tax declaration
3. Real property tax clearance o resibo ng amilyar ngayong taon
4. Valid ID ng may-ari na nasa titulo
5. Kung hindi po kayo ang nasa titulo: SPA o mga papeles ng mana

Salamat po!
[YOUR NAME]"""),
 ("t2", "To the barangay captain: before buying",
"""Magandang araw po Kapitan,

Ako po si [YOUR NAME]. Balak po naming bilhin ang lote na pag-aari ni [OWNER NAME ON TITLE], Lot [LOT NO.], sa inyong barangay.

Gusto ko lang po sanang itanong:
- Siya po ba talaga ang may hawak ng lupang ito?
- May alitan po ba sa hangganan (boundary) sa mga kapitbahay?
- May nakatira o nagsasaka po ba sa loob ng lote?

Kung maaari po, kukuha rin kami ng barangay certification. Salamat po.
[YOUR NAME], [PHONE]"""),
 ("t3", "To relatives: asking about family land",
"""Hi Tito/Tita [NAME],

May tanong lang po ako tungkol sa lupa ng pamilya. Natatandaan n'yo po ba kung may lote sina Lolo at Lola sa [PROVINCE]?

- Saan po ito, at gaano kalaki?
- May titulo po ba o tax declaration lang?
- Sino po ang may hawak ng mga papeles?
- Sino po ang nagbabayad ng amilyar?

Gusto ko lang pong malaman para hindi mawala sa pamilya. Salamat po!"""),
 ("t4", "To a geodetic engineer: asking for a quote",
"""Good day Engr. [NAME],

I'm considering a lot in [BARANGAY, TOWN, PROVINCE], Lot [LOT NO.], about [AREA] sq m, covered by [TCT/OCT NO. or TAX DEC NO.].

Could you give me a quote to:
1. Find and check the corner markers (muhon) against the technical description
2. Check for overlaps with neighbouring lots on the cadastral map
3. Prepare a sketch or relocation survey

When would you be available to visit the site? Thank you.
[YOUR NAME], [PHONE]"""),
 ("t5", "Points for a caretaker agreement (to discuss with your lawyer)",
"""Caretaker agreement: points to discuss with a lawyer
- Names of the owner and the caretaker
- The land: lot number, title or tax dec number, location
- The caretaker stays with the owner's permission, as caretaker or worker
- What work is expected, and the pay or benefits
- No subletting and no new structures without written permission
- How either side can end the agreement, and with how much notice
- When the caretaker leaves after it ends
- Signatures, witnesses and notarization
- When to review or renew it"""),
]
tpl_html = ""
for tid, title, body in TPL:
    tpl_html += ('<div class="tpl"><h2>%s</h2><pre id="%s">%s</pre>'
                 '<button class="btn small copy-btn" type="button" data-copy="#%s">Copy</button></div>') % (title, tid, e(body), tid)
PAGES.append(page("templates.html", "Ready-to-send messages about land",
"Copy-ready messages in Tagalog and English for land sellers, barangay captains, relatives and geodetic engineers.",
'<div class="wrap narrow">' + head("Ready-to-send messages",
"Copy, fill in the [BRACKETS], and send. Don't post IDs, title numbers or addresses in public groups.") + tpl_html + "</div>",
current="templates.html"))

# ===================== GLOSSARY =====================
GL = [
 ("A&D (alienable and disposable)", "Public land that the State has classified as open to private ownership. Only A&D land can be titled."),
 ("Amilyar", "Annual real property tax paid to the city or municipal treasurer."),
 ("Adverse claim", "A note on a title that someone claims a right to the land."),
 ("Assessor", "The local office that issues tax declarations and sets assessed values."),
 ("BIR", "Bureau of Internal Revenue. Collects capital gains, documentary stamp, estate and donor's taxes."),
 ("BP 185", "Batas Pambansa 185. Lets former natural-born Filipinos acquire land for a residence: up to 1,000 m² urban or 1 hectare rural."),
 ("CAR", "Certificate Authorizing Registration. Issued by the BIR once transfer taxes are paid; needed to transfer the title."),
 ("Cadastral map", "The official map of numbered lots in a town or city."),
 ("CENRO / PENRO", "Community / Provincial Environment and Natural Resources Office of the DENR. Handles land classification and free patents."),
 ("Certified true copy", "A copy of the title issued by the Registry of Deeds from its own records."),
 ("CLOA / EP", "Certificate of Land Ownership Award / Emancipation Patent. Titles awarded under agrarian reform, with limits on transfer."),
 ("Contract to Sell", "A contract used for installment purchases. Ownership stays with the seller until full payment."),
 ("Deed of Absolute Sale", "The contract that transfers ownership on full payment. Must be notarized to be registered."),
 ("Documentary stamp tax", "A 1.5% BIR tax on the deed of sale."),
 ("Dual citizen", "A former natural-born Filipino who reacquired Philippine citizenship under RA 9225 while keeping another citizenship."),
 ("Easement", "A strip of land subject to a right of use by others, such as the strip along waterways."),
 ("Extrajudicial settlement", "A notarized agreement among heirs dividing an estate without going to court, when legal conditions are met."),
 ("Free patent", "A grant of public A&D land to a qualified natural-born Filipino who has occupied and cultivated it for the required period."),
 ("Geodetic engineer", "A licensed surveyor who measures land and sets corner markers."),
 ("Lis pendens", "A note on a title that a court case involves the land."),
 ("LRA / Registry of Deeds", "The Land Registration Authority and its local Registries of Deeds, which keep the official title records."),
 ("Muhon", "A concrete corner marker of a lot."),
 ("NCIP", "National Commission on Indigenous Peoples. Handles ancestral domains."),
 ("OCT / TCT", "Original / Transfer Certificate of Title."),
 ("RA 8179", "Republic Act 8179. Lets former natural-born Filipinos acquire land for business: up to 5,000 m² urban or 3 hectares rural."),
 ("SPA", "Special Power of Attorney. Authorizes one person to act or sign for another."),
 ("Tax declaration (tax dec)", "The Assessor's record for real property tax. Not a title."),
 ("Zonal value", "The BIR's per-square-meter value for an area, used to compute taxes."),
]
PAGES.append(page("glossary.html", "Glossary of Philippine land terms",
"Plain-language meanings of Philippine land terms: OCT, TCT, tax declaration, A&D, CAR, SPA, lis pendens, muhon and more.",
'<div class="wrap narrow">' + head("Glossary", "Terms you'll hear at the Registry of Deeds, the Assessor and the BIR.") +
'<dl class="gloss">' + "".join("<dt>%s</dt><dd>%s</dd>" % (e(a), e(b)) for a, b in GL) + "</dl></div>",
current="glossary.html"))

# ===================== BAKIT LUPA =====================
PAGES.append(page("bakit-lupa.html", "Why land matters (Bakit lupa?)",
"The founder's reflection on land, stewardship, family and faith, and why Aking Lupa exists.",
'<div class="wrap narrow">' + head("Why land matters",
"Bakit lupa? This page is the founder's personal reflection. The guides elsewhere on the site stick to the rules and the papers.") + """
<p>Our family came home to the Philippines in 2026. Before that, I spent time walking the provinces with my father, learning to read land papers the way a mechanic reads an engine. This site is what I wish someone had handed me much earlier.</p>
<p>The city teaches us to measure wealth in salaries, condos and numbers on a screen. Land is different. A modest piece of land in the province can hold a home, a garden and a family's memories. Cared for, it can outlast us. It also asks a lot: work, patience and attention.</p>
<p>For many Filipino families, land is also history. Over generations, many ordinary families lost their hold on the land, often because they didn't have the papers or didn't know the rules. Today the rules are public. Aking Lupa exists to help families learn them, so that land can stay with the people who care for it.</p>
<p>So ask your Lola about the old family lot. Learn what a title looks like. Walk your boundaries. And teach your children early that land is something you look after, not just something you own.</p>
<blockquote style="margin:var(--s6) 0;padding:var(--s4) var(--s5);background:var(--sand-2);border-radius:var(--r)">
<p style="margin:0">"If my people, which are called by my name, shall humble themselves, and pray, and seek my face, and turn from their wicked ways; then will I hear from heaven, and will forgive their sin, and will heal their land."</p>
<p class="fine">2 Chronicles 7:14, King James Version</p>
</blockquote>
<p>— Ram, founder of Aking Lupa</p>
<p><a class="btn" href="/who-can-own-land.html">Start with citizenship and ownership</a></p>
</div>""", current="bakit-lupa.html"))


# ===================== YOUTH =====================
QA_YOUTH = [
 ("Can a young person own land in the Philippines?", "Yes. A minor can inherit land or receive it as a gift, but parents or a guardian manage it and sign for them. From 18, the age of majority, you can buy, sell and register land in your own name."),
 ("I don't have money. How can I start?", "Start by learning: help on family land, ask your elders what land the family has, join a 4-H Club or ATI training, and save. From 18 to 30, the Department of Agriculture's Young Farmers Challenge offers competitive start-up grants for agribusiness ideas."),
 ("Isn't living on a farm too hard?", "It's still work, but it's different now. Solar power, pumped water, Starlink internet and new farm-to-market roads mean you can live on your land and stay connected, even keep an online job while the farm grows."),
 ("Is farming only for older people?", "No. Department of Agriculture documents put the average Filipino farmer in their mid-to-late 50s, and the government is actively looking for young farmers and agripreneurs."),
]
PAGES.append(page("youth.html", "For the youth: owning and caring for land in the Philippines",
"A guide for young Filipinos on starting a life with land: what you can do before and after 18, family land, 4-H and ATI training, the DA Young Farmers Challenge, and bringing digital skills to farming.",
'<div class="wrap narrow">' + head("For the youth",
"Para sa kabataan. Many young Filipinos are told that the future is somewhere else, later. Here's another way to see it: your future can be something you live in now, the land you learn about, care for and cultivate, little by little.") +
quick(QA_YOUTH) + fig("creator.svg", "Two young people filming their vegetable farm with a phone on a tripod") + """
<h2>Why start young?</h2>
<ul>
<li><strong>Time is on your side.</strong> Learning to read land papers, to farm, and to work with family takes years. Starting early means you're ready when the chance comes.</li>
<li><strong>Family land often goes to the one who shows up.</strong> In many families, relatives abroad or in the city don't want the work, and the land ends up cared for by whoever is interested. That can be you.</li>
<li><strong>The country needs young farmers.</strong> Department of Agriculture documents put the average age of Filipino farmers at 55 to 59, and warn of a shortage of farmers in the coming years.</li>
</ul>
""" + cite("mc49") + """

<h2>"Isn't it too hard?" Yes, it's work. But it's different now.</h2>
<p>Our Lolos and Lolas farmed without electricity, without easy water, and cut off from the rest of the world. Much of what made rural life so hard has changed:</p>
<div class="grid">
<div class="card"><h3>Power from the sun</h3><p>Solar panels and batteries are now widely sold in the Philippines. A small system can run lights, a fridge, a pump and your laptop, even far from the power lines.</p></div>
<div class="card"><h3>Water you can pump</h3><p>Many places have springs or groundwater. A solar pump can fill a tank for your house and garden. A well needs a water permit from the National Water Resources Board (NWRB), and you should have the water tested.</p>""" + cite("nwrb", "pd1067").replace('class="cite"', 'class="cite" style="margin:0"') + """</div>
<div class="card"><h3>Internet anywhere</h3><p>Starlink satellite internet reaches across the Philippines, including places far from cell towers. Since 2026, Globe also offers Starlink signal straight to phones.</p>""" + cite("starlink", "globestar").replace('class="cite"', 'class="cite" style="margin:0"') + """</div>
<div class="card"><h3>Roads to market</h3><p>The government keeps building farm-to-market roads. The DA counts about 70,000 km built of the roughly 131,000 km needed, so check the road to any lot you consider.</p>""" + cite("fmr").replace('class="cite"', 'class="cite" style="margin:0"') + """</div>
</div>
<p>Put together, that means you can live on the land and stay connected: keep an online job or business, sell your harvest directly, and share the life you're building, all from the farm. You can have both the tech and the agri.</p>
<div class="note"><p>It still takes work, money to start and patience, and you'll need to plan for typhoons and dry months. But it's not the isolated, back-breaking life it once was. It doesn't have to be scary.</p></div>

<h2>A plan that isn't scary</h2>
<ol class="steps">
<li><strong>Work for a few years and save</strong><p>Keep your job, in the city or abroad. Put part of every paycheck toward your land.</p></li>
<li><strong>Learn while you save</strong><p>Spend weekends and vacations on family land, take an ATI or 4-H training, and learn the papers on this site.</p></li>
<li><strong>Buy a small lot, carefully</strong><p>Check the title, the boundaries and the road. Use the <a href="/checklist.html">checklist</a> and <a href="/buying-safely.html">Buying safely</a>.</p></li>
<li><strong>Build in stages</strong><p>Water first, then solar, a simple house, internet, and a garden. Plant fruit trees early, because they take years.</p></li>
<li><strong>Move when you're ready</strong><p>Keep your online income while the farm grows. Your future isn't somewhere else anymore; you're living in it.</p></li>
</ol>

<h2>What can I do before I turn 18?</h2>
<ul>
<li><strong>Learn by doing.</strong> Help on family land. Look after a garden, a few chickens or goats. Small responsibilities teach the most.</li>
<li><strong>Ask your elders.</strong> What land does the family have? Where are the papers? Who pays the amilyar? Use our <a href="/templates.html">message to relatives</a>.</li>
<li><strong>Join a 4-H Club.</strong> It's a youth organization run with the Agricultural Training Institute (ATI) of the Department of Agriculture, for students and out-of-school youth.</li>
<li><strong>Learn the papers.</strong> Read <a href="/types-of-land.html">Types of land</a> and the <a href="/checklist.html">checklist</a> with your parents.</li>
</ul>
""" + cite("ati4h") + """
<p>A minor can own land, for example by inheritance or as a gift, but parents or a guardian manage the property and sign for the child until the child turns 18.</p>
""" + cite("famcode", "ra6809") + """

<h2>What can I do from 18?</h2>
<p>At 18 you reach the age of majority: you can sign contracts, buy land, and register a title in your own name. That also means you're responsible for checking everything before you sign.</p>
""" + cite("ra6809") + """
<ol class="steps">
<li><strong>Help settle family land</strong><p>If an elder has passed away, offer to help gather the papers and work with a lawyer to settle the estate. See <a href="/ways-to-get-land.html#inherit">Inheritance</a>.</p></li>
<li><strong>Start on land you can use</strong><p>Work family land, or lease a small plot with a written agreement. If you'll farm someone else's land, ask the DAR municipal office about tenancy rules first.</p></li>
<li><strong>Save toward a small lot</strong><p>A modest lot you can afford and check properly is better than a big one with problems. Use <a href="/buying-safely.html">Buying safely</a> and the <a href="/red-flags.html">red flags</a>.</p></li>
<li><strong>Look for youth programs</strong><p>The Department of Agriculture's <strong>Young Farmers Challenge</strong> is a competitive grant program for Filipinos aged 18 to 30 with agribusiness ideas. Winners can also get access to credit such as the Kapital Access for Young Agripreneurs (KAYA) loan program. Calls open in batches, so watch the DA's announcements.</p>""" + cite("yfc", "yfc2025", "kaya") + """</li>
</ol>
<div class="warn"><span class="label">Be careful with "free land" offers</span><p>A free patent on public land is for natural-born Filipinos who have occupied and farmed the land for at least 20 years. Moving onto empty land today doesn't create a claim. See <a href="/ways-to-get-land.html#patent">Free patents</a>.</p></div>

<h2>Bring your skills with you</h2>
<p>You don't have to give up your phone or your plans to work the land. Young farmers are combining the two:</p>
<div class="grid">
<div class="card"><h3>Share the journey</h3><p>Document your farm or homestead on social media. Audiences follow real, slow-living stories.</p></div>
<div class="card"><h3>Welcome visitors</h3><p>Farm stays, tours and agri-tourism can add income, with the right permits.</p></div>
<div class="card"><h3>Farm smarter</h3><p>Solar pumps, simple sensors, drone mapping and online selling can save labour and reach buyers directly.</p></div>
</div>
<p class="fine">These are possibilities, not promises: none of them guarantees income.</p>

<h2>For parents, Lolo and Lola</h2>
<p>The best inheritance is knowledge passed on while you're here. Bring the young ones to the land, show them the boundaries and the papers, and talk as a family about the future of the land early. A title kept in a box "until I'm gone" helps no one. See <a href="/caring-for-your-land.html">Caring for your land</a>.</p>
""" + next_steps(
"Owning and caring for land can start long before you can buy any: by learning, helping and building skills now.",
["Questions for your elders about family land", "A notebook: what you're learning, what you'd like to grow", "From 18: valid ID, and savings for a small, well-checked lot"],
["Your parents, Lolo, Lola and relatives", "4-H Club or the ATI training center in your region", "Your municipal agriculture office", "DA's Young Farmers Challenge (ages 18 to 30)"],
["What land does our family have, and what's its status?", "What training or youth programs are open in our area?", "Can I start helping on our land this season?"],
'Ask your family about the land this week. Then read <a href="/ways-to-get-land.html">Ways to acquire land</a>.') +
sources("mc49", "ati4h", "famcode", "ra6809", "yfc", "yfc2025", "kaya") + "</div>",
current="youth.html", faq=QA_YOUTH))

# ===================== ABOUT / SOURCES / PRIVACY / 404 =====================
PAGES.append(page("about.html", "About Aking Lupa",
"Who makes Aking Lupa, how facts are checked, and why it's free.",
'<div class="wrap narrow">' + head("About Aking Lupa", "A free educational guide, built from a balikbayan's perspective.") + """
<p>Aking Lupa ("my land") was created by Ram, a balikbayan, to make land ownership in the Philippines easier for other families to understand. It focuses on balikbayans, former natural-born Filipinos, dual citizens and their families, and Filipinos living in the Philippines are welcome too.</p>
<p>It is a separate, complementary site to <a href="https://pauwina.com">Pauwi Na</a>, which helps Filipinos navigate coming home. Aking Lupa covers acquiring, caring for and passing on land.</p>
<h2>How facts are checked</h2>
<ul>
<li>Rules, limits, taxes and procedures are checked against the law or official sources, linked next to the claims they support and listed on each page with the date last checked.</li>
<li>Personal stories are labeled as such, and hypothetical examples are labeled as hypothetical.</li>
<li>Names, ID numbers, title numbers and addresses are left out.</li>
</ul>
<h2>Not legal advice</h2>
<p>Aking Lupa is not written by a lawyer, broker or government office. Laws, fees and procedures change, and every property is different. Before you sign or pay, confirm with the office involved and consult a local lawyer and a licensed geodetic engineer.</p>
</div>""", current=None))

all_src = "".join(("<li><a href=\"%s\" rel=\"noopener\">%s</a></li>" % (e(u), e(t))) if u else "<li>%s</li>" % e(t) for t, u, _ in S.values())
PAGES.append(page("sources.html", "Sources",
"The laws, court decisions and official offices behind Aking Lupa.",
'<div class="wrap narrow">' + head("Sources", "The laws, court decisions and official offices this guide relies on. Each guide also links its sources next to the claims they support.") +
'<ul>%s</ul><p class="checked">Last checked %s.</p></div>' % (all_src, CHECKED), current=None))

PAGES.append(page("privacy.html", "Privacy",
"What Aking Lupa collects (very little) and how.",
'<div class="wrap narrow">' + head("Privacy", "Short version: we don't ask for your personal information.") + """
<h2>Analytics</h2>
<p>We use Google Analytics to count visits and see which pages help people. It uses cookies and collects information such as approximate location, device type and pages visited. It does not give us your name. You can block it with your browser's privacy settings or a content blocker.</p>
<h2>The checklist</h2>
<p>Ticks on the <a href="/checklist.html">checklist</a> are saved only in your own browser (local storage) on that device. They aren't sent to us. "Clear my ticks" deletes them, and so does clearing your browser data.</p>
<h2>Message templates</h2>
<p>Copy buttons only copy text to your own clipboard. Nothing you type is sent anywhere.</p>
<p class="checked">Last updated %s.</p>
</div>""" % CHECKED, current=None))

PAGES.append(page("404.html", "Page not found",
"This page doesn't exist.",
'<div class="wrap narrow">' + head("Page not found", "Wala rito ang hinahanap mo. The page you're looking for isn't here.", crumb=False) +
'<p><a class="btn" href="/">Go to the home page</a></p></div>', current=None))

# ---------- sitemap + robots ----------
today = datetime.date.today().isoformat()
urls = "".join("<url><loc>%s/%s</loc><lastmod>%s</lastmod></url>" % (SITE, "" if p == "index.html" else p, today) for p in PAGES if p != "404.html")
with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">%s</urlset>' % urls)
with open(os.path.join(ROOT, "robots.txt"), "w") as f:
    f.write("User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % SITE)
print("Built %d pages" % len(PAGES))

#!/usr/bin/env python3
"""Build Aking Lupa (akinglupa.com). Run: python3 _source/build.py
Writes the HTML pages to the repo root. Assets live in /assets."""
import os, datetime, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://akinglupa.com"
CHECKED = "4 December 2026"
# Google tag: paste the ID here (G-XXXXXXX or GTM-XXXXXXX). Empty = no analytics.
GA_ID = ""

NAV = [
    ("who-can-own-land.html", "Who can own"),
    ("types-of-land.html", "Types of land"),
    ("ways-to-get-land.html", "Ways to get land"),
    ("buying-safely.html", "Buying safely"),
    ("checklist.html", "Checklist"),
    ("taxes-and-fees.html", "Taxes &amp; fees"),
    ("red-flags.html", "Red flags"),
    ("caring-for-your-land.html", "Caring for land"),
    ("templates.html", "Templates"),
    ("glossary.html", "Glossary"),
    ("bakit-lupa.html", "Bakit Lupa"),
]

# ---------- official sources (title, url) ----------
S = {
    "const": ("1987 Constitution, Article XII (National Economy and Patrimony) — Official Gazette", "https://www.officialgazette.gov.ph/constitutions/1987-constitution/"),
    "bp185": ("Batas Pambansa Blg. 185 (former natural-born Filipinos) — Supreme Court E-Library", "https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/25/14791"),
    "ra9225": ("Republic Act 9225, Citizenship Retention and Re-acquisition Act of 2003 — lawphil", "https://lawphil.net/statutes/repacts/ra2003/ra_9225_2003.html"),
    "cfo": ("Dual Citizenship Primer — Commission on Filipinos Overseas", "https://cms-cdn.e.gov.ph/CFO/pdf/24.%20DUAL-CIT-PRIMER-FINAL.pdf"),
    "dcemb": ("Dual citizenship application — Philippine Embassy, Washington DC", "https://philippineembassy-dc.org/dual-citizenship-application"),
    "ra11573": ("Republic Act 11573 (land titling, free patents) — lawphil", "https://www.lawphil.net/statutes/repacts/ra2021/ra_11573_2021.html"),
    "lmb": ("Land Management Bureau, DENR", "https://lmb.gov.ph"),
    "pd1529": ("Presidential Decree 1529, Property Registration Decree — lawphil", "https://lawphil.net/statutes/presdecs/pd1978/pd_1529_1978.html"),
    "lra": ("Land Registration Authority", "https://lra.gov.ph"),
    "ra4726": ("Republic Act 4726, Condominium Act — lawphil", "https://lawphil.net/statutes/repacts/ra1966/ra_4726_1966.html"),
    "ra7652": ("Republic Act 7652, Investors' Lease Act — lawphil", "https://lawphil.net/statutes/repacts/ra1993/pdf/ra_7652_1993.pdf"),
    "ra12252": ("Republic Act 12252 (2025), amending the Investors' Lease Act — lawphil", "https://lawphil.net/statutes/repacts/ra2025/ra_12252_2025.html"),
    "ca108": ("Commonwealth Act 108, Anti-Dummy Law — Securities and Exchange Commission", "https://appointment.sec.gov.ph/wp-content/uploads/2020/01/Anti-Dummy-Law-Commonwealth-Act-108.pdf"),
    "ra10963": ("Republic Act 10963 (TRAIN law: estate, donor's and capital gains tax) — lawphil", "https://lawphil.net/statutes/repacts/ra2017/ra_10963_2017.html"),
    "bir": ("Bureau of Internal Revenue", "https://www.bir.gov.ph"),
    "ra7160": ("Republic Act 7160, Local Government Code (transfer tax, real property tax) — lawphil", "https://lawphil.net/statutes/repacts/ra1991/ra_7160_1991.html"),
    "pd1067": ("Presidential Decree 1067, Water Code (Article 51 easements) — lawphil", "https://lawphil.net/statutes/presdecs/pd1976/pd_1067_1976.html"),
    "ra6657": ("Republic Act 6657, Comprehensive Agrarian Reform Law — lawphil", "https://lawphil.net/statutes/repacts/ra1988/ra_6657_1988.html"),
    "dar": ("Department of Agrarian Reform", "https://www.dar.gov.ph"),
    "ra8371": ("Republic Act 8371, Indigenous Peoples' Rights Act — lawphil", "https://lawphil.net/statutes/repacts/ra1997/ra_8371_1997.html"),
}

def e(s):
    return html.escape(s, quote=True)

def sources(*keys):
    items = "".join('<li><a href="%s" rel="noopener">%s</a></li>' % (e(S[k][1]), e(S[k][0])) for k in keys)
    return ('<aside class="sources" aria-labelledby="src-h"><h2 id="src-h">Sources</h2><ul>%s</ul>'
            '<p class="checked">Last checked %s. Laws and fees change: confirm with the office before you pay or sign.</p></aside>') % (items, CHECKED)

def fig(img, alt, cls="ill"):
    return ('<figure class="%s"><img src="/assets/img/%s" alt="%s" width="640" height="360" loading="lazy">'
            '<figcaption>Illustration</figcaption></figure>') % (cls, img, e(alt))

def case(label, body):
    return ('<div class="case"><span class="label">Case example · %s</span>%s'
            '<p class="fine">One family\'s experience, not a rule. Names and private details left out.</p></div>') % (label, body)

def analytics():
    if not GA_ID:
        return ""
    if GA_ID.startswith("GTM-"):
        return ("<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});"
                "var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;"
                "j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})"
                "(window,document,'script','dataLayer','%s');</script>" % GA_ID)
    return ('<script async src="https://www.googletagmanager.com/gtag/js?id=%s"></script>'
            "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
            "gtag('js',new Date());gtag('config','%s');</script>" % (GA_ID, GA_ID))

def page(fname, title, desc, body, current=None):
    pills = "".join('<a href="/%s"%s>%s</a>' % (h if h != "index.html" else "", ' aria-current="page"' if h == current else "", t) for h, t in NAV)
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
<meta name="theme-color" content="#3F6B3A">
<link rel="icon" href="/assets/img/logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bitter:wght@700;800&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">
{ga}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="head-row">
    <a class="brand" href="/"><img src="/assets/img/logo.svg" alt="" width="38" height="38"><span>Aking Lupa</span></a>
  </div>
  <nav class="pills" aria-label="Sections">{pills}</nav>
</header>
<main id="main">
{body}
</main>
<footer class="site-foot">
  <div class="wrap">
    <div>
      <p class="fname">Aking Lupa</p>
      <p style="margin:0;max-width:520px">Gabay sa pagkakaroon at pangangalaga ng sariling lupa. A free guide, <strong>not legal advice</strong>. For your own case, talk to a local lawyer and a licensed geodetic engineer.</p>
    </div>
    <nav aria-label="Site">
      <a href="/about.html">About</a><a href="/sources.html">Sources</a><a href="/privacy.html">Privacy</a><a href="/glossary.html">Glossary</a>
    </nav>
  </div>
</footer>
<script src="/assets/app.js" defer></script>
</body>
</html>
""".format(title=e(full_title), desc=e(desc), url=url, ga=analytics(), pills=pills, body=body)
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8") as f:
        f.write(doc)
    return fname

def head(title, lead, crumb=True):
    c = '<p class="crumbs"><a href="/">Home</a> › %s</p>' % title if crumb else ""
    return '<div class="page-head">%s<h1>%s</h1><p class="lead">%s</p></div>' % (c, title, lead)

PAGES = []

# ===================== HOME =====================
PAGES.append(page("index.html", "Aking Lupa — owning land in the Philippines, in plain words",
"A free, plain-language guide to getting land in the Philippines and keeping it safe: who can own, how to check a title, taxes, and red flags.",
"""<div class="wrap">
<section class="hero">
  <div>
    <p class="tagline">Gabay sa pagkakaroon at pangangalaga ng sariling lupa</p>
    <h1>Owning land here, explained in plain words</h1>
    <p class="lead">A free guide for balikbayans, former Filipinos and families back home: who can own land, how to check the papers, and how to keep it safe.</p>
    <div class="btn-row"><a class="btn" href="#who">Start: who are you?</a><a class="btn ghost" href="/checklist.html">Open the 13-paper checklist</a></div>
  </div>
  <figure class="ill"><img src="/assets/img/bayanihan.svg" alt="Neighbours carrying a nipa house together on bamboo poles (bayanihan)" width="640" height="400"><figcaption>Illustration</figcaption></figure>
</section>

<section id="who">
  <h2>Sino ka? Who are you?</h2>
  <p>The rules depend on your citizenship. Pick the one that fits.</p>
  <div class="grid">
    <a class="card feature" href="/who-can-own-land.html#former"><span class="tag">Most asked</span><strong>I was born Filipino, now a foreign citizen</strong><p>Up to 1,000 m² of urban land or 1 hectare of rural land for your home, or get full rights back as a dual citizen.</p></a>
    <a class="card" href="/who-can-own-land.html#filipino"><strong>I'm a Filipino citizen (or dual citizen)</strong><p>You can own land. The real work is checking the title and finishing the transfer.</p></a>
    <a class="card" href="/who-can-own-land.html#foreign"><strong>I'm a foreigner married to a Filipino</strong><p>You can't own land, but there are safe options: a condo, a lease, or land in your spouse's name.</p></a>
  </div>
</section>

<section>
  <h2>Three ways to get land</h2>
  <div class="grid">
    <a class="card" href="/ways-to-get-land.html#inherit"><span class="num">1</span><strong>Inheritance</strong><p>Often the fastest path. Ask your Lolo and Lola about family lots before they're forgotten.</p></a>
    <a class="card" href="/ways-to-get-land.html#buy"><span class="num">2</span><strong>Buying from a private owner</strong><p>Check the title at the Registry of Deeds before any money changes hands.</p></a>
    <a class="card" href="/ways-to-get-land.html#patent"><span class="num">3</span><strong>Free patent on public land</strong><p>For natural-born Filipinos who have occupied and farmed public A&amp;D land for 20 years or more.</p></a>
  </div>
</section>

<section class="band">
  <p class="kicker">The checklist</p>
  <h2>13 papers to check before you pay</h2>
  <p>From the title to the barangay certificate. Tick them off as you collect them. Your progress stays on your own phone.</p>
  <a class="btn" href="/checklist.html">Open the checklist</a>
</section>

<section>
  <h2>Mag-ingat: red flags</h2>
  <div class="warn"><p><strong>"Wala pang titulo, pero may tax dec."</strong> A tax declaration is not a title. Find out why there is no title before you go further.</p></div>
  <div class="warn"><p><strong>One sibling selling the family lot.</strong> Every heir has to sign, or give that sibling a Special Power of Attorney.</p></div>
  <div class="warn"><p><strong>People already living on the land.</strong> Ask the barangay who they are before you buy.</p></div>
  <p><a href="/red-flags.html">See all red flags →</a></p>
</section>

""" + case("Palawan", "<p>A seller showed a faded photocopy of a title for 12 hectares. The certified copy from the Registry of Deeds showed an old family estate with heirs spread over three provinces. Nothing could be signed until every heir was found and agreed.</p>") + """

<section>
  <h2>Where to start</h2>
  <div class="grid">
    <a class="card" href="/types-of-land.html"><strong>What am I actually buying?</strong><p>Titles, tax declarations, A&amp;D land, beachfront rules.</p></a>
    <a class="card" href="/buying-safely.html"><strong>Buying, step by step</strong><p>From the first look to the new title in your name.</p></a>
    <a class="card" href="/taxes-and-fees.html"><strong>Taxes and fees</strong><p>Who pays what, and the deadlines that matter.</p></a>
    <a class="card" href="/templates.html"><strong>Ready-to-send messages</strong><p>For sellers, the barangay, relatives and surveyors.</p></a>
  </div>
</section>
</div>""", current=None))

# ===================== WHO CAN OWN =====================
PAGES.append(page("who-can-own-land.html", "Who can own land in the Philippines?",
"Land ownership rules for Filipinos, former Filipinos (BP 185), dual citizens (RA 9225) and foreign spouses, in plain words with official sources.",
'<div class="wrap narrow">' + head("Who can own land in the Philippines?",
"Only Filipino citizens (and companies at least 60% Filipino-owned) can own land outright. Former Filipinos get a limited exception, and dual citizens get the full right back.") + """
<nav class="btn-row" aria-label="On this page" style="margin:6px 0 10px"><a class="btn small ghost" href="#former">Former Filipinos</a><a class="btn small ghost" href="#dual">Dual citizens</a><a class="btn small ghost" href="#filipino">Filipino citizens</a><a class="btn small ghost" href="#foreign">Foreign spouses</a></nav>

<section id="former">
<h2>If you were born Filipino and are now a foreign citizen</h2>
<p>You can still buy private land, within limits. For a home, the limits come from Batas Pambansa 185 (BP 185). For business use, a higher limit applies under the Foreign Investments Act.</p>
<div class="table-box"><table>
<thead><tr><th>What the land is for</th><th>Urban land</th><th>Rural land</th></tr></thead>
<tbody>
<tr><td><strong>Your home</strong> (BP 185)</td><td>up to 1,000 m²</td><td>up to 1 hectare</td></tr>
<tr><td><strong>Business</strong></td><td>up to 5,000 m²</td><td>up to 3 hectares</td></tr>
</tbody></table></div>
<ul>
<li><strong>Urban or rural, not both.</strong> Once you buy urban land you can't also buy rural land, and the other way around.</li>
<li><strong>Up to two lots</strong> in different cities or towns, as long as the total stays under the limit.</li>
<li><strong>Married couples:</strong> if both of you are former Filipinos, your combined land still has to fit one limit.</li>
<li>You'll be asked to prove you were <strong>natural-born</strong>: usually your Philippine birth certificate and your old Philippine passport.</li>
</ul>
<div class="good"><span class="label">Good to know</span><p>Inheriting is different. Anyone, even a foreigner, can receive land as a legal heir. The limits above are for buying.</p></div>
</section>

<section id="dual">
<h2>Want no limits? Become a dual citizen</h2>
<p>Under Republic Act 9225, a natural-born Filipino who became a citizen of another country can take back Philippine citizenship without giving up the other one. You then own land like any Filipino, with no size limit from BP 185.</p>
<ol class="steps">
<li><strong>Apply</strong><p>If you're abroad, apply at the Philippine embassy or consulate that covers where you live. If you're already here, apply at the Bureau of Immigration.</p></li>
<li><strong>Bring proof you were born Filipino</strong><p>Usually your PSA birth certificate, your old Philippine passport, and your foreign naturalization certificate. Each post lists its own exact requirements and fee.</p></li>
<li><strong>Take the Oath of Allegiance</strong><p>You don't have to renounce your other citizenship.</p></li>
<li><strong>Keep your papers safe</strong><p>You'll get an Order of Approval, your Oath, and an Identification Certificate from the Bureau of Immigration. Sellers, banks and the Registry of Deeds will ask for them.</p></li>
</ol>
<p>Children under 18 can usually be included in your application.</p>
</section>

<section id="filipino">
<h2>If you're a Filipino citizen (or a dual citizen)</h2>
<p>You can own land with no BP 185 limit. You can buy private land, inherit it, or, if you qualify, apply for a free patent on public land. The legal age to sign contracts and own land in your own name is <strong>18</strong>.</p>
<p>Special land has its own rules: land reform (CARP) awards, ancestral domains, and land that isn't yet classified as alienable and disposable. See <a href="/types-of-land.html">Types of land</a>.</p>
</section>

<section id="foreign">
<h2>Foreign spouses and families</h2>
<p>A foreigner can't own land in the Philippines, except by inheritance. These are the safe options:</p>
<div class="grid">
<div class="card"><strong>A condominium unit</strong><p>Allowed, as long as foreign owners hold no more than 40% of the condominium project.</p></div>
<div class="card"><strong>A lease</strong><p>Generally up to 25 years, renewable for another 25. Registered foreign investors can lease longer: up to 99 years since RA 12252 (2025). You can own a house you build on leased land.</p></div>
<div class="card"><strong>Land in your Filipino spouse's name</strong><p>It is legally theirs. If the marriage ends, the foreign spouse generally can't claim the land or get the money back.</p></div>
</div>
<div class="warn"><span class="label">Don't use a "dummy"</span><p>Putting land in a Filipino's name (or a company's) while you secretly own or control it breaks the Anti-Dummy Law. The deal can be void, and the people involved can be charged.</p></div>
</section>
""" + sources("const", "bp185", "ra9225", "cfo", "dcemb", "ra4726", "ra7652", "ra12252", "ca108") + "</div>",
current="who-can-own-land.html"))

# ===================== TYPES OF LAND =====================
PAGES.append(page("types-of-land.html", "Types of land and papers",
"Title or tax declaration? A&D or forest land? Land reform awards, ancestral domains and beachfront easements explained.",
'<div class="wrap narrow">' + head("What am I actually buying?",
"In the Philippines, land is a stack of papers as much as it is soil. The papers tell you how safe your ownership will be.") +
fig("farm.svg", "Rice fields with coconut trees and a carabao", "ill inline") + """
<h2>Titled land: the safest kind</h2>
<p>A <strong>title</strong> is registered with the Registry of Deeds under the Torrens system. It comes in two kinds:</p>
<ul>
<li><strong>Original Certificate of Title (OCT):</strong> the first title ever issued for that land.</li>
<li><strong>Transfer Certificate of Title (TCT):</strong> issued every time titled land changes hands.</li>
</ul>
<p>Titled land is the strongest form of ownership. One big reason: <strong>nobody can take titled land from you just by living on it for years</strong>. The law says title to registered land can't be acquired by prescription or adverse possession.</p>

<h2>Tax declaration land: possession, not ownership</h2>
<p>A <strong>tax declaration</strong> ("tax dec") comes from the city or provincial Assessor. It exists so the local government can collect real property tax (amilyar). It shows that someone has been declaring and paying for the land. <strong>It is not a title.</strong></p>
<p>Much rural land is held this way. It can still be valuable, because years of possession and paid taxes can be the basis for a title later. But two families can hold tax decs over the same piece of land, so you need much more checking. See the <a href="/checklist.html">checklist</a>.</p>

<h2>Public land: A&amp;D or forest?</h2>
<p>Land that has never been titled belongs to the State until it's given out. Only land classified <strong>alienable and disposable (A&amp;D)</strong> can become private. Forest land, timberland, mangroves and national parks can't be owned, no matter how long someone has lived there.</p>
<p>Ask the <strong>CENRO</strong> (the local Community Environment and Natural Resources Office) for a <strong>certification of land classification</strong> for the exact lot number. If anyone offers to "sell" you land inside a forest or protected area, walk away.</p>

<h2>Land reform awards (CLOA and EP)</h2>
<p>Land given to farmers under agrarian reform comes with a Certificate of Land Ownership Award (CLOA) or an Emancipation Patent (EP). For <strong>10 years</strong> after the award, it can only pass to heirs, the government, the Land Bank or other qualified beneficiaries. After that, sales still have conditions. Always check with the <strong>Department of Agrarian Reform (DAR)</strong> before buying.</p>

<h2>Ancestral domains</h2>
<p>Lands of indigenous cultural communities are protected by the Indigenous Peoples' Rights Act. Ancestral domain land belongs to the community, and generally can't be sold to outsiders. Check with the National Commission on Indigenous Peoples (NCIP) if the area might be covered.</p>

<h2>Beachfront, riverside and lakeside lots</h2>
""" + fig("beach.svg", "A small house on a beachfront lot with a marker flag on the sand", "ill inline") + """
<p>Along seas, rivers, streams and lakes, a strip of land is reserved for public use under the Water Code (Article 51). You can't build on it or fence it off:</p>
<div class="table-box"><table>
<thead><tr><th>Area</th><th>Strip measured from the water's edge</th></tr></thead>
<tbody><tr><td>Urban</td><td>3 meters</td></tr><tr><td>Agricultural</td><td>20 meters</td></tr><tr><td>Forest</td><td>40 meters</td></tr></tbody>
</table></div>
<p>So on a beachfront lot, your buildable area is smaller than the lot. Ask the town's planning office how your area is classified.</p>
""" + sources("pd1529", "lra", "lmb", "ra6657", "dar", "ra8371", "pd1067") + "</div>",
current="types-of-land.html"))

# ===================== WAYS TO GET LAND =====================
PAGES.append(page("ways-to-get-land.html", "Three ways to get land",
"Inheriting family land, buying private land, or applying for a free patent on public land: how each works and what it costs.",
'<div class="wrap narrow">' + head("Three ways to get land",
"Most families get land in one of three ways. Each has its own papers, taxes and traps.") + """
<nav class="btn-row" aria-label="On this page" style="margin:6px 0 10px"><a class="btn small ghost" href="#inherit">Inheritance</a><a class="btn small ghost" href="#buy">Buying</a><a class="btn small ghost" href="#patent">Free patent</a></nav>

<section id="inherit">
<h2>1. Inheritance: the forgotten acres</h2>
<p>Many families have lots in the province that nobody has looked after for years. Relatives abroad or in the city often don't want the paperwork. Often the one person who shows interest ends up caring for the land.</p>
<p><strong>Start by asking.</strong> Talk to your parents, Lolo, Lola, titos and titas. Ask what land the family has, where the papers are, and who has been paying the amilyar.</p>
<h3>How inherited land moves to the heirs</h3>
<ol class="steps">
<li><strong>Gather the papers</strong><p>Death certificate, the title or tax dec, proof of who the heirs are (birth and marriage certificates).</p></li>
<li><strong>Settle the estate</strong><p>If there's no will and no unpaid debts, and the heirs agree, they can sign an <strong>Extrajudicial Settlement</strong> before a notary. It must be published in a newspaper once a week for three weeks. If heirs disagree, it goes to court.</p></li>
<li><strong>Pay the estate tax</strong><p>For deaths from 2018, estate tax is a flat <strong>6% of the net estate</strong>. The return is due within one year of the death.</p></li>
<li><strong>Transfer the title</strong><p>Take the BIR's Certificate Authorizing Registration (CAR) to the Registry of Deeds for new titles, then update the tax declaration at the Assessor.</p></li>
</ol>
<div class="note"><p>If some heirs want to give up their share, a lawyer can advise how to do it. A waiver in favor of one specific heir can be taxed like a donation.</p></div>
""" + case("Aklan", "<p>A grandmother owned a large tract in Aklan. Decades later a cemented highway was built right through it. By then the family had moved to Manila and then the United States, nobody was following up, and the land was sold off. The lesson the family took: find out what land your elders have while they can still tell you.</p>") + """
</section>

<section id="buy">
<h2>2. Buying from a private owner</h2>
""" + fig("creator.svg", "Two young people filming their vegetable farm with a phone on a tripod", "ill inline") + """
<p>This is the most common path, and the one with the most traps. The short version:</p>
<ol>
<li>Ask for the papers before you talk price.</li>
<li>Get a certified true copy of the title from the Registry of Deeds yourself.</li>
<li>Visit the barangay and walk the land with a geodetic engineer.</li>
<li>Sign a notarized Deed of Absolute Sale only after full payment.</li>
<li>Pay the taxes on time, get the CAR, and register the new title in your name.</li>
</ol>
<p><a class="btn" href="/buying-safely.html">Buying safely, step by step</a></p>
</section>

<section id="patent">
<h2>3. Free patent on public land</h2>
<p>The State still gives out public land through <strong>free patents</strong>, but it's not "free land for anyone." The rules under RA 11573 (2021):</p>
<ul>
<li><strong>Agricultural free patent:</strong> for a <strong>natural-born Filipino</strong> who doesn't already own more than 12 hectares, and who has <strong>continuously occupied and farmed</strong> the A&amp;D land for <strong>at least 20 years</strong> (personally or through the people they got it from). Up to <strong>12 hectares</strong>.</li>
<li><strong>Residential free patent:</strong> for residential land, with at least 10 years of occupation and smaller area limits.</li>
</ul>
<p>You apply at the CENRO (or PENRO). You'll need an approved survey, proof of possession (tax declarations, tax receipts, affidavits of neighbours), and the land must be certified A&amp;D. CENRO is supposed to process the application within 120 days.</p>
<div class="warn"><span class="label">Not for newcomers</span><p>You can't move onto empty public land today and apply for a patent next year. The 20 years of occupation and farming is the heart of the claim.</p></div>
</section>
""" + sources("ra10963", "bir", "ra11573", "lmb") + "</div>",
current="ways-to-get-land.html"))

# ===================== BUYING SAFELY =====================
PAGES.append(page("buying-safely.html", "Buying land safely, step by step",
"How to buy private land in the Philippines without getting scammed: papers to demand, the Registry of Deeds check, barangay visit, deed of sale, taxes and the new title.",
'<div class="wrap narrow">' + head("Buying land safely, step by step",
"Look at the papers before you look at the view. Here is the order to do things in, from first visit to a title in your name.") +
fig("papers.svg", "A land title with a seal next to a survey map with corner markers", "ill inline") + """
<ol class="steps">
<li><strong>Ask for the papers first</strong><p>Before talking price, ask the seller for a copy of the <strong>title</strong> (or tax dec), the <strong>latest tax declaration</strong>, the <strong>real property tax clearance</strong>, and <strong>valid IDs</strong>. The name on the ID must match the name on the title.</p></li>
<li><strong>Check the title at the Registry of Deeds yourself</strong><p>Request a <strong>certified true copy</strong> of the title at the Registry of Deeds (Land Registration Authority) for that province or city. Compare it with the seller's copy. Read the back pages (the <strong>memorandum of encumbrances</strong>): look for mortgages, court cases (<em>lis pendens</em>), adverse claims, and anything that doesn't match.</p></li>
<li><strong>Confirm the land is what the paper says</strong><p>Hire a licensed <strong>geodetic engineer</strong> to find the corner markers (muhon) and check the boundaries against the technical description and the official survey. Ask CENRO to confirm the land is A&amp;D if there's any doubt.</p></li>
<li><strong>Visit the barangay</strong><p>Ask the barangay captain: Does this seller really control the land? Any boundary disputes? Anyone living or farming on it? A tenant or occupant can tie up the land for years.</p></li>
<li><strong>Check who has the right to sell</strong><p>If the owner has died, every heir must sign, or must have given one person a notarized <strong>Special Power of Attorney (SPA)</strong>. If the seller is abroad, the SPA must be notarized there and authenticated (apostilled). Married sellers usually need the spouse's signature too.</p></li>
<li><strong>Get a local lawyer to do the contract</strong><p>Use a <strong>Contract to Sell</strong> if you pay in installments: ownership stays with the seller until you finish paying. Sign the <strong>Deed of Absolute Sale</strong> when paid in full. It must be <strong>notarized</strong> to be registered.</p></li>
<li><strong>Pay the taxes on time</strong><p>Capital gains tax (6%) is due within <strong>30 days</strong> of the sale, and documentary stamp tax (1.5%) is also paid to the BIR. Then the BIR issues the <strong>Certificate Authorizing Registration (CAR)</strong>. Pay the local <strong>transfer tax</strong> at the provincial or city treasurer. See <a href="/taxes-and-fees.html">Taxes and fees</a>.</p></li>
<li><strong>Register and update</strong><p>Bring the deed, the CAR, the owner's copy of the old title, tax clearances and receipts to the Registry of Deeds. They cancel the old title and issue a new <strong>TCT in your name</strong>. Then go to the Assessor for a new tax declaration in your name.</p></li>
</ol>

<div class="good"><span class="label">Tip: control the tax payment</span><p>Many buyers hold back the capital gains tax from the price and pay it to the BIR themselves, as agreed in the deed. If a seller takes the money and misses the deadline, penalties pile up and the CAR is delayed, and your title is stuck.</p></div>

<div class="warn"><span class="label">If the title has a bank mortgage</span><p>Don't pay the seller in full. A lawyer can arrange for part of the price to go straight to the bank to clear the loan, so the bank releases the owner's copy of the title and a cancellation of mortgage.</p></div>

<h2>Your team</h2>
<ul>
<li><strong>A local lawyer</strong> who knows that province's Registry of Deeds and Assessor. Ask for the fee in writing.</li>
<li><strong>A licensed geodetic engineer</strong> for the survey and boundaries.</li>
<li><strong>A notary public</strong> for the deed and any SPA (often the lawyer).</li>
</ul>
""" + case("Palawan", "<p>Before negotiating, the family took the seller's photocopy to the Registry of Deeds and gave the technical description to their geodetic engineer. Within two days they learned the land was part of an old estate with heirs in three provinces. A lawyer helped the heirs sign one SPA, the engineer found the old corner markers in overgrown land, back taxes were paid from the price, and a new title was issued.</p>") +
'<p><a class="btn" href="/checklist.html">Open the 13-paper checklist</a></p>' +
sources("pd1529", "lra", "bir", "ra7160", "lmb") + "</div>",
current="buying-safely.html"))

# ===================== CHECKLIST =====================
CHECK = [
 ("Layer 1 · What the State says", [
  ("c1", "Owner's copy of the title (OCT or TCT)", "On LRA security paper. The registered owner is the person you're dealing with."),
  ("c2", "Certified true copy from the Registry of Deeds", "Get it yourself. It must match the seller's copy."),
  ("c3", "Back pages: memorandum of encumbrances", "Mortgages, lis pendens (court cases), adverse claims, liens."),
  ("c6", "Approved survey plan and cadastral map", "Shows where the lot sits on the official map."),
  ("c8", "CENRO certification of land classification", "Proof the land is alienable and disposable, not forest. Most important for untitled land."),
 ]),
 ("Layer 2 · Taxes and the local records", [
  ("c4", "Latest tax declaration", "From the Assessor. Check the owner, area and classification (agricultural, residential, commercial)."),
  ("c5", "Real property tax clearance", "From the Treasurer. The amilyar must be paid up to this year."),
  ("c7", "Technical description from a geodetic engineer", "Bearings and distances of the boundaries, matched to the corner markers on the ground."),
  ("c9", "BIR Certificate Authorizing Registration (CAR)", "After the sale. Proof the transfer taxes are paid; the Registry of Deeds needs it."),
 ]),
 ("Layer 3 · The people", [
  ("c10", "Notarized Deed of Absolute Sale", "Correct names, lot, area and price. Signed by all owners (and spouses)."),
  ("c11", "Special Power of Attorney, if someone signs for others", "From every heir or owner who isn't signing personally. Apostilled if signed abroad."),
  ("c12", "Barangay certification", "No boundary disputes and no occupants. Ask DAR's municipal office if there could be farm tenants."),
  ("c13", "Valid IDs of all signers, and a vicinity map", "IDs that match the title; a sketch of how to reach the land."),
 ]),
]
items = ""
for layer, rows in CHECK:
    items += '<h2 class="layer">%s</h2><ul class="checklist">' % layer
    for cid, t, d in rows:
        items += '<li><label for="%s"><input type="checkbox" id="%s"><span><strong>%s</strong><small>%s</small></span></label></li>' % (cid, cid, t, d)
    items += "</ul>"
PAGES.append(page("checklist.html", "The 13-paper checklist",
"Thirteen documents to check before buying land in the Philippines. Tick them off as you go; your progress stays on your device.",
'<div class="wrap narrow">' + head("13 papers to check before you pay",
"Think of these as the parts of the land, like the parts of a car. If one is missing or doesn't match, stop and find out why.") + """
<div class="note" style="margin-top:0">
<p data-count style="margin:0;font-weight:700">0 of 13 done</p>
<div class="progress" aria-hidden="true"><span data-progress></span></div>
<p style="margin:6px 0 0;font-size:14px">Saved on this device only. Nothing is sent anywhere.</p>
</div>
""" + '<div data-checklist>' + items + '</div>' + """
<div class="btn-row" style="margin-top:20px"><button class="btn ghost small" type="button" data-print>Print this list</button><button class="btn ghost small" type="button" data-reset>Clear my ticks</button></div>
<p style="margin-top:18px">For untitled (tax declaration) land, items 1–3 won't exist. Items 6, 7 and 8 become even more important.</p>
""" + sources("pd1529", "lra", "lmb", "bir") + "</div>",
current="checklist.html"))

# ===================== TAXES =====================
PAGES.append(page("taxes-and-fees.html", "Taxes and fees when land changes hands",
"Capital gains tax, documentary stamp tax, local transfer tax, registration fees, estate tax and real property tax in the Philippines.",
'<div class="wrap narrow">' + head("Taxes and fees",
"Who pays what when land is sold or inherited, and the deadlines that cause the most trouble.") + """
<h2>When land is sold</h2>
<p>Most taxes are based on the <strong>highest</strong> of three values: the price in the deed, the BIR zonal value, and the fair market value on the tax declaration.</p>
<div class="table-box"><table>
<thead><tr><th>Tax or fee</th><th>Rate</th><th>Paid to</th><th>Usually paid by</th><th>When</th></tr></thead>
<tbody>
<tr><td>Capital gains tax</td><td>6%</td><td>BIR</td><td>Seller</td><td>Within 30 days of the sale</td></tr>
<tr><td>Documentary stamp tax</td><td>1.5%</td><td>BIR</td><td>Buyer (by custom)</td><td>Usually by the 5th day of the month after the deed is notarized</td></tr>
<tr><td>Local transfer tax</td><td>Up to 0.5% (provinces); up to 0.75% (Metro Manila cities)</td><td>Provincial or city treasurer</td><td>Buyer (by custom)</td><td>Set by local ordinance</td></tr>
<tr><td>Registration fees</td><td>Based on value (LRA schedule)</td><td>Registry of Deeds</td><td>Buyer (by custom)</td><td>When you register</td></tr>
</tbody></table></div>
<p>"Usually paid by" is custom, not law. The deed of sale can say otherwise, so agree on it in writing.</p>

<h3>Example</h3>
<p>Price in the deed ₱800,000. Zonal value ₱1,000,000. Tax dec value ₱600,000. The highest is <strong>₱1,000,000</strong>, so:</p>
<ul>
<li>Capital gains tax: 6% × ₱1,000,000 = <strong>₱60,000</strong></li>
<li>Documentary stamp tax: 1.5% × ₱1,000,000 = <strong>₱15,000</strong></li>
<li>Transfer tax at 0.5% (outside Metro Manila): <strong>₱5,000</strong></li>
</ul>
<p>Plus registration fees and the lawyer's and notary's fees.</p>

<div class="warn"><span class="label">Late payment is expensive</span><p>Late BIR payments add surcharges and interest, and the BIR won't issue the CAR until everything is paid. Without the CAR, the Registry of Deeds won't transfer the title.</p></div>

<h2>When land is inherited</h2>
<p>Estate tax is a flat <strong>6% of the net estate</strong> (for deaths from 1 January 2018). The return is due within <strong>one year</strong> of the death. Transfer tax and registration fees still apply when the title moves to the heirs.</p>

<h2>Every year: real property tax (amilyar)</h2>
<p>Paid to the city or municipal treasurer, based on the assessed value in the tax declaration. The rate is set by the local government, within limits in the Local Government Code. Many treasurers give a discount for paying early. Unpaid amilyar earns interest, and after long delinquency the local government can auction the property.</p>
""" + sources("bir", "ra10963", "ra7160", "lra") + "</div>",
current="taxes-and-fees.html"))

# ===================== RED FLAGS =====================
FLAGS = [
 ("\"Wala pang titulo, pero may tax dec.\"", "A tax declaration is not a title. Ask why there's no title, check the land classification with CENRO, and expect more checking."),
 ("The seller only has a photocopy", "Get a certified true copy from the Registry of Deeds yourself. Photocopies can be edited."),
 ("The name on the title isn't the seller's", "Ask how they got the right to sell: an SPA, a settled estate, a deed of sale they never registered?"),
 ("One sibling selling the family lot", "Every heir must sign or give an SPA. One unhappy cousin can challenge the sale later."),
 ("Pressure to pay a big deposit today", "A good lot will still be there after a week of checking. Pay nothing big before the Registry of Deeds check."),
 ("People are living or farming on the land", "Ask the barangay who they are. Removing occupants can take years in court."),
 ("Land near the sea, a river or in the hills", "Check the 3/20/40-meter easements and whether the area is forest or protected land."),
 ("\"It's CARP land, but you can buy it\"", "Land reform awards have strict limits on who can buy and when. Check with DAR first."),
 ("A deal that needs a \"dummy\"", "Putting land in a Filipino's name for a foreigner who really controls it is illegal, and the deal can be voided."),
 ("The boundaries are \"more or less\"", "Hire a geodetic engineer. Find the corner markers before you pay."),
 ("Back taxes are unpaid", "Unpaid amilyar stays with the land. Have it paid from the price before transfer."),
 ("Someone offers to \"fix\" papers fast", "Fixers and fake titles go together. Deal only with the offices themselves."),
]
PAGES.append(page("red-flags.html", "Red flags and scams",
"Warning signs when buying land in the Philippines: tax dec only, photocopied titles, missing heirs, occupants, CARP land, dummies and fixers.",
'<div class="wrap narrow">' + head("Mag-ingat: red flags",
"None of these means \"never buy.\" Each means \"stop and check before you pay.\"") +
"".join('<div class="warn"><p><strong>%s</strong><br>%s</p></div>' % (t, d) for t, d in FLAGS) +
'<p><a class="btn" href="/checklist.html">Use the checklist</a></p>' +
sources("pd1529", "pd1067", "ra6657", "ca108") + "</div>",
current="red-flags.html"))

# ===================== CARING =====================
PAGES.append(page("caring-for-your-land.html", "Caring for your land",
"Keeping land safe once it's yours: paying amilyar, marking boundaries, caretaker agreements, and planning how it passes to the next generation.",
'<div class="wrap narrow">' + head("Pangangalaga: caring for your land",
"Getting the title is the start. These habits keep the land safe and in the family.") +
fig("compound.svg", "A family compound with three houses around a shared yard and a fence", "ill inline") + """
<h2>Keep the papers and the taxes clean</h2>
<ul>
<li>Pay the <strong>amilyar</strong> every year and keep the receipts.</li>
<li>Make sure the <strong>tax declaration is in your name</strong>, not the previous owner's.</li>
<li>Keep the owner's copy of the title somewhere safe and fireproof, plus a scanned copy. Know who in the family can find it.</li>
</ul>

<h2>Mark and watch your boundaries</h2>
<ul>
<li>Keep the corner markers (muhon) visible. Ask your geodetic engineer to replace missing ones.</li>
<li>A fence and a simple sign with your name help neighbours know where the land ends.</li>
<li>Visit, or have someone you trust visit, regularly.</li>
</ul>

<h2>Caretakers and people on your land</h2>
<p>If someone lives on your land to watch it or farm it, put the arrangement <strong>in writing</strong>: they are there with your permission, as a caretaker or worker, and must leave when the arrangement ends. An informal arrangement is what turns into a long court case. Have a lawyer prepare the agreement, and talk to DAR if they will farm the land, since farm tenants have special rights.</p>
<div class="good"><span class="label">Good to know</span><p>Nobody can take titled land just by living on it for years. But removing an occupant still takes time and money, so prevention is cheaper.</p></div>

<h2>Plan how the land passes on</h2>
<p>A title kept in a box "until I'm gone" often becomes years of family disagreement. While the elders are well, talk as a family about who gets what. A lawyer can explain the options: a will, a donation now (donor's tax is 6%), or settling the estate quickly when the time comes.</p>
""" + sources("pd1529", "ra7160", "ra10963", "ra6657", "dar") + "</div>",
current="caring-for-your-land.html"))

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

I'm planning to buy a lot in [BARANGAY, TOWN, PROVINCE], Lot [LOT NO.], about [AREA] sq m, covered by [TCT/OCT NO. or TAX DEC NO.].

Could you give me a quote to:
1. Find and check the corner markers (muhon) against the technical description
2. Check for overlaps with neighbouring lots on the cadastral map
3. Prepare a sketch or relocation survey

When would you be available to visit the site? Thank you.
[YOUR NAME], [PHONE]"""),
 ("t5", "Points for a caretaker agreement (give to your lawyer)",
"""Caretaker agreement: points to include
- Names of the owner and the caretaker
- The land: lot number, title or tax dec number, location
- The caretaker stays with the owner's permission, as caretaker/worker only
- The caretaker has no claim of ownership, tenancy or possession over the land
- Pay or benefits, and what work is expected
- No subletting, no new structures without written permission
- Either side can end the agreement with [NUMBER] days' notice
- The caretaker leaves within [NUMBER] days after it ends
- Signed by both, with two witnesses, and notarized
- Renewed every year"""),
]
tpl_html = ""
for tid, title, body in TPL:
    tpl_html += ('<div class="tpl"><h2 style="margin-top:0;font-size:20px">%s</h2><pre id="%s">%s</pre>'
                 '<button class="btn small copy-btn" type="button" data-copy="#%s">Copy</button></div>') % (title, tid, e(body), tid)
PAGES.append(page("templates.html", "Ready-to-send messages",
"Copy-ready messages in Tagalog and English for land sellers, barangay captains, relatives and geodetic engineers.",
'<div class="wrap narrow">' + head("Ready-to-send messages",
"Copy, fill in the [BRACKETS], and send. Never post IDs, title numbers or addresses in public groups.") + tpl_html + "</div>",
current="templates.html"))

# ===================== GLOSSARY =====================
GL = [
 ("A&D (Alienable and Disposable)", "Public land that the State has classified as open to private ownership. Only A&D land can be titled."),
 ("Amilyar", "Annual real property tax paid to the city or municipal treasurer."),
 ("Adverse claim", "A note on the back of a title saying someone else claims a right to the land."),
 ("Apostille", "The certificate that makes a document signed abroad (like an SPA) valid here."),
 ("Assessor", "The local office that issues tax declarations and sets the assessed value."),
 ("BIR", "Bureau of Internal Revenue. Collects capital gains, documentary stamp, estate and donor's taxes."),
 ("BP 185", "Batas Pambansa 185. Lets former natural-born Filipinos buy land for a home: up to 1,000 m² urban or 1 hectare rural."),
 ("CAR", "Certificate Authorizing Registration. Issued by the BIR once transfer taxes are paid. Needed to transfer the title."),
 ("Cadastral map", "The official map of all numbered lots in a town or city."),
 ("CENRO / PENRO", "Community / Provincial Environment and Natural Resources Office of the DENR. Handles land classification and free patents."),
 ("CLOA / EP", "Certificate of Land Ownership Award / Emancipation Patent. Titles given to farmers under agrarian reform, with limits on resale."),
 ("Contract to Sell", "A contract for installment buying. Ownership stays with the seller until you finish paying."),
 ("Deed of Absolute Sale", "The contract that transfers ownership once fully paid. Must be notarized."),
 ("Documentary stamp tax", "A 1.5% BIR tax on the deed of sale."),
 ("Dual citizen", "A former Filipino who regained Philippine citizenship under RA 9225 while keeping another citizenship."),
 ("Easement", "A strip of land others have a right to use, like the 3/20/40-meter strip along water."),
 ("Extrajudicial settlement", "A notarized agreement among heirs dividing an estate without going to court."),
 ("Free patent", "A title the State grants for public A&D land that someone has occupied and farmed for at least 20 years."),
 ("Geodetic engineer", "A licensed surveyor who measures land and sets the corner markers."),
 ("Lis pendens", "A note on a title that there is a court case about the land."),
 ("LRA / Registry of Deeds", "Land Registration Authority and its local Registries of Deeds, which keep the official titles."),
 ("Muhon", "Concrete corner marker of a lot."),
 ("NCIP", "National Commission on Indigenous Peoples. Handles ancestral domains."),
 ("OCT / TCT", "Original / Transfer Certificate of Title."),
 ("SPA", "Special Power of Attorney. Lets one person sign or sell for another."),
 ("Tax declaration (tax dec)", "Assessor's record for collecting real property tax. Not a title."),
 ("Zonal value", "The BIR's value per square meter for an area, used to compute taxes."),
]
PAGES.append(page("glossary.html", "Glossary",
"Plain-language meanings of Philippine land terms: OCT, TCT, tax dec, A&D, CAR, SPA, lis pendens, muhon and more.",
'<div class="wrap narrow">' + head("Glossary", "The words you'll hear at the Registry of Deeds, the Assessor and the BIR.") +
'<dl class="gloss">' + "".join("<dt>%s</dt><dd>%s</dd>" % (e(a), e(b)) for a, b in GL) + "</dl></div>",
current="glossary.html"))

# ===================== BAKIT LUPA =====================
PAGES.append(page("bakit-lupa.html", "Bakit lupa? Why land matters",
"Why land matters to Filipino families: stewardship, self-reliance and passing something lasting to our children.",
'<div class="wrap narrow">' + head("Bakit lupa? Why land matters",
"This page is the founder's own view. The rest of the site sticks to the rules and the papers.") + """
<p>We moved our family home to the Philippines in 2026. Along the way I spent two years walking the provinces with my father, learning to read land papers the way a mechanic reads an engine. This site is what I wish someone had handed me at twenty.</p>
<p>The city teaches us to measure wealth in salaries, condos and numbers on a screen. But a single hectare in the province, with a well, some solar panels and a garden, can feed a family and give it a place to stand. Land doesn't need a monthly fee to keep existing. Cared for, it outlasts us.</p>
<p>For many Filipino families, land is also history. Over centuries, many ordinary families lost their hold on the soil, often because they didn't have the papers or didn't know the rules. Today the rules are public. The goal of Aking Lupa is simple: help ordinary families learn them, so the land stays with the people who care for it.</p>
<p>So ask your Lola about the old family lot. Learn what a title looks like. Walk your boundaries. And teach your children early: the land is something you look after, not just something you own.</p>
<blockquote style="margin:24px 0;padding:16px 20px;border-left:0;background:var(--sand-2);border-radius:var(--radius)">
<p style="margin:0">"If my people, which are called by my name, shall humble themselves, and pray, and seek my face, and turn from their wicked ways; then will I hear from heaven, and will forgive their sin, and will heal their land."</p>
<p style="margin:8px 0 0;font-size:14px;color:var(--soil-3)">2 Chronicles 7:14, King James Version</p>
</blockquote>
<p><a class="btn" href="/who-can-own-land.html">Start with who can own land</a></p>
</div>""", current="bakit-lupa.html"))

# ===================== ABOUT / SOURCES / PRIVACY / 404 =====================
PAGES.append(page("about.html", "About Aking Lupa",
"Who makes Aking Lupa, how we check facts, and why it's free.",
'<div class="wrap narrow">' + head("About Aking Lupa", "A free guide made by a Filipino family who came home.") + """
<p>Aking Lupa ("my land") is made by a Filipino family who moved from North Carolina back to the Philippines in 2026. It is the sister site of <a href="https://pauwina.com">Pauwi Na</a>, our guide to shipping household goods home.</p>
<h2>How we check facts</h2>
<ul>
<li>Every rule, limit, tax and fee is checked against the law itself or an official office, and listed under <strong>Sources</strong> with the date we last checked.</li>
<li>Our own experiences are labeled <strong>Case example</strong>. They show what happened to one family, not what will happen to you.</li>
<li>We leave out names, ID numbers, title numbers and addresses.</li>
</ul>
<h2>Not legal advice</h2>
<p>We are not lawyers. Laws, fees and office procedures change. Before you sign or pay, confirm with the office involved and talk to a local lawyer and a licensed geodetic engineer.</p>
</div>""", current=None))

all_src = "".join('<li><a href="%s" rel="noopener">%s</a></li>' % (e(u), e(t)) for t, u in S.values())
PAGES.append(page("sources.html", "Sources",
"The laws and official offices behind Aking Lupa.",
'<div class="wrap narrow">' + head("Sources", "The laws and official offices this guide is based on.") +
'<ul>%s</ul><p class="checked">Last checked %s.</p></div>' % (all_src, CHECKED), current=None))

PAGES.append(page("privacy.html", "Privacy",
"What Aking Lupa collects (very little) and how.",
'<div class="wrap narrow">' + head("Privacy", "Short version: we don't ask for your personal information.") + """
<h2>Analytics</h2>
<p>We use Google Analytics to count visits and see which pages help people. It uses cookies and collects things like your approximate location, device type and the pages you visit. It does not give us your name. You can block it with your browser's privacy settings or an ad blocker.</p>
<h2>The checklist</h2>
<p>Your ticks on the <a href="/checklist.html">checklist</a> are saved only in your own browser (local storage). They are never sent to us. "Clear my ticks" deletes them.</p>
<h2>Messages and templates</h2>
<p>The copy buttons only copy text to your own clipboard. Nothing you fill in is sent anywhere.</p>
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

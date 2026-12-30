import json, os, shutil, html, re
from content import T, ORDER, BYID
import content2
import content3
import content4
import content5
import content6
import content7
import content8
import content9
import content10
import content11
import content12
import tweaks
import qa
import content13
import content14
import content15
import content16
import content17
import content18
import content19
import content20
import content21
import de
from more import MORE
import extra
import cats
import days

DOMAIN = "https://numbrik.com"
TODAY = "2026-10-31"; TODAY_TXT = "October 31, 2026"
OUT = "dist"
E = html.escape
V = "15"  # asset version for cache busting

LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="var(--accent)"/><rect x="5" y="5" width="22" height="22" rx="4" fill="none" stroke="var(--accent-ink)" stroke-opacity=".28" stroke-width="1.5"/><path d="M9.5 23V9h3l7 9.2V9h3v14h-3l-7-9.2V23z" fill="var(--accent-ink)"/></svg>'
FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#2340C9"/><rect x="5" y="5" width="22" height="22" rx="4" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="1.5"/><path d="M9.5 23V9h3l7 9.2V9h3v14h-3l-7-9.2V23z" fill="#fff"/></svg>'

# hreflang pairs: English page <-> German page (de.py)
HREFL = {"/": {"en": "/", "de": "/de/"}, "/de/": {"en": "/", "de": "/de/"}}
for _i, _p in de.PAGES.items():
    _pair = {"en": f"/{BYID[_i]['slug']}/", "de": f"/de/{_p['slug']}/"}
    HREFL[_pair["en"]] = HREFL[_pair["de"]] = _pair
def hreflang(path):
    p = HREFL.get(path)
    if not p: return ""
    return "".join(f'<link rel="alternate" hreflang="{l}" href="{DOMAIN}{u}">\n' for l, u in p.items()) + f'<link rel="alternate" hreflang="x-default" href="{DOMAIN}{p["en"]}">\n'
OGIMG = {}  # path -> per-page social image, filled before tool pages are written
def head(title, desc, path, extra_ld=None, noindex=False):
    url = DOMAIN + path
    if not extra_ld and not noindex:
        extra_ld = {"@context": "https://schema.org", "@type": "WebPage", "name": title, "url": url, "description": desc,
                    "isPartOf": {"@type": "WebSite", "name": "Numbrik", "url": DOMAIN + "/"}}
    ld = f'<script type="application/ld+json">{json.dumps(extra_ld, ensure_ascii=False)}</script>' if extra_ld else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-K5H3XBXGMP"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('consent', 'default', {{ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'denied', region: ['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IS','IE','IT','LV','LI','LT','LU','MT','NL','NO','PL','PT','RO','SK','SI','ES','SE','GB','CH']}});
  gtag('js', new Date());
  gtag('config', 'G-K5H3XBXGMP');
</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
{'<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{url}">'}
{"" if noindex else hreflang(path)}<meta property="og:locale" content="{'de_DE' if path.startswith('/de/') else 'en_US'}">
<meta name="theme-color" content="#2340C9">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Numbrik">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta name="p:domain_verify" content="bdbcdb1eef06ada639138c860f695933">
<meta property="og:image" content="{DOMAIN}{OGIMG.get(path, "/og.png")}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{E(title)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/assets/fonts/bricolage-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css?v={V}">
<script>try{{var t=JSON.parse(localStorage.getItem('nb_theme'));if(t==='dark'||t==='light')document.documentElement.setAttribute('data-theme',t)}}catch(e){{}}</script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6519470736644184" crossorigin="anonymous"></script>
{ld}
</head>
<body>
<a class="skip" href="#content">Skip to content</a>
<header class="bar">
  <div class="wrap">
    <a class="brand" href="/" aria-label="Numbrik home">{LOGO}<b>Numbrik</b></a>
    <div class="search" role="search">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
      <input id="q" type="search" placeholder="Search calculators: overtime, GPA, mortgage…" aria-label="Search calculators" autocomplete="off">
      <div class="qres" id="qres" hidden></div>
    </div>
    <label class="region">Region
      <select id="region" aria-label="Region">
        <option value="US">United States</option>
        <option value="CA">Canada</option>
        <option value="AU">Australia</option>
        <option value="UK">United Kingdom</option>
        <option value="NL">Netherlands</option>
      </select>
    </label>
    <button type="button" class="theme" id="themeBtn" aria-label="Switch between light and dark mode">
      <svg class="sun" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>
      <svg class="moon" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>
      <span id="themeLabel">Light</span>
    </button>
  </div>
</header>
"""

def footer():
    cols = ""
    for cat in ORDER:
        items = "".join(f'<li><a href="/{t["slug"]}/">{E(t["name"])}</a></li>' for t in T if t["cat"] == cat and t["slug"] in KEEP_TOOLS)
        if items: cols += f"<div>{cats.cat_label(cat, 'h4')}<ul>{items}</ul></div>"
    return f"""<footer>
  <div class="wrap">
    {cols}
    <div><h4>Quick answers</h4><ul><li><a href="/days-until-christmas/">Days until Christmas</a></li><li><a href="/days-from-today/">Days from today</a></li></ul></div>
    <div><h4>Numbrik</h4><ul><li><a href="/about/">About</a></li><li><a href="/how-we-calculate/">How we calculate</a></li><li><a href="/contact/">Contact</a></li><li><a href="/privacy-policy/">Privacy policy</a></li><li><a href="/terms/">Terms of use</a></li><li><a href="/sitemap/">All pages</a></li><li><a href="/de/" hreflang="de" lang="de">Deutsch</a></li></ul></div>
    <p class="legal">© 2026 Numbrik. Results are estimates for planning and are not financial, medical or legal advice.</p>
  </div>
</footer>
<script src="/assets/app.js?v={V}" defer></script>
</body>
</html>
"""

def card(t):
    return f'<a class="card" href="/{t["slug"]}/"><small>{E(t["cat"])}</small><b>{E(t["name"])}</b><span>{E(t["desc"])}</span></a>'

def rail(cur):
    out = '<aside class="rail" aria-label="All calculators"><p>All calculators</p>'
    for cat in ORDER:
        items = "".join('<li><a href="/%s/"%s>%s</a></li>' % (t["slug"], ' aria-current="page"' if t["id"] == cur else "", E(t["short"])) for t in T if t["cat"] == cat and t["slug"] in KEEP_TOOLS)
        if items: out += f'<div class="group">{cats.cat_label(cat, "h3")}<ul>{items}</ul></div>'
    quick = [("/days-until-christmas/", "Days until Christmas"), ("/days-from-today/", "Days from today")]
    out += '<div class="group"><h3>Quick answers</h3><ul>' + "".join('<li><a href="%s"%s>%s</a></li>' % (u, ' aria-current="page"' if cur == u else "", n) for u, n in quick) + "</ul></div>"
    return out + "</aside>"

# Templated variant pages (N days/weeks from today, hourly/yearly pay conversions) are kept for visitors but
# noindexed (Nov 14, 2026) so Google judges the site on its real calculators; links on them are still followed.
THIN = re.compile(r"^/\d+-(days|weeks)-from-today/$|^/\d+-an-hour-is-how-much-a-year/$|^/\d+-a-year-is-how-much-an-hour/$")
# Dec 1, 2026: Google stopped indexing the site after ~180 pages appeared in six weeks. To concentrate quality signals,
# only the strongest calculators stay indexable; the rest stay live for visitors but are noindexed and left out of the sitemap.
KEEP_TOOLS = {  # Dec 2, 2026: cut further to the pages that earned Google impressions before Nov 8, plus the English twins of the German pages
  "hours-calculator", "tip-calculator", "sales-tax-calculator", "pay-raise-calculator", "ratio-calculator", "days-between-dates",
  "auto-loan-calculator", "unit-converter", "final-grade-calculator", "calorie-calculator", "hourly-to-salary-calculator", "bmi-calculator",
  "time-card-calculator", "working-days-calculator", "percentage-calculator", "mortgage-calculator", "compound-interest-calculator",
  "age-calculator", "discount-calculator", "average-calculator", "word-counter", "days-from-today", "days-until-christmas", "qr-code-generator",
  "random-number-generator"}  # Dec 28, 2026: restored and moved to Math, it was Numbrik's most-cited page in Bing AI answers (18 citations)

# Dec 30, 2026: internal linking. Related cards stay inside the topic cluster; INLINE adds one
# contextual link in each guide. Only KEEP_TOOLS pages are ever linked.
REL = {
  "time-card-calculator": ["hours-calculator", "hourly-to-salary-calculator", "pay-raise-calculator", "working-days-calculator"],
  "hours-calculator": ["time-card-calculator", "hourly-to-salary-calculator", "pay-raise-calculator", "working-days-calculator"],
  "hourly-to-salary-calculator": ["pay-raise-calculator", "time-card-calculator", "hours-calculator", "working-days-calculator"],
  "pay-raise-calculator": ["hourly-to-salary-calculator", "percentage-calculator", "time-card-calculator", "hours-calculator"],
  "mortgage-calculator": ["auto-loan-calculator", "compound-interest-calculator", "sales-tax-calculator", "percentage-calculator"],
  "auto-loan-calculator": ["mortgage-calculator", "sales-tax-calculator", "compound-interest-calculator", "percentage-calculator"],
  "compound-interest-calculator": ["mortgage-calculator", "auto-loan-calculator", "percentage-calculator", "pay-raise-calculator"],
  "percentage-calculator": ["discount-calculator", "sales-tax-calculator", "tip-calculator", "ratio-calculator"],
  "tip-calculator": ["sales-tax-calculator", "percentage-calculator", "discount-calculator"],
  "sales-tax-calculator": ["discount-calculator", "tip-calculator", "percentage-calculator", "auto-loan-calculator"],
  "discount-calculator": ["sales-tax-calculator", "percentage-calculator", "tip-calculator"],
  "bmi-calculator": ["calorie-calculator", "unit-converter", "age-calculator"],
  "calorie-calculator": ["bmi-calculator", "unit-converter", "age-calculator"],
  "final-grade-calculator": ["average-calculator", "percentage-calculator", "word-counter"],
  "word-counter": ["final-grade-calculator", "average-calculator", "random-number-generator"],
  "random-number-generator": ["ratio-calculator", "average-calculator", "percentage-calculator"],
  "ratio-calculator": ["percentage-calculator", "average-calculator", "unit-converter"],
  "average-calculator": ["final-grade-calculator", "percentage-calculator", "ratio-calculator"],
  "age-calculator": ["days-between-dates", "days-from-today", "working-days-calculator"],
  "days-between-dates": ["working-days-calculator", "days-from-today", "age-calculator"],
  "working-days-calculator": ["days-between-dates", "days-from-today", "hours-calculator"],
  "unit-converter": ["ratio-calculator", "bmi-calculator", "percentage-calculator"],
  "qr-code-generator": ["word-counter", "unit-converter", "random-number-generator"],
  "days-from-today": ["days-between-dates", "working-days-calculator", "age-calculator"],
  "days-until-christmas": ["days-between-dates", "days-from-today", "working-days-calculator"]}
PSEUDO = [  # the two date pages that are built outside the tool template, as cards
  {"id": "dft", "slug": "days-from-today", "cat": "Dates", "name": "Days from today", "desc": "The date 30, 60, 90 or any number of days from today."},
  {"id": "xmas", "slug": "days-until-christmas", "cat": "Dates", "name": "Days until Christmas", "desc": "A live countdown to December 25, with the federal day off for each year."}]
INLINE = {
  "tip-calculator": '<p>Splitting a bill after tax? Work out the tax first with the <a href="/sales-tax-calculator/">sales tax calculator</a>, or use the <a href="/percentage-calculator/">percentage calculator</a> for any other percent.</p>',
  "sales-tax-calculator": '<p>Shopping a sale? Take the discount off first with the <a href="/discount-calculator/">discount calculator</a>, then add tax to the lower price.</p>',
  "pay-raise-calculator": '<p>To see what your new rate means per year or per month, put it into the <a href="/hourly-to-salary-calculator/">hourly to salary calculator</a>.</p>',
  "ratio-calculator": '<p>Ratios and percentages describe the same share: in a 1:4 ratio the first part is 20% of the total, which you can check with the <a href="/percentage-calculator/">percentage calculator</a>.</p>',
  "auto-loan-calculator": '<p>The <a href="/mortgage-calculator/">mortgage calculator</a> uses the same amortization formula for a home loan, and the <a href="/sales-tax-calculator/">sales tax calculator</a> shows the tax due on the car price.</p>',
  "unit-converter": '<p>Converting your height and weight for a health check? The <a href="/bmi-calculator/">BMI calculator</a> takes US and metric units directly.</p>',
  "final-grade-calculator": '<p>To find your current grade from several scores first, use the weighted mode of the <a href="/average-calculator/">average calculator</a>.</p>',
  "calorie-calculator": '<p>Your calorie needs depend on your weight; the <a href="/bmi-calculator/">BMI calculator</a> shows where that weight sits in the healthy range.</p>',
  "hourly-to-salary-calculator": '<p>Track the hours you actually work with the <a href="/time-card-calculator/">time card calculator</a>, then convert them to pay here.</p>',
  "bmi-calculator": '<p>BMI shows where your weight sits; the <a href="/calorie-calculator/">calorie calculator</a> shows how many calories a day keep, lower or raise it.</p>',
  "time-card-calculator": '<p>Once you know your weekly hours, the <a href="/hourly-to-salary-calculator/">hourly to salary calculator</a> turns your rate into weekly, monthly and yearly pay.</p>',
  "working-days-calculator": '<p>For calendar days instead of work days, use <a href="/days-between-dates/">days between dates</a>; to find the date a set number of days ahead, use <a href="/days-from-today/">days from today</a>.</p>',
  "percentage-calculator": '<p>For prices, the <a href="/discount-calculator/">discount calculator</a> and the <a href="/tip-calculator/">tip calculator</a> do the percent math for you.</p>',
  "mortgage-calculator": '<p>Interest can also work for you: the <a href="/compound-interest-calculator/">compound interest calculator</a> shows how savings grow at a given rate.</p>',
  "compound-interest-calculator": '<p>Interest works the other way on debt: the <a href="/mortgage-calculator/">mortgage calculator</a> shows how much interest a home loan costs over its full term.</p>',
  "age-calculator": '<p>To count the days between any two other dates, such as an anniversary, use <a href="/days-between-dates/">days between dates</a>.</p>',
  "discount-calculator": '<p>Sales tax is usually charged on the discounted price; the <a href="/sales-tax-calculator/">sales tax calculator</a> gives the final total.</p>',
  "average-calculator": '<p>If each score counts for a different share of your grade, the <a href="/final-grade-calculator/">final grade calculator</a> shows what you need on the exam.</p>',
  "word-counter": '<p>Working on a graded essay? The <a href="/final-grade-calculator/">final grade calculator</a> shows the score you need on your next assignment or exam.</p>',
  "qr-code-generator": '<p>Shorter text makes a simpler QR code that scans more easily; check the length first with the <a href="/word-counter/">word counter</a>.</p>',
  "random-number-generator": '<p>The chance of any one number is 1 divided by the size of the range; the <a href="/percentage-calculator/">percentage calculator</a> turns that into a percent, for example 1 in 40 is 2.5%.</p>'}
def pruned(path):
    if THIN.match(path): return True
    if path in ("/countdowns/", "/salary-conversions/", "/home-project-calculators/", "/random-and-game-tools/", "/insurance-calculators/"): return True
    seg = path.strip("/")
    if not seg or "/" in seg: return False
    return (seg in TOOL_SLUGS or seg.startswith("days-until-")) and seg not in KEEP_TOOLS
TOOL_SLUGS = {t["slug"] for t in T}
def write(path, s):
    if pruned(path):
        s = re.sub(r'(<link rel="canonical" href="[^"]*">)', r'<meta name="robots" content="noindex, follow">\1', s, count=1)
    full = os.path.join(OUT, path.strip("/"), "index.html") if not path.endswith((".xml", ".txt", ".html")) else os.path.join(OUT, path.strip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    # Give every content page the same layout as calculator pages: content plus the side menu.
    if '<main id="content" class="wrap page wide">' in s and s.count("</main>") == 1:
        s = s.replace('<main id="content" class="wrap page wide">', '<div class="wrap main"><main id="content" class="page">')
        s = s.replace("</main>", "</main>" + rail(path) + "</div>")
    # Each page loads only its own calculator's JavaScript (core + one tool), not every tool.
    m = re.search(r'id="toolBody" data-tool="([a-z0-9]+)"', s)
    s = s.replace(f'/assets/app.js?v={V}', f'/assets/js/{m.group(1) if m else "core"}.js?v={V}')
    open(full, "w").write(s)

def strip_tags(s): return re.sub(r"<[^>]+>", "", s)

# ---------------- tool pages ----------------

EMBED_H = json.load(open("embed_heights.json")) if os.path.exists("embed_heights.json") else {}
def embed_code(t):
    h = EMBED_H.get(t["id"], 620)
    return (f'<iframe src="{DOMAIN}/embed/{t["slug"]}/" title="{E(t["name"])}" width="100%" height="{h}" loading="lazy" '
            f'style="border:1px solid #d9dee6;border-radius:12px;max-width:680px"></iframe>\n'
            f'<p style="font-size:13px;margin:4px 0 0"><a href="{DOMAIN}/{t["slug"]}/">{E(t["name"])}</a> by Numbrik</p>')
def embed_box(t):
    return (f'<h2>Add this calculator to your website</h2><p>Free for blogs, schools and businesses. Copy the code and paste it into your page '
            f'(in WordPress, use a Custom HTML block). Please keep the credit link.</p>'
            f'<textarea class="embed-code" id="embedCode" readonly rows="4" aria-label="Embed code">{E(embed_code(t))}</textarea>'
            f'<p><button type="button" class="chip" data-copy="embedCode">Copy embed code</button></p>')

OGIMG.update({f"/{t['slug']}/": f"/og/{t['slug']}.png" for t in T})
json.dump([{"slug": t["slug"], "name": t["name"], "desc": t["desc"], "cat": t["cat"]} for t in T], open("og_list.json", "w"))
PUBLISHER = {"@type": "Organization", "name": "Numbrik", "url": DOMAIN + "/", "logo": {"@type": "ImageObject", "url": DOMAIN + "/apple-touch-icon.png"},
             "sameAs": ["https://github.com/numbrikcom-pixel/numbrik"]}
for t in T:
    path = f"/{t['slug']}/"
    url = DOMAIN + path
    qq, qa_a = qa.answer(t)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": t["name"], "url": url, "description": t["meta"],
         "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "browserRequirements": "Requires JavaScript",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"},
            *([{"@type": "ListItem", "position": 2, "name": cats.CATS[t["cat"]][1], "item": DOMAIN + cats.cat_url(t["cat"])}] if t["cat"] in cats.CATS else []),
            {"@type": "ListItem", "position": 3 if t["cat"] in cats.CATS else 2, "name": t["name"], "item": url}]},
        {"@type": "WebPage", "@id": url + "#webpage", "name": t["title"], "url": url, "description": t["meta"], "inLanguage": "en-US", "dateModified": TODAY,
         "author": {"@type": "Organization", "name": "Numbrik team", "url": DOMAIN + "/about/"}, "publisher": PUBLISHER, **({"citation": [{"@type": "CreativeWork", "name": n, "url": u} for n, u in t["cite"]]} if t.get("cite") else {}), **({"about": [{"@type": "Thing", "name": n, "sameAs": u} for n, u in t["about"]]} if t.get("about") else {}),
         "isPartOf": {"@type": "WebSite", "name": "Numbrik", "url": DOMAIN + "/"},
         "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".quick-answer p", ".lede"]}},
        {"@type": "HowTo", "name": f"How to use the {t['name']}", "step": [{"@type": "HowToStep", "position": i + 1, "text": s_} for i, s_ in enumerate(t["steps"])]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in ([(qq, qa_a)] if qq else []) + t["faqs"]]}]}
    steps = "".join(f"<li>{E(s)}</li>" for s in t["steps"])
    faqs = "".join(f'<div class="qa"><h3>{E(q)}</h3><p>{E(a)}</p></div>' for q, a in t["faqs"])
    quick = f'<section class="quick-answer" aria-label="Quick answer"><h2>{E(qq)}</h2><p>{E(qa_a)}</p></section>' if qq else ""
    _rel = [BYID[r] for r in t["related"] if r in BYID and BYID[r]["slug"] in KEEP_TOOLS and r != t["id"]]
    if t["slug"] in REL: _rel = [x for sl in REL[t["slug"]] for x in T + PSEUDO if x["slug"] == sl]
    for _x in T:
        if len(_rel) >= 4 or t["slug"] in REL: break
        if _x["slug"] in KEEP_TOOLS and _x["id"] != t["id"] and _x not in _rel and _x["cat"] == t["cat"]: _rel.append(_x)
    for _x in T:
        if len(_rel) >= 4 or t["slug"] in REL: break
        if _x["slug"] in KEEP_TOOLS and _x["id"] != t["id"] and _x not in _rel: _rel.append(_x)
    related = "".join(card(x) for x in _rel[:6])
    page = head(t["title"], t["meta"], path, ld) + f"""
<nav class="wrap crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li>{cats.cat_crumb(t["cat"])}<li aria-current="page">{E(t["name"])}</li></ol></nav>
<div class="wrap main">
  <main class="content" id="content">
    <h1>{E(t.get("h1", t["name"]))}</h1>
    <p class="byline">By the <a href="/about/">Numbrik team</a> · <a href="/how-we-calculate/">Tested against worked examples</a> · Updated <time datetime="{TODAY}">{TODAY_TXT}</time></p>
    <p class="lede">{E(t["lede"])}</p>
    <div class="panel"><div class="panel-body" id="toolBody" data-tool="{t["id"]}"><p class="loading">Loading calculator…</p><noscript><p class="loading">This shows an example with default values. Turn on JavaScript to enter your own numbers.</p></noscript></div></div>
    {quick}
    <!-- Ad slot: below calculator -->
    <article class="prose">
      {('<nav class="toc" aria-label="On this page"><strong>On this page</strong><ol>' + "".join(f'<li><a href="#{i}">{E(x)}</a></li>' for i, x in t["toc"]) + '</ol></nav>') if t.get("toc") else ""}
      <h2>How to use the {E(t["name"])}</h2>
      <ol>{steps}</ol>
      <h2>How it works</h2>
      {t["how"]}{INLINE.get(t["slug"], "")}
      <h3>Formula</h3>
      <pre class="formula">{E(t["formula"])}</pre>
      <h2>Example</h2>
      {t["example"]}
      {t["extra"]}
      {MORE.get(t["id"], "")}
      <!-- Ad slot: in article -->
      <h2>Frequently asked questions</h2>
      <div class="faq">{faqs}</div>
      <p class="updated">Last reviewed {TODAY_TXT}. Spotted an error? <a href="/contact/">Tell us</a>.</p>
      {embed_box(t)}
    </article>
    <section class="related" aria-label="Related calculators"><h2>Related calculators</h2><div class="cards">{related}</div></section>
  </main>
  {rail(t["id"])}
</div>
""" + footer()
    write(path, page)


# ---------------- embeddable widgets (noindex; their credit link points back to the full page) ----------------
for t in T:
    pg = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(t["name"])} | Numbrik</title><meta name="robots" content="noindex,follow"><link rel="canonical" href="{DOMAIN}/{t["slug"]}/">
<link rel="stylesheet" href="/assets/style.css?v={V}"><script>try{{var th=localStorage.getItem('nb_theme');if(th)document.documentElement.setAttribute('data-theme',JSON.parse(th))}}catch(e){{}}</script></head>
<body class="embed"><div class="panel"><div class="panel-body" id="toolBody" data-tool="{t["id"]}"><p class="loading">Loading calculator…</p></div></div>
<p class="embed-credit"><a href="{DOMAIN}/{t["slug"]}/" target="_blank" rel="noopener">{E(t["name"])}</a> by <a href="{DOMAIN}/" target="_blank" rel="noopener">Numbrik</a></p>
<script src="/assets/app.js?v={V}" defer></script></body></html>"""
    write(f"/embed/{t['slug']}/", pg)

# ---------------- home ----------------
home_ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "WebSite", "name": "Numbrik", "url": DOMAIN + "/"},
    {"@type": "Organization", "name": "Numbrik", "url": DOMAIN + "/", "logo": DOMAIN + "/apple-touch-icon.png"}]}
cat_html = ""
# Dec 9, 2026: the homepage links straight to the indexable calculators only, so Google's strongest page passes its weight
# to them; every other tool is one click away on its category page.
for cat in ORDER:
    _k = [t for t in T if t["cat"] == cat and t["slug"] in KEEP_TOOLS]
    if not _k: continue
    _n = sum(1 for t in T if t["cat"] == cat) - len(_k)
    _more = f'<p class="more"><a href="/{cats.CATS[cat][0]}/">All {E(cat.lower())} calculators ({_n} more)</a></p>' if _n and cat in cats.CATS and not pruned(f"/{cats.CATS[cat][0]}/") else ""
    cat_html += f'<section>{cats.cat_label(cat, "h2")}<div class="cards">{"".join(card(t) for t in _k)}</div>{_more}</section>'
pop = "".join(f'<a href="/{BYID[i]["slug"]}/">{E(BYID[i]["short"])}</a>' for i in ["hours", "tip", "salestax", "percent", "loan", "qr"] if i in BYID)
home = head("Free Online Calculator & Everyday Calculators | Numbrik",
            "Free online calculator with scientific functions, plus calculators for pay, loans, grades, health, dates and conversions. Results update as you type.", "/", home_ld) + f"""
<main id="content">
  <section class="wrap hero">
    <h1>Free calculators that answer as you type</h1>
    <p class="lede">Hours and pay, loans, grades, health and everyday conversions. Results update live, units and currency follow your region, and nothing you enter leaves your browser.</p>
    <div class="pop"><span>Popular:</span>{pop}</div>
    <div class="panel"><div class="panel-body" id="toolBody" data-tool="scientific"><p class="loading">Loading calculator…</p><noscript><p class="loading">Turn on JavaScript to enter your own numbers.</p></noscript></div></div>
    <p class="hint">Need something specific? Pick a calculator below.</p>
  </section>
  <div class="wrap home-cats">{cat_html}</div>
  <section class="wrap home-cats" aria-label="Quick answers"><section><h2>Quick answers</h2><div class="cards">
<a class="card" href="/days-until-christmas/"><small>Dates</small><b>How many days until Christmas?</b><span>A live countdown to December 25, in days, weeks and hours.</span></a>
<a class="card" href="/days-from-today/"><small>Dates</small><b>Days from today</b><span>The date 30, 60, 90 or any number of days from today.</span></a>
</div></section></section>
  <section class="wrap why" aria-label="Why Numbrik">
    <div><h3>Live results</h3><p>No Calculate button. Change a number and the answer updates straight away.</p></div>
    <div><h3>Made for your region</h3><p>Choose the United States, Canada, Australia, the UK or the Netherlands to set currency, units and overtime defaults.</p></div>
    <div><h3>Private by design</h3><p>Calculations run on your device. Saved entries, like your time card or GPA courses, stay in your own browser. <a href="/about/">How we build our calculators</a>.</p></div>
  </section>
</main>
""" + footer()
write("/", home)

# ---------------- static pages ----------------
def simple(path, title, desc, h1, body, noindex=False):
    write(path, head(title, desc, path, noindex=noindex) + f'<main id="content" class="wrap page"><h1>{E(h1)}</h1>{body}</main>' + footer())

simple("/about/", "About Numbrik – Free, Accurate Everyday Calculators", "Numbrik builds fast, free and accurate calculators for everyday work, money, health and school questions, with the method shown on every page.", "About Numbrik", f"""
<p class="lede">Numbrik is an independent website that makes free calculators for the questions people run into every day: how many hours they worked, what a loan will cost, what their GPA is, or how many millilitres are in a cup.</p>
<h2>Who makes Numbrik</h2>
<p>Numbrik is run by the <strong>Numbrik team</strong>: a small, independent project started by a student with a strong interest in personal finance. It began with a simple goal: to give people a calculator that answers their question properly, explains how the answer was worked out, and doesn't make them sign up or wade through clutter to get it.</p>
<p>We're not a bank, lender, insurer or tax adviser, and we don't sell financial products. That independence is the point: Numbrik's job is to help you understand the numbers before you talk to anyone who is selling something. Where a result depends on official rules, such as tax brackets or overtime law, we use the official source and say which one. You can read exactly how on our <a href="/how-we-calculate/">How we calculate</a> page.</p>
<h2>What we care about</h2>
<ul><li><strong>Accuracy.</strong> Every calculator shows its formula and a worked example, so you can check the answer yourself.</li>
<li><strong>Speed.</strong> Pages are small and results update as you type, on phones as well as computers.</li>
<li><strong>Local defaults.</strong> Currency, units and overtime rules follow the region you choose: the United States, Canada, Australia, the United Kingdom or the Netherlands.</li>
<li><strong>Privacy.</strong> Calculations happen in your browser. We don't ask you to sign up.</li></ul>
<h2>Sources and methods</h2>
<p>Our calculators use standard, published methods. Examples include the US Fair Labor Standards Act overtime rule for the time card, the World Health Organization adult categories for BMI, the Mifflin-St Jeor equation for calorie needs, and the standard amortization formula for loans. Each page explains the method it uses and its limits.</p>
<h2>How we test every calculator</h2>
<p>Before a calculator goes live we check its results against worked examples by hand and against published reference values, such as the IRS 2026 federal tax brackets for take-home pay and the Pythagorean triples for the right triangle calculator. We test edge cases like overnight shifts, leap years, dividing by zero and empty fields, and check every page on a 375-pixel phone screen. The worked example on each page is calculated by the same code you use, so the numbers in the text always match the tool.</p>
<h2>Recent updates</h2>
<ul><li><strong>December 3, 2026:</strong> Published our <a href="/how-we-calculate/">How we calculate</a> page, with the methods, sources and testing behind every calculator.</li>
<li><strong>November 2026:</strong> Added German versions of ten calculators, and focused the site on fewer, more complete calculators.</li>
<li><strong>November 1, 2026:</strong> Removed thin conversion pages and expanded the salary chart, category guides and days-from-today answers.</li>
<li><strong>October 31, 2026:</strong> Added BMR, protein, macro, one rep max, pace, ratio, slope, average, right triangle, quadratic formula and CD calculators, plus scientific, fraction, standard deviation, compound interest, sales tax, due date, body fat and password tools.</li>
<li><strong>October 29, 2026:</strong> Added category pages and a full site map.</li>
<li><strong>October 26, 2026:</strong> Rewrote the final grade, car payment, salary, hours, tip and sleep pages based on the questions people search for.</li></ul>
<h2>Corrections</h2>
<p>If you find a mistake or a rule that has changed in your country, please <a href="/contact/">contact us</a>. We review every report and update the page.</p>
<p class="updated">Last updated {TODAY_TXT}.</p>""")

HOW_ROWS = [
 ("Hours, time card, time to decimal", "Clock times are converted to minutes, overnight shifts roll past midnight, and unpaid breaks are subtracted. Overtime starts at the weekly threshold for the region you choose: 40 hours in the US, under the Fair Labor Standards Act, 44 hours in Ontario and 38 in Australia. The page notes where daily overtime rules also apply."),
 ("Pay raise, hourly to salary, take-home pay", "Hourly and yearly pay are converted with the hours and weeks you enter (2,080 hours for a standard full-time year). Take-home pay uses the IRS federal tax brackets, standard deduction and FICA rates for the current tax year, plus an estimate of state income tax."),
 ("Mortgage, auto loan, compound interest", "Loan payments use the standard amortization formula, M = P × r(1 + r)ⁿ ÷ ((1 + r)ⁿ − 1), with monthly compounding. Compound interest adds each period's interest to the balance; taxes, fees and inflation are left out and stated as such."),
 ("BMI and calorie needs", "BMI is weight in kilograms divided by height in metres squared, with the World Health Organization's adult categories. Calorie needs use the Mifflin-St Jeor equation for resting energy, multiplied by a standard activity factor."),
 ("Dates, working days and countdowns", "Days are counted on the Gregorian calendar with leap years. Working days exclude weekends and, where the page says so, US federal holidays as observed on weekdays. Countdowns use your device's local date."),
 ("Percentages, ratios, averages, discounts and sales tax", "Plain arithmetic with the formula printed on each page. Stacked discounts are applied one after another, and tax is added to the price after discounts. Removing tax divides by 1 plus the rate rather than subtracting the percentage."),
 ("Unit conversions", "Conversion factors from the international definitions, for example 1 inch = 2.54 cm and 1 pound = 453.592 g; kitchen cups use the US cup of 236.588 ml, with the 250 ml metric cup as an option."),
]
simple("/how-we-calculate/", "How We Calculate – Numbrik Methods and Sources", "How Numbrik's calculators work: the formulas and official sources behind each result, how every tool is tested, how often data is updated and what results don't include.", "How we calculate", f"""
<p class="lede">Every Numbrik calculator follows a published method, prints the formula on its page and is tested against worked examples before it goes live. This page explains where our numbers come from, how we check them and what they leave out.</p>
<h2 id="principles">Our rules</h2>
<ul><li><strong>Show the method.</strong> Each calculator page has a "How it works" section, the formula, and a worked example produced by the same code as the tool, so the text and the result always agree.</li>
<li><strong>Use primary sources.</strong> Tax, pay and health rules come from the body that sets them, such as the IRS, the US Department of Labor or the World Health Organization. Average prices and rates come from named, dated studies, listed under Sources on the page that uses them.</li>
<li><strong>Say what's not included.</strong> If a result leaves something out, such as state income tax, property tax in a mortgage payment, or fees on a loan, the page says so next to the result.</li>
<li><strong>Estimates are labelled.</strong> Where a result depends on things we can't know, like your insurer or your exact health, we show a range and call it an estimate.</li></ul>
<h2 id="methods">Methods by calculator</h2>
<div class="tbl"><table><thead><tr><th>Calculators</th><th>Method</th></tr></thead><tbody>{"".join(f"<tr><td>{E(a)}</td><td>{E(b)}</td></tr>" for a, b in HOW_ROWS)}</tbody></table></div>
<h2 id="testing">How we test</h2>
<ol><li><strong>Worked examples by hand.</strong> Before a calculator is published, we calculate several cases separately and compare them with the tool's output.</li>
<li><strong>Reference values.</strong> We check results against published figures, such as the tax owed at a given income in the current IRS brackets, or amortization tables for a known loan.</li>
<li><strong>Edge cases.</strong> Empty fields, zero, negative numbers, overnight shifts, leap years and very large values must give a sensible answer or a clear message, never a wrong number.</li>
<li><strong>Phones and computers.</strong> Every page is checked on a 375-pixel-wide phone screen and on desktop.</li>
<li><strong>After every change.</strong> When a page or a rule changes, the same checks run again before it goes live.</li></ol>
<h2 id="updates">When data is updated</h2>
<ul><li><strong>Tax brackets and allowances:</strong> when the IRS, HMRC or another tax authority publishes the new year's figures, usually in the autumn.</li>
<li><strong>Benefit and pay rates</strong> that change each year, such as cost-of-living adjustments: when the new table is published.</li>
<li><strong>Average prices and rates</strong> from studies: when the source publishes a new edition. Each page shows the date of its data.</li></ul>
<h2 id="privacy">Your numbers stay on your device</h2>
<p>Calculations run in your browser. The values you type are not sent to Numbrik or stored on our servers. A few tools, like the time card, can remember your entries on your own device so you don't have to type them again.</p>
<h2 id="limits">What our calculators are not</h2>
<p>Numbrik's results are for planning and learning. They are not financial, tax, legal or medical advice, and they are not quotes from a lender or insurer. For decisions with real consequences, check with a qualified professional or the official source linked on the page.</p>
<h2 id="corrections">Corrections</h2>
<p>If you think a result is wrong or a rule has changed, please <a href="/contact/">tell us</a> with the page address and the numbers you entered. We check every report, fix confirmed errors and note the change in the page's "Updated" date.</p>
<p class="updated">Last updated {TODAY_TXT}.</p>""")

simple("/contact/", "Contact Numbrik – Report an Error or Suggest a Tool", "Contact Numbrik to report an error, suggest a new calculator or ask a question about how a result is worked out.", "Contact us", f"""
<p class="lede">Found an error, want a new calculator, or have a question about the site? Email us and we'll reply as soon as we can.</p>
<p class="copyline"><code id="mail">hello@numbrik.com</code><button class="btn" type="button" onclick="var b=this;navigator.clipboard&&navigator.clipboard.writeText('hello@numbrik.com').then(function(){{b.textContent='Copied'}})">Copy email</button></p>
<h2>When reporting an error</h2>
<ul><li>The page address, for example numbrik.com/gpa-calculator/</li><li>The numbers you entered</li><li>The result you expected and where the rule comes from</li></ul>
<p>We don't give personal financial, medical or legal advice by email. For decisions about your own situation, please speak to a qualified professional.</p>""")

simple("/privacy-policy/", "Privacy Policy – Numbrik Calculators", "How Numbrik handles your data, cookies, Google Analytics and Google AdSense advertising, and your privacy rights in the US, UK and EU.", "Privacy policy", f"""
<p class="updated">Effective {TODAY_TXT}</p>
<p>This policy explains what information Numbrik ("we", "us") collects when you use numbrik.com, and how it is used.</p>
<h2>Information you enter in calculators</h2>
<p>Calculations run in your web browser. The numbers you type are not sent to our servers. Some calculators, such as the time card and GPA calculator, save your entries and settings (region and light or dark mode) in your browser's local storage so they are there when you come back. You can delete this data at any time by clearing your browser's site data for numbrik.com.</p>
<h2>Analytics</h2>
<p>We may use Google Analytics to understand how many people visit, which pages they use and how they found the site. Google Analytics uses cookies and collects information such as your device type, browser, approximate location and pages viewed. We use this only in aggregate to improve the site. You can opt out with the <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener">Google Analytics opt-out browser add-on</a>.</p>
<h2>Advertising</h2>
<p>We may show ads served by Google AdSense. Third-party vendors, including Google, use cookies to serve ads based on your previous visits to this and other websites. Google's use of advertising cookies enables it and its partners to serve ads based on your visits to this site and other sites on the internet. You can opt out of personalised advertising in <a href="https://adssettings.google.com" rel="noopener">Google Ads Settings</a>, and learn more at <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">How Google uses information from sites that use its services</a>. You can also opt out of some third-party vendors' use of cookies at <a href="https://www.aboutads.info/choices/" rel="noopener">aboutads.info</a>.</p>
<h2>Visitors in the UK, EEA and Switzerland</h2>
<p>Where required, we ask for your consent before setting non-essential cookies, through a consent message shown on your first visit. You can change your choice at any time. Under the UK GDPR and EU GDPR you have the right to access, correct or delete personal data we hold about you, to object to processing and to complain to your local data protection authority.</p>
<h2>Visitors in the United States</h2>
<p>We do not sell personal information. Residents of states with privacy laws, such as California, may request access to or deletion of personal information by contacting us.</p>
<h2>Children</h2>
<p>Numbrik is a general-audience site and is not directed at children under 13. We do not knowingly collect personal information from children.</p>
<h2>Server logs</h2>
<p>Our hosting provider may keep standard server logs, such as IP address, browser type and the time of a request, for security and to keep the site running.</p>
<h2>Changes and contact</h2>
<p>We may update this policy and will change the date above when we do. Questions: <strong>hello@numbrik.com</strong>.</p>""")

simple("/terms/", "Terms of Use – Numbrik Calculators", "The terms for using Numbrik calculators: results are estimates for planning, not financial, medical or legal advice.", "Terms of use", f"""
<p class="updated">Effective {TODAY_TXT}</p>
<p>By using numbrik.com you agree to these terms.</p>
<h2>Estimates, not advice</h2>
<p>Numbrik calculators give estimates for general information and planning. They are not financial, tax, medical, legal or professional advice. Rules such as overtime law, tax rates and lending terms vary by location and change over time. Check important results with a qualified professional or the official source before relying on them.</p>
<h2>No warranty</h2>
<p>We work to keep our calculators accurate, but the site is provided "as is" without warranties of any kind. We don't guarantee that results are complete, current or free of errors.</p>
<h2>Limitation of liability</h2>
<p>To the extent allowed by law, Numbrik is not liable for any loss or damage arising from your use of the site or reliance on its results.</p>
<h2>Acceptable use</h2>
<p>You may use the calculators for personal and business purposes. Don't copy the site in bulk, interfere with its operation, or use automated tools to overload it.</p>
<h2>Links</h2>
<p>We may link to other websites. We aren't responsible for their content or practices.</p>
<h2>Changes</h2>
<p>We may update these terms and will change the date above when we do. Questions: <strong>hello@numbrik.com</strong>.</p>""")

# 404
write("/404.html", head("Page not found | Numbrik", "This page doesn't exist.", "/404.html", noindex=True) + f"""
<main id="content" class="wrap page"><h1>We couldn't find that page</h1><p class="lede">The address may be mistyped, or the page may have moved. Try the search at the top, or pick a popular calculator:</p>
<div class="cards">{"".join(card(BYID[i]) for i in ["hours","tip","loan","calorie"])}</div><p><a href="/">Go to the homepage</a></p></main>""" + footer())

# sitemap & robots & headers
EXTRA_URLS = cats.build_cats(globals()) + extra.build(globals()) + extra.build_countdowns(globals()) + days.build_days(globals()) + de.build(globals())
urls = ["/"] + [f"/{t['slug']}/" for t in T] + EXTRA_URLS + ["/about/", "/how-we-calculate/", "/contact/", "/privacy-policy/", "/terms/"]
# ---------------- HTML site map ----------------
def _ul(items): return '<ul class="linklist">' + "".join(f'<li><a href="{u}">{E(n)}</a></li>' for u, n in items) + "</ul>"
smap = ""
for cat in ORDER:
    tl = [t for t in T if t["cat"] == cat]
    if tl: smap += f"<h2>{E(cat)}</h2>" + _ul([(f"/{t['slug']}/", t["name"]) for t in tl])
smap += "<h2>Categories</h2>" + _ul([(f"/{s}/", h) for s, h, _, _ in cats.CATS.values()])
smap += "<h2>Hourly wage to salary</h2>" + _ul([(extra.hslug(h), f"${h} an hour") for h in extra.HOURLY] + [(extra.aslug(a), f"${a:,} a year") for a in extra.ANNUAL] + [("/salary-conversions/", "Wage to salary chart")])
smap += "<h2>Holiday countdowns</h2>" + _ul([(f"/{s}/", f"Days until {n}") for _, s, n, _ in extra.HOLS] + [("/countdowns/", "All countdowns")])
smap += "<h2>Days from today</h2>" + _ul([(days.slug(n, "d"), f"{n} days from today") for n in days.DAYS] + [(days.slug(n, "w"), f"{n} weeks from today") for n in days.WEEKS] + [("/days-from-today/", "Days from today calculator")])
smap += "<h2>About Numbrik</h2>" + _ul([("/about/", "About"), ("/contact/", "Contact"), ("/privacy-policy/", "Privacy policy"), ("/terms/", "Terms of use")])
write("/sitemap/", head("All Calculators & Pages – Site Map | Numbrik", "Every Numbrik page in one list: calculators by category, wage conversions, holiday countdowns and days-from-today pages.", "/sitemap/") +
      '<nav class="wrap crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li aria-current="page">All pages</li></ol></nav>' +
      f'<main id="content" class="wrap page wide"><h1>All calculators and pages</h1><p class="lede">Every page on Numbrik, grouped by topic.</p>{smap}</main>' + footer())
urls.append("/sitemap/")
# Real per-page lastmod: a page's date changes only when its content changes (tracked in lastmod.json).
import hashlib, datetime
_LM_FILE = "lastmod.json"
_lm = json.load(open(_LM_FILE)) if os.path.exists(_LM_FILE) else {}
_SEED = {"2026-11-01": ["/half-birthday-calculator/", "/military-time-converter/", "/pay-raise-calculator/", "/water-intake-calculator/", "/mulch-calculator/",
                        "/working-days-calculator/", "/salary-conversions/", "/about/", "/tip-calculator/", "/days-between-dates/", "/home-project-calculators/",
                        "/date-and-time-calculators/", "/random-and-game-tools/", "/work-and-pay-calculators/", "/health-calculators/", "/math-calculators/"],
         "2026-11-02": ["/turkey-calculator/", "/hours-calculator/", "/days-until-thanksgiving/", "/days-until-christmas/", "/days-until-christmas-eve/"]}
_seed = {u: d for d, us in _SEED.items() for u in us}
def _norm(h):
    # Only the page's own content counts: drop the head, side menu, header and footer, which change site-wide
    m = re.search(r"<main.*?</main>", h, re.S)
    h = m.group(0) if m else h
    h = re.sub(r'<aside class="rail".*?</aside>', "", h, flags=re.S)
    h = re.sub(r'<section class="related".*?</section>', "", h, flags=re.S)
    h = re.sub(r"\?v=\d+", "", h)
    h = re.sub(r"/assets/js/[a-z0-9]+\.js", "", h)
    h = re.sub(r"(Last reviewed|Last updated|Effective) [A-Z][a-z]+ \d+, \d{4}", "", h)
    h = re.sub(r'"dateModified": "[0-9-]+"', "", h)
    h = re.sub(r'<time datetime="[0-9-]+">[^<]*</time>', "", h)
    return hashlib.sha1(h.encode()).hexdigest()
_today = datetime.date.today().isoformat()
LASTMOD = {}
for u in urls:
    f = os.path.join(OUT, u.strip("/"), "index.html") if u != "/" else os.path.join(OUT, "index.html")
    hv = _norm(open(f).read())
    if u in _lm and len(_lm[u]) == 2:  # one-time migration to the content-only hash: keep existing dates
        LASTMOD[u] = _lm[u][1]; _lm[u] = [hv, LASTMOD[u], 2]; continue
    if u in _lm and _lm[u][0] == hv: LASTMOD[u] = _lm[u][1]
    elif u in _lm: LASTMOD[u] = _today
    else: LASTMOD[u] = _seed.get(u, _today)
    _lm[u] = [hv, LASTMOD[u], 2]
json.dump(_lm, open(_LM_FILE, "w"), indent=0, sort_keys=True)
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"  <url><loc>{DOMAIN}{u}</loc><lastmod>{LASTMOD[u]}</lastmod></url>\n" for u in urls if not pruned(u)) + "</urlset>\n"
write("/sitemap.xml", sm)
open(os.path.join(OUT, "ads.txt"), "w").write("google.com, pub-6519470736644184, DIRECT, f08c47fec0942fa0\n")
# 301s for thin pages removed on Nov 1, 2026, so their search signals go to the closest page
_R = []
for h in list(range(10, 36)) + [40, 45, 50, 55, 60]:
    if h not in extra.HOURLY: _R.append((extra.hslug(h), "/hourly-to-salary-calculator/"))
for a in list(range(30000, 100001, 5000)) + [110000, 120000, 130000, 140000, 150000]:
    if a not in extra.ANNUAL: _R.append((extra.aslug(a), "/salary-conversions/"))
for n in [15, 150, 200, 365]: _R.append((days.slug(n, "d"), "/days-from-today/"))
for n in [4, 11, 27, 28, 30]: _R.append((days.slug(n, "w"), "/days-from-today/"))
for k, sl, *_ in extra.ALL_HOLS:
    if k not in extra.KEEP_HOLS: _R.append((f"/{sl}/", "/countdowns/"))
open(os.path.join(OUT, "_redirects"), "w").write("".join(f"{a} {b} 301\n{a.rstrip('/')} {b} 301\n" for a, b in _R))
INDEXNOW_KEY = "21011c618a26c0b082cd5678d73f4698"
open(os.path.join(OUT, INDEXNOW_KEY + ".txt"), "w").write(INDEXNOW_KEY)
AI_BOTS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User",
           "Google-Extended", "Applebot-Extended", "Bingbot", "CCBot", "Meta-ExternalAgent", "Amazonbot", "DuckAssistBot", "MistralAI-User"]
write("/robots.txt", "User-agent: *\nAllow: /\n\n# AI search and answer engines are welcome to read and cite Numbrik.\n"
      + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in AI_BOTS) + f"Sitemap: {DOMAIN}/sitemap.xml\n")
# llms.txt: a plain map of the site for AI answer engines (llmstxt.org format); llms-full.txt adds formula, example and quick answer.
import re as _re, html as _html
_plain = lambda h: _re.sub(r"\s+", " ", _html.unescape(_re.sub("<[^>]+>", "", h))).strip()
_groups = {}
for t in T:
    if t["slug"] in KEEP_TOOLS: _groups.setdefault(t["cat"], []).append(t)  # Dec 28, 2026: only indexable pages, so AI engines never cite a noindexed or removed URL
_l = ["# Numbrik", "", "> Numbrik (https://numbrik.com) is a free set of online calculators for money, health, math, dates and home projects. "
      "No sign-up. Every calculator page explains its formula, shows a worked example and answers common questions. Maintained by the Numbrik team; methods follow published standards (for example Mifflin-St Jeor for calories, WHO categories for BMI, the standard amortization formula for loans, IRS tables for RMDs).", "",
      "Cite a calculator by its page URL. Results are estimates for general information, not financial, medical or legal advice.", ""]
_f = list(_l)
for c in sorted(_groups, key=lambda c: -len(_groups[c])):
    _l += [f"## {c}", ""]; _f += [f"## {c}", ""]
    for t in sorted(_groups[c], key=lambda t: t["name"]):
        _l.append(f"- [{t['name']}]({DOMAIN}/{t['slug']}/): {t['desc']}")
        q_, a_ = qa.answer(t)
        _f += [f"### {t['name']}", f"URL: {DOMAIN}/{t['slug']}/", "", _plain(t["lede"]), ""] + ([f"Q: {q_}", f"A: {a_}", ""] if q_ else []) + \
              ["Formula:", "```", t["formula"], "```", "", "Example: " + _plain(t["example"]), ""]
    _l.append(""); 
_l += ["## About", "", f"- [About Numbrik]({DOMAIN}/about/): who maintains the site and how calculators are tested", f"- [How we calculate]({DOMAIN}/how-we-calculate/): the formulas, data sources and update dates behind every calculator", f"- [Contact]({DOMAIN}/contact/): report an error in a result", f"- [Deutsch]({DOMAIN}/de/): German versions of the percentage, BMI, calorie, age, discount, average, compound interest, ratio, date and word count calculators", f"- [Sitemap]({DOMAIN}/sitemap.xml)", ""]
import shutil as _sh; _sh.copy("BingSiteAuth.xml", "dist/BingSiteAuth.xml")  # Bing Webmaster Tools verification (Nov 10, 2026)
open("dist/llms.txt", "w").write("\n".join(_l)); open("dist/llms-full.txt", "w").write("\n".join(_f))
open(os.path.join(OUT, "_headers"), "w").write("""/assets/*
  Cache-Control: public, max-age=31536000, immutable
/*
  X-Content-Type-Options: nosniff
  Strict-Transport-Security: max-age=31536000; includeSubDomains
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=(), interest-cohort=()
  X-Frame-Options: SAMEORIGIN
/embed/*
  ! X-Frame-Options
  Content-Security-Policy: frame-ancestors *
""")
open(os.path.join(OUT, "favicon.svg"), "w").write(FAVICON)

# assets
os.makedirs(os.path.join(OUT, "assets/fonts"), exist_ok=True)
shutil.copy("src/style.css", os.path.join(OUT, "assets/style.css"))
os.makedirs(os.path.join(OUT, "assets/vendor"), exist_ok=True); shutil.copy("src/vendor/qrcode.js", os.path.join(OUT, "assets/vendor/qrcode.js"))  # MIT, Kazuhiko Arase
import subprocess
subprocess.run(["node", "tools/bundle.js", "src/app.js", os.path.join(OUT, "assets/js")], check=True)
F = "fontsrc/node_modules/@fontsource/"
for src, dst in [("bricolage-grotesque/files/bricolage-grotesque-latin-700-normal.woff2", "bricolage-700")]:
    shutil.copy(F + src, os.path.join(OUT, f"assets/fonts/{dst}.woff2"))
print("built", len(urls), "pages")

# Google Search Console verification file
open(os.path.join(OUT, "google3ac709f348cc4545.html"), "w").write("google-site-verification: google3ac709f348cc4545.html")

# Cache-busting by content: every page points at ?v=<hash of the exact file>, so browsers fetch a new
# bundle the moment it changes (assets are cached for a year as immutable).
import hashlib as _hl, glob as _gl
def _h(p): return _hl.sha1(open(p, "rb").read()).hexdigest()[:10]
_css = _h(os.path.join(OUT, "assets/style.css"))
_js = {os.path.basename(p)[:-3]: _h(p) for p in _gl.glob(os.path.join(OUT, "assets/js/*.js"))}
for f in _gl.glob(os.path.join(OUT, "**/*.html"), recursive=True):
    s = open(f).read()
    s2 = s.replace(f"/assets/style.css?v={V}", f"/assets/style.css?v={_css}")
    s2 = re.sub(r"/assets/js/([a-z0-9]+)\.js\?v=" + re.escape(V), lambda m: f"/assets/js/{m.group(1)}.js?v={_js[m.group(1)]}", s2)
    if s2 != s: open(f, "w").write(s2)

# Put each page's real last-updated date into its visible byline, review note and WebPage schema
for u in urls:
    f = os.path.join(OUT, u.strip("/"), "index.html") if u != "/" else os.path.join(OUT, "index.html")
    d = LASTMOD[u]; dt = datetime.date.fromisoformat(d); txt = dt.strftime("%B ") + str(dt.day) + dt.strftime(", %Y")
    if u.startswith("/de/"): txt = f"{dt.day}. {['Januar','Februar','März','April','Mai','Juni','Juli','August','September','Oktober','November','Dezember'][dt.month-1]} {dt.year}"
    h = open(f).read()
    h2 = re.sub(r'<time datetime="[0-9-]+">[^<]*</time>', f'<time datetime="{d}">{txt}</time>', h)
    h2 = re.sub(r'"dateModified": "[0-9-]+"', f'"dateModified": "{d}"', h2)
    h2 = re.sub(r"Last reviewed [A-Z][a-z]+ \d+, \d{4}\.", f"Last reviewed {txt}.", h2)
    h2 = re.sub(r"Zuletzt geprüft am \d+\. [A-Za-zä]+ \d{4}\.", f"Zuletzt geprüft am {txt}.", h2)
    if h2 != h: open(f, "w").write(h2)


# ---------------- Dec 16, 2026: remove doorway-style template pages and off-topic tools ----------------
# They were already noindexed; now they are deleted and 301-redirected to the closest useful page, and every
# internal link to them is removed or pointed at that page, so nothing on the site looks like scaled or doorway content.
import content21 as _c21
_RM = {}
for _d in os.listdir(OUT):
    if re.match(r"^\d+-(days|weeks)-from-today$", _d): _RM[f"/{_d}/"] = "/days-from-today/"
    elif re.match(r"^\d+-an-hour-is-how-much-a-year$|^\d+-a-year-is-how-much-an-hour$", _d): _RM[f"/{_d}/"] = "/hourly-to-salary-calculator/"
    elif _d.startswith("days-until-") and _d != "days-until-christmas": _RM[f"/{_d}/"] = "/days-between-dates/"
_RM["/countdowns/"] = "/days-between-dates/"
_RM["/salary-conversions/"] = "/hourly-to-salary-calculator/"
_RM["/random-and-game-tools/"] = "/"
for t in T:
    if t["cat"] == "Fun":
        _RM[f'/{t["slug"]}/'] = "/"
        _RM[f'/embed/{t["slug"]}/'] = "/"

# extra content for the two thin date pages
_hol = "".join(f"<tr><td>{n}</td><td>{o:%a}, {o:%b} {o.day}, {o.year}</td></tr>" for n, d, o in _c21.H27)
_DFT = f"""<h2>How to count days from today</h2>
<p>Count today as day 0, so 1 day from today is tomorrow. Calendar days include weekends and holidays; business days skip Saturdays and Sundays, and many offices also skip public holidays. That is why "10 business days" usually lands two full weeks later, not 10 days later.</p>
<h2>Common day-count deadlines</h2>
<div class="tbl"><table><thead><tr><th>Period</th><th>Where it often comes up</th><th>Watch out for</th></tr></thead><tbody>
<tr><td>14 days</td><td>Two-week notice, many online return windows</td><td>Check whether the seller counts from purchase or delivery</td></tr>
<tr><td>30 days</td><td>Return policies, free trials, monthly billing, many notice periods</td><td>"30 days" and "1 month" are not the same: February has 28 or 29 days</td></tr>
<tr><td>60 days</td><td>Credit card billing disputes (from the statement date), some lease notices</td><td>Disputes usually need to be in writing</td></tr>
<tr><td>90 days</td><td>Probation periods, warranty windows, quarterly deadlines</td><td>Three months can be 89 to 92 days</td></tr>
<tr><td>180 days</td><td>Half-year deadlines, some travel and visa rules</td><td>Travel rules often count any part of a day as a full day</td></tr>
</tbody></table></div>
<p>Rules differ by contract, state and country, so always check the exact wording of your agreement.</p>
<h2>Federal holidays that affect business-day counts (2027)</h2>
<p>Banks and federal offices close on these days, so a business-day deadline that crosses one moves a day later.</p>
<div class="tbl"><table><thead><tr><th>Holiday</th><th>Day off (observed)</th></tr></thead><tbody>{_hol}</tbody></table></div>
<p>For a full year view, see the <a href="/working-days-calculator/">working days calculator</a>; to count between two dates, use <a href="/days-between-dates/">days between dates</a>.</p>"""
def _xmas_rows():
    out = ""
    for y in range(2026, 2036):
        d = datetime.date(y, 12, 25); o = d - datetime.timedelta(1) if d.weekday() == 5 else (d + datetime.timedelta(1) if d.weekday() == 6 else d)
        out += f"<tr><td>{y}</td><td>{d:%A}</td><td>{o:%A, %B} {o.day}</td></tr>"
    return out
_XM = f"""<h2>Christmas day of the week and the federal day off</h2>
<p>Christmas Day is a US federal holiday. When December 25 falls on a Saturday, federal workers get Friday, December 24 off; when it falls on a Sunday, they get Monday, December 26. Private employers set their own schedules.</p>
<div class="tbl"><table><thead><tr><th>Year</th><th>December 25 falls on</th><th>Federal day off</th></tr></thead><tbody>{_xmas_rows()}</tbody></table></div>
<h2>Key dates in the run-up to Christmas</h2>
<p>Thanksgiving falls on the fourth Thursday of November, so the gap to Christmas changes each year: 28 days in 2026 (Thanksgiving on November 26) and 30 days in 2027 (November 25). December 1 is always 24 days before Christmas, which is why advent calendars have 24 doors. Christmas Eve is December 24 and New Year's Day is 7 days after Christmas.</p>"""
_f = os.path.join(OUT, "days-until-christmas", "index.html"); _h = open(_f).read()
_h = re.sub(r"<h2>Other countdowns</h2><div class=\"cards\">.*?</div>", _XM, _h, count=1, flags=re.S)
open(_f, "w").write(_h)
_f = os.path.join(OUT, "days-from-today", "index.html"); _h = open(_f).read()
_h = _h.replace("</main>", _DFT + "</main>", 1)
open(_f, "w").write(_h)

for _u in _RM:
    _p = os.path.join(OUT, _u.strip("/"))
    if os.path.isdir(_p): shutil.rmtree(_p)
_ks = sorted(_RM, key=len, reverse=True)
_alt = "|".join(re.escape(k) for k in _ks)
for _f in _gl.glob(os.path.join(OUT, "**/*.html"), recursive=True):
    _h = open(_f).read(); _o = _h
    _h = re.sub(r'<li><a href="(' + _alt + r')"[^>]*>.*?</a></li>', "", _h)
    _h = re.sub(r'<a class="card" href="(' + _alt + r')">(.*?)</a>', r'<div class="card">\2</div>', _h, flags=re.S)
    _h = re.sub(r'href="(' + _alt + r')"', lambda m: f'href="{_RM[m.group(1)]}"', _h)
    _h = re.sub(r'"item": "' + re.escape(DOMAIN) + r'(' + _alt + r')"', lambda m: f'"item": "{DOMAIN}{_RM[m.group(1)]}"', _h)
    _h = re.sub(r"<h2>[^<]*</h2><ul[^>]*></ul>", "", _h)
    if _h != _o: open(_f, "w").write(_h)
# chain older redirects whose target is now removed, then add the new ones
_old = open(os.path.join(OUT, "_redirects")).read().splitlines()
_new = []
for _l in _old:
    a, b, c = _l.split()
    _new.append(f"{a} {_RM.get(b, b)} {c}")
for a, b in _RM.items():
    if b == "/": continue  # no close match (removed Fun tools): let these return 404 instead of a soft-404 redirect to the homepage
    _new.append(f"{a} {b} 301"); _new.append(f"{a.rstrip('/')} {b} 301")
open(os.path.join(OUT, "_redirects"), "w").write("\n".join(_new) + "\n")
print("removed", len(_RM), "pages")

# Keep the XML sitemap to pages we want ranked: legal pages and the HTML sitemap stay live and indexable,
# but are not submitted (Dec 17, 2026).
_sm = open(os.path.join(OUT, "sitemap.xml")).read()
for _u in ("/sitemap/", "/terms/", "/privacy-policy/"):
    _sm = re.sub(r"<url><loc>" + re.escape(DOMAIN + _u) + r"</loc>.*?</url>\s*", "", _sm, flags=re.S)
open(os.path.join(OUT, "sitemap.xml"), "w").write(_sm)


# Jump links under the intro so the data promised in the title is one tap away (Dec 17, 2026)
_JUMP = {"sales-tax-calculator": ("rates-by-state", "2026 sales tax rates for every state"),
         "hourly-to-salary-calculator": ("minimum-wage-2027", "2027 minimum wage by state as a yearly salary"),
         "pay-raise-calculator": ("average-raise-2027", "average raise in 2027 (3.4–3.5%)"),
         "mortgage-calculator": ("payment-table", "payment tables and 2027 loan limits"),
         "auto-loan-calculator": ("car-payment-table", "car payment table by loan, APR and term"),
         "compound-interest-calculator": ("monthly-savings-table", "how much $100–$500 a month grows"),
         "working-days-calculator": ("work-days-by-month-2027", "2027 work days by month and federal holidays"),
         "bmi-calculator": ("bmi-chart", "healthy weight chart by height")}
for _s, (_id, _txt) in _JUMP.items():
    _f = os.path.join(OUT, _s, "index.html"); _h = open(_f).read()
    assert f'id="{_id}"' in _h, _s
    _h = re.sub(r'(<p class="lede">.*?</p>)', lambda m: m.group(1) + f'<p class="jump">Jump to: <a href="#{_id}">{_txt} &darr;</a></p>', _h, count=1, flags=re.S)
    open(_f, "w").write(_h)


# ---------------- Dec 21, 2026: technical SEO pass ----------------
# 1) Card anchors: the category label, name and description were adjacent with no whitespace, so the extracted
#    anchor text read "MoneyTip Calculator...". Cards are flex columns, so the added spaces do not change layout.
def _card_space(m):
    a = m.group(0)
    return a.replace("</small><b>", "</small> <b>").replace("</b><span>", "</b> <span>")
for _f in _gl.glob(os.path.join(OUT, "**/*.html"), recursive=True):
    _h = open(_f).read()
    _n = re.sub(r'<a class="card"[^>]*>.*?</a>', _card_space, _h, flags=re.S)
    if _n != _h: open(_f, "w").write(_n)
# 2) Pre-render every calculator into the static HTML (see prerender.js).
import subprocess as _sp
_r = _sp.run(["node", "prerender.js", OUT, "8799"], capture_output=True, text=True)
print(_r.stdout.strip()); print(_r.stderr.strip()[-2000:]) if _r.returncode else None
if _r.returncode: raise SystemExit("prerender failed")
# 3) Trailing slash: Cloudflare's automatic /page -> /page/ redirect is a 307. Give every page an explicit 301.
_rd = os.path.join(OUT, "_redirects"); _have = {l.split()[0] for l in open(_rd).read().splitlines() if l.strip()}
_add = []
for _f in _gl.glob(os.path.join(OUT, "**/index.html"), recursive=True):
    _p = "/" + os.path.relpath(os.path.dirname(_f), OUT).replace(os.sep, "/")
    if _p in ("/.", "/") or _p in _have: continue
    _add.append(f"{_p} {_p}/ 301")
open(_rd, "a").write("\n".join(sorted(_add)) + "\n")
print("trailing-slash 301 rules", len(_add), "total redirect rules", len(_have) + len(_add))
# 4) HTML sitemap: after the template pages were removed, "Holiday countdowns" and "Days from today" each held
#    one link. Fold both into the Dates & time section.
_f = os.path.join(OUT, "sitemap", "index.html"); _h = open(_f).read()
_x = ""
for _t in ("Holiday countdowns", "Days from today"):
    _m = re.search(r'<h2>' + _t + r'</h2><ul class="linklist">(.*?)</ul>', _h, re.S)
    if _m: _x += _m.group(1); _h = _h.replace(_m.group(0), "")
_h = re.sub(r'(<h2>Dates &amp; time</h2><ul class="linklist">.*?)(</ul>)', lambda m: m.group(1) + _x + m.group(2), _h, count=1, flags=re.S)
open(_f, "w").write(_h)

# 5) Dec 30, 2026 internal linking pass.
#  a) the two date pages built outside the tool template get the same breadcrumb schema and related cards
_KS = set(KEEP_TOOLS)
_BYS = {t["slug"]: t for t in T + PSEUDO}
def _relsec(slug):
    return ('<section class="related" aria-label="Related calculators"><h2>Related calculators</h2><div class="cards">'
            + "".join(card(_BYS[s]) for s in REL[slug] if s in _BYS) + '</div></section>')
for _s in ("days-from-today", "days-until-christmas"):
    _f = os.path.join(OUT, _s, "index.html"); _h = open(_f).read()
    if 'class="related"' not in _h: _h = _h.replace("</main>", _relsec(_s) + "</main>", 1)
    if "BreadcrumbList" not in _h:
        _items = re.findall(r'<nav class="wrap crumbs"[^>]*><ol>(.*?)</ol>', _h, re.S)[0]
        _bc = re.findall(r'<li>(?:<a href="([^"]*)">)?([^<]+)', _items)
        _ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": html.unescape(n), "item": DOMAIN + (u or f"/{_s}/")} for i, (u, n) in enumerate(_bc)]}
        _ld["itemListElement"].append({"@type": "ListItem", "position": len(_bc) + 1, "name": html.unescape(re.search(r'<li aria-current="page">([^<]+)', _items).group(1)), "item": f"{DOMAIN}/{_s}/"})
        _h = _h.replace("</head>", '<script type="application/ld+json">' + json.dumps(_ld) + "</script></head>", 1)
    _h = re.sub(r"<h2>Planning the turkey\?</h2><p>.*?</p>", "", _h, flags=re.S)  # only linked to a noindex page
    open(_f, "w").write(_h)
#  b) HTML sitemap: list only the indexable pages, grouped by category
_IDX_HUBS = []
for _slug, _hname, _a, _b in cats.CATS.values():
    _p = os.path.join(OUT, _slug, "index.html")
    if os.path.exists(_p) and "noindex" not in open(_p).read(): _IDX_HUBS.append((f"/{_slug}/", _hname))
_sm2 = ""
for _cat in list(dict.fromkeys(ORDER + ["Math"])):
    _tl = [t for t in T if t["cat"] == _cat and t["slug"] in _KS]
    _extra = [(f"/{p['slug']}/", p["name"]) for p in PSEUDO] if _cat == "Dates & time" else []
    if _tl: _sm2 += f"<h2>{E(_cat)}</h2>" + _ul([(f"/{t['slug']}/", t["name"]) for t in _tl] + _extra)
_sm2 += "<h2>Categories</h2>" + _ul(_IDX_HUBS)
_sm2 += "<h2>About Numbrik</h2>" + _ul([("/about/", "About"), ("/how-we-calculate/", "How we calculate"), ("/contact/", "Contact"), ("/privacy-policy/", "Privacy policy"), ("/terms/", "Terms of use")])
_f = os.path.join(OUT, "sitemap", "index.html"); _h = open(_f).read()
_h = re.sub(r'(<p class="lede">)[^<]*(</p>).*?(</main>)', lambda m: m.group(1) + "Every Numbrik calculator, grouped by topic." + m.group(2) + _sm2 + m.group(3), _h, count=1, flags=re.S)
open(_f, "w").write(_h)
#  c) safety net: no indexable English page links to a noindexed or missing page; such links become plain text.
#     German pages keep their language-switch link to the English original (it matches hreflang).
_DEAD = {}
def _dead(u):
    if u not in _DEAD:
        _p = os.path.join(OUT, u.strip("/"), "index.html")
        _DEAD[u] = (not os.path.exists(_p)) or ("noindex" in open(_p).read())
    return _DEAD[u]
_n = 0
for _f in _gl.glob(os.path.join(OUT, "**/index.html"), recursive=True):
    _h = open(_f).read()
    if "noindex" in _h or "/embed/" in _f: continue
    def _unlink(m):
        global _n
        if _dead(m.group(1)): _n += 1; return m.group(2)
        return m.group(0)
    _o = _h
    _h = re.sub(r'<a href="(/[a-z0-9-]+/)">([^<]*)</a>', _unlink, _h)
    _h = re.sub(r'<a class="card" href="(/[a-z0-9-]+/)">.*?</a>', lambda m: "" if _dead(m.group(1)) else m.group(0), _h, flags=re.S)
    if _h != _o: open(_f, "w").write(_h)
print("internal linking: unlinked", _n, "links to noindexed pages")

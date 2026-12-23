#!/usr/bin/env python3
"""Generate static Jujutsu Civilization wiki pages (original copy, mirrored IA)."""

from __future__ import annotations

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
# Change this if the purchased domain differs.
SITE = "https://jujutsucivilization.online"
BRAND = "Jujutsu Civ Hub"
BRAND_SHORT = "Jujutsu Civ Hub"
UPDATED = "2026-12-23"

NAV = [
    ("/codes/", "Codes"),
    ("/survival/", "Survival"),
    ("/schools/", "Schools"),
    ("/combat/", "Combat"),
    ("/life/", "Life"),
    ("/community/", "Community"),
    ("/updates/", "Updates"),
]

CODES = [
    ("10SHADOW", "15 Pick Rerolls", "active", "2026-12-21"),
    ("1KLIKES", "5 Pick Rerolls", "active", "2026-12-21"),
    ("700CCU", "20 Gene Rerolls", "active", "2026-12-21"),
    ("RIKA", "35 Gene Rerolls", "active", "2026-12-21"),
]


def abs_url(path: str) -> str:
    if path == "/":
        return SITE + "/"
    return SITE + path.rstrip("/") + "/"


def nav_html(active: str | None) -> str:
    desk = []
    mob = []
    for href, label in NAV:
        cur = ' aria-current="page"' if active == href else ""
        desk.append(f'<a href="{href}"{cur}>{escape(label)}</a>')
        mob.append(f'<a href="{href}"{cur}>{escape(label)}</a>')
    return (
        f'<nav class="nav-desktop" aria-label="Primary">{"".join(desk)}</nav>'
        f'<button class="nav-toggle" type="button" data-nav-toggle aria-expanded="false" aria-controls="mobile-nav">Menu</button>'
        f'<div class="header-right" aria-hidden="true"></div>'
    ), f'<nav id="mobile-nav" class="nav-mobile" data-nav-mobile aria-label="Mobile">{"".join(mob)}</nav>'


def breadcrumbs(items: list[tuple[str, str]]) -> str:
    parts = ['<nav class="breadcrumbs" aria-label="Breadcrumb">']
    for i, (href, label) in enumerate(items):
        if i:
            parts.append("<span>/</span>")
        if i == len(items) - 1:
            parts.append(f"<span>{escape(label)}</span>")
        else:
            parts.append(f'<a href="{href}">{escape(label)}</a>')
    parts.append("</nav>")
    return "".join(parts)


def ad(kind: str = "leader") -> str:
    return f'<aside class="ad-slot {kind}" aria-hidden="true">Advertisement</aside>'


def code_table() -> str:
    rows = []
    for code, reward, status, checked in CODES:
        badge = (
            '<span class="badge badge-ok">Active</span>'
            if status == "active"
            else '<span class="badge badge-off">Expired</span>'
        )
        rows.append(
            f"""<tr>
<td><div class="code-row"><span class="code-pill">{escape(code)}</span>
<button class="btn" type="button" data-copy="{escape(code)}">Copy</button></div></td>
<td>{escape(reward)}</td>
<td>{badge}</td>
<td>{escape(checked)}</td>
</tr>"""
        )
    return (
        '<div class="table-wrap"><table><thead><tr>'
        "<th>Code</th><th>Reward</th><th>Status</th><th>Checked</th>"
        "</tr></thead><tbody>"
        + "".join(rows)
        + "</tbody></table></div>"
    )


def code_cards() -> str:
    cards = []
    for code, reward, status, checked in CODES:
        badge = (
            '<span class="badge badge-ok">Reported active</span>'
            if status == "active"
            else '<span class="badge badge-off">Expired</span>'
        )
        cards.append(
            f"""<div class="panel">
<div class="code-row" style="margin-bottom:.75rem">
<span class="code-pill">{escape(code)}</span>
<button class="btn btn-primary" type="button" data-copy="{escape(code)}">Copy code</button>
</div>
<p style="margin:0 0 .5rem">{escape(reward)}</p>
<div style="display:flex;gap:.5rem;flex-wrap:wrap;align-items:center">{badge}
<span style="font-size:.78rem;color:var(--faint)">Source checked {escape(checked)}</span></div>
</div>"""
        )
    return '<div class="grid grid-2">' + "".join(cards) + "</div>"


def related(links: list[tuple[str, str]]) -> str:
    items = "".join(
        f'<a class="card" href="{href}"><h3>{escape(title)}</h3><p class="meta">Continue reading</p></a>'
        for href, title in links
    )
    return f'<section class="section"><h2>Related guides</h2><div class="grid grid-2">{items}</div></section>'


def page(
    *,
    path: str,
    title: str,
    description: str,
    active_nav: str | None,
    body: str,
    crumbs: list[tuple[str, str]] | None = None,
    json_ld: str | None = None,
) -> str:
    desk, mob = nav_html(active_nav)
    crumb = breadcrumbs(crumbs) if crumbs else ""
    ld = f'<script type="application/ld+json">{json_ld}</script>' if json_ld else ""
    canonical = abs_url(path)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="index,follow">
<meta name="theme-color" content="#061018">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{escape(BRAND)}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/images/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{escape(title)}">
<meta name="twitter:description" content="{escape(description)}">
<meta name="twitter:image" content="{SITE}/images/og.png">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,550;9..144,650&family=Sora:wght@400;550;650;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">
{ld}
</head>
<body>
<a class="skip" href="#main-content">Skip to main content</a>
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="/" aria-label="{escape(BRAND)}">
      <img class="brand-mark" src="/images/icon.png" width="36" height="36" alt="" />
      <span class="brand-name">{escape(BRAND_SHORT)}</span>
    </a>
    {desk}
  </div>
  {mob}
</header>
<main id="main-content" class="wrap">
{crumb}
{body}
</main>
<footer class="site-footer">
  <div class="footer-inner">
    <nav class="footer-nav" aria-label="Footer">
      <a href="/codes/">Codes</a>
      <a href="/survival/">Survival</a>
      <a href="/schools/">Schools</a>
      <a href="/combat/">Combat</a>
      <a href="/life/">Life</a>
      <a href="/community/">Community</a>
      <a href="/updates/">Updates</a>
      <a href="/privacy-policy/">Privacy</a>
      <a href="/terms-of-service/">Terms</a>
    </nav>
    <p class="disclaimer">{escape(BRAND)} is an unofficial fan resource for the Roblox experience Jujutsu Civilization. Not affiliated with Roblox Corporation or the game developers. Game details change; always verify codes and mechanics in-game.</p>
    <p>© 2026 {escape(BRAND)}</p>
  </div>
</footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
"""


# ---------- Content pages ----------

def home() -> str:
    body = f"""
<section class="hero">
  <img class="hero-media" src="/images/hero.png" width="768" height="432" alt="Jujutsu Civilization on Roblox — official game thumbnail" fetchpriority="high" />
  <div class="hero-copy">
    <div class="eyebrow">Roblox · Jujutsu Kaisen–inspired survival RPG</div>
    <h1>Jujutsu Civilization Codes</h1>
    <p class="lede">Working <strong>Jujutsu Civilization codes</strong>, clan guides, tier lists, and first-life routes. Found a school, inherit a cursed technique, and keep the village standing when rivals hit the gate.</p>
    <div class="stats">
      <span class="chip">Codes updated {UPDATED}</span>
      <span class="chip">Gene &amp; Pick Rerolls</span>
      <span class="chip">Clan tier list</span>
      <span class="chip">Village building</span>
    </div>
  </div>
</section>
{ad()}
<section class="section">
  <div class="section-head"><h2>Active codes</h2><a href="/codes/">Full codes list →</a></div>
  {code_cards()}
</section>
<section class="section">
  <h2>What is Jujutsu Civilization?</h2>
  <p>Jujutsu Civilization is a Roblox open-world survival RPG where settlements outlive individual characters. You gather, craft, raise walls, take a job, and fight with clan-linked cursed techniques. When a life ends, the next birth can land you back in the same school — with a new technique roll waiting.</p>
  <div class="grid grid-3" style="margin-top:1rem">
    <div class="panel"><h3>Platform</h3><p>Roblox</p></div>
    <div class="panel"><h3>Loop</h3><p>Gather → build → train → die → inherit</p></div>
    <div class="panel"><h3>Landmark</h3><p>Town Hall anchors every school</p></div>
  </div>
</section>
<section class="section">
  <h2>Your first life</h2>
  <div class="steps">
    <div class="step"><div><h3>Chop wood</h3><p>Stock the first resource every new settlement burns through.</p></div></div>
    <div class="step"><div><h3>Mine stone</h3><p>Pair stone with wood so tools and walls can start.</p></div></div>
    <div class="step"><div><h3>Craft opening tools</h3><p>Turn raw piles into the kit that speeds every later gather.</p></div></div>
    <div class="step"><div><h3>Raise walls early</h3><p>Rival schools arrive at the gate — defense before vanity builds.</p></div></div>
  </div>
</section>
<section class="section">
  <h2>Death and the next life</h2>
  <div class="steps">
    <div class="step"><div><h3>A life ends</h3><p>That character is done, but the village they helped raise can remain.</p></div></div>
    <div class="step"><div><h3>Birth resets the sheet</h3><p>You return as a new character with a fresh start.</p></div></div>
    <div class="step"><div><h3>Clan + technique assigned</h3><p>Family identity and fighting kit arrive together at birth.</p></div></div>
    <div class="step"><div><h3>Grow, then pass traits on</h3><p>Age up, start a family, and push multipliers into the next generation.</p></div></div>
  </div>
</section>
{ad("rect")}
<section class="section">
  <h2>In-game look</h2>
  <div class="shot-strip">
    <figure class="shot-frame"><img src="/images/shot-village.jpg" width="960" height="540" alt="Walled school village at night" loading="lazy" /><figcaption>School village &amp; walls</figcaption></figure>
    <figure class="shot-frame"><img src="/images/shot-combat.jpg" width="960" height="540" alt="Cursed technique combat" loading="lazy" /><figcaption>Cursed technique combat</figcaption></figure>
    <figure class="shot-frame"><img src="/images/shot-gather.jpg" width="960" height="540" alt="Gathering wood and ore" loading="lazy" /><figcaption>Gathering &amp; crafting</figcaption></figure>
    <figure class="shot-frame"><img src="/images/shot-clan.jpg" width="960" height="540" alt="Clan life at the Town Hall" loading="lazy" /><figcaption>Clan life at Town Hall</figcaption></figure>
  </div>
</section>
<section class="section">
  <h2>Explore the hub</h2>
  <div class="grid grid-3 hub-list">
    <a class="card card-media" href="/codes/"><img class="card-thumb" src="/images/icon.png" width="512" height="512" alt="" loading="lazy" /><div class="card-body"><h3>Codes</h3><p>Working Gene and Pick Reroll codes, redeem steps, and expired archive.</p><p class="meta">Codes</p></div></a>
    <a class="card card-media" href="/survival/"><img class="card-thumb" src="/images/shot-gather.jpg" width="960" height="540" alt="" loading="lazy" /><div class="card-body"><h3>Survival</h3><p>Wood, stone, crafting loops, and the beginner route that keeps a school alive.</p><p class="meta">Survival</p></div></a>
    <a class="card card-media" href="/schools/"><img class="card-thumb" src="/images/shot-village.jpg" width="960" height="540" alt="" loading="lazy" /><div class="card-body"><h3>Schools</h3><p>Founding, Town Hall placement, jobs, walls, and village growth.</p><p class="meta">Schools</p></div></a>
    <a class="card card-media" href="/combat/"><img class="card-thumb" src="/images/shot-combat.jpg" width="960" height="540" alt="" loading="lazy" /><div class="card-body"><h3>Combat</h3><p>Technique training, school fights, signature kits, and the live tier list.</p><p class="meta">Combat</p></div></a>
    <a class="card card-media" href="/life/"><img class="card-thumb" src="/images/shot-clan.jpg" width="960" height="540" alt="" loading="lazy" /><div class="card-body"><h3>Life</h3><p>Clans, traits, growing up, families, and what happens after death.</p><p class="meta">Life</p></div></a>
    <a class="card card-media" href="/community/"><img class="card-thumb" src="/images/hero.png" width="768" height="432" alt="" loading="lazy" /><div class="card-body"><h3>Community</h3><p>Official Roblox page, group, and places to catch new codes first.</p><p class="meta">Community</p></div></a>
  </div>
</section>
<section class="section faq">
  <h2>Frequently asked questions</h2>
  <details open>
    <summary>How do I redeem codes?</summary>
    <p>Join the game's Roblox community and like the experience, open the Main Menu, use the Code button on the left, then paste a working code. <a href="/codes/">Open codes</a></p>
  </details>
  <details>
    <summary>What should I do first?</summary>
    <p>Join or found a school, then run wood → stone → tools → walls before rival raids. <a href="/survival/jujutsu-civilization-beginner-guide/">Beginner guide</a></p>
  </details>
  <details>
    <summary>How do I start a school?</summary>
    <p>Founders place the Town Hall and name the village; born-in players skip both choices. <a href="/schools/jujutsu-civilization-how-to-start-a-school/">How to start a school</a></p>
  </details>
  <details>
    <summary>What happens when you die?</summary>
    <p>That life ends and a new birth begins — often tied to a clan technique, sometimes back in a village you helped build. <a href="/life/jujutsu-civilization-what-happens-when-you-die/">Death explained</a></p>
  </details>
</section>
<div class="cta-band">
  <div>
    <h2>Need the best rolls?</h2>
    <p>Check the tier list, then spend Gene and Pick Rerolls before you lock the next life.</p>
  </div>
  <a class="btn btn-primary" href="/combat/jujutsu-civilization-tier-list/">Open tier list</a>
</div>
"""
    ld = (
        '{"@context":"https://schema.org","@type":"WebSite","name":"%s","url":"%s/",'
        '"potentialAction":{"@type":"SearchAction","target":"%s/?q={search_term_string}","query-input":"required name=search_term_string"}}'
        % (BRAND, SITE, SITE)
    )
    return page(
        path="/",
        title="Jujutsu Civilization Codes",
        description="Active Jujutsu Civilization codes for Roblox plus clan guides, tier list, and survival routes.",
        active_nav=None,
        body=body,
        json_ld=ld,
    )


def codes_page() -> str:
    body = f"""
<section class="hero" style="min-height:240px">
  <img class="hero-media" src="/images/hero.png" width="768" height="432" alt="Jujutsu Civilization Roblox thumbnail" />
  <div class="hero-copy">
    <p class="updated" style="color:var(--muted)">Last updated: {UPDATED}</p>
    <h1>Jujutsu Civilization Codes</h1>
    <p class="lede">All working <strong>Jujutsu Civilization codes</strong> right now — Gene Reroll and Pick Reroll rewards, redeem steps, and an expired archive.</p>
  </div>
</section>
{ad()}
<section class="section">
  <h2>Quick answer</h2>
  <div class="quick"><p style="margin:0"><strong>Looking for Jujutsu Civilization codes?</strong> They grant free Gene Rerolls and Pick Rerolls spent before a new life. Join the Roblox community, like the game, then use the Main Menu Code button. New codes usually drop on milestones and Discord.</p></div>
</section>
<section class="section">
  <h2>All working Jujutsu Civilization codes</h2>
  {code_cards()}
  <div style="margin-top:1rem">{code_table()}</div>
</section>
<section class="section">
  <h2>Code list snapshot</h2>
  <div class="grid grid-2">
    <div class="panel"><h3>Status</h3><p>{len(CODES)} codes reported working · 0 listed expired</p></div>
    <div class="panel"><h3>Last cross-check</h3><p>2026-12-21 against public code roundups</p></div>
  </div>
  <p style="margin-top:1rem">Claim rerolls before you commit a new life — Gene changes the broad trait pool, Pick targets a single entry. Neither action can be undone.</p>
</section>
<section class="section">
  <h2>Expired codes</h2>
  <div class="panel"><p style="margin:0">No expired codes archived yet. When a code stops redeeming, it moves here instead of vanishing.</p></div>
</section>
<section class="section" id="redeem">
  <h2>How to redeem</h2>
  <ol>
    <li>Join the official Roblox community for the game and like the experience.</li>
    <li>Launch Jujutsu Civilization and open the Main Menu.</li>
    <li>Select the Code control on the left side of the screen.</li>
    <li>Enter a code from the active table and collect the rerolls.</li>
  </ol>
</section>
<section class="section">
  <h2>Where new codes appear</h2>
  <p>Developers usually post milestone codes on Discord and the Roblox community page. This hub refreshes the table when those drops are confirmed elsewhere. <a href="/community/">Community links</a></p>
</section>
{related([
    ("/life/jujutsu-civilization-traits/", "Traits &amp; rerolls"),
    ("/combat/jujutsu-civilization-tier-list/", "Tier list"),
    ("/life/jujutsu-civilization-life-cycle/", "Life cycle"),
])}
"""
    return page(
        path="/codes/",
        title="Jujutsu Civilization Codes",
        description="Active Jujutsu Civilization codes list with Gene and Pick Reroll rewards, how to redeem, and expired codes.",
        active_nav="/codes/",
        body=body,
        crumbs=[("/", "Home"), ("/codes/", "Codes")],
    )


HUB_COVERS = {
    "survival": "/images/shot-gather.jpg",
    "schools": "/images/shot-village.jpg",
    "combat": "/images/shot-combat.jpg",
    "life": "/images/shot-clan.jpg",
}


def hub(slug: str, title: str, blurb: str, articles: list[tuple[str, str, str]], nav: str) -> str:
    cover = HUB_COVERS.get(slug, "/images/hero.png")
    cards = "".join(
        f'<a class="card" href="{href}"><h3>{escape(t)}</h3><p>{escape(d)}</p><p class="meta">Guide</p></a>'
        for href, t, d in articles
    )
    body = f"""
<section class="hero" style="min-height:240px">
  <img class="hero-media" src="{cover}" width="960" height="540" alt="" />
  <div class="hero-copy">
    <h1>{escape(title)}</h1>
    <p class="lede">{escape(blurb)}</p>
  </div>
</section>
{ad()}
<section class="section">
  <h2>Articles and guides</h2>
  <div class="grid grid-2 hub-list">{cards}</div>
</section>
"""
    return page(
        path=f"/{slug}/",
        title=f"Jujutsu Civilization {title} Guides",
        description=blurb,
        active_nav=nav,
        body=body,
        crumbs=[("/", "Home"), (f"/{slug}/", title)],
    )


def article(
    *,
    path: str,
    nav: str,
    crumbs: list[tuple[str, str]],
    title: str,
    description: str,
    h1: str,
    sections: list[tuple[str, str]],
    related_links: list[tuple[str, str]],
) -> str:
    toc_items = "".join(
        f'<li><a href="#{sid}">{escape(label)}</a></li>' for sid, label, *_ in [(s[0], s[0].replace("-", " ").title()) for s in []] 
    )
    # rebuild toc properly
    toc = []
    blocks = []
    for i, (heading, html) in enumerate(sections):
        sid = f"s{i+1}"
        toc.append(f'<li><a href="#{sid}">{escape(heading)}</a></li>')
        blocks.append(f'<section class="section" id="{sid}"><h2>{escape(heading)}</h2>{html}</section>')
    body = f"""
<p class="updated">Updated {UPDATED}</p>
<h1>{escape(h1)}</h1>
<p class="lede">{escape(description)}</p>
{ad()}
<div class="layout-article">
  <div>
    {"".join(blocks)}
    {related(related_links)}
  </div>
  <aside class="toc" aria-label="On this page">
    <h2>On this page</h2>
    <ol>{"".join(toc)}</ol>
  </aside>
</div>
"""
    return page(
        path=path,
        title=title,
        description=description,
        active_nav=nav,
        body=body,
        crumbs=crumbs,
    )


# Article content (original)
ARTICLES: dict[str, dict] = {}


def register_articles():
    ARTICLES["/survival/jujutsu-civilization-beginner-guide/"] = dict(
        nav="/survival/",
        crumbs=[("/", "Home"), ("/survival/", "Survival"), ("#", "Beginner guide")],
        title="Jujutsu Civilization Beginner Guide: First Life Route",
        description="A practical first-life route for Jujutsu Civilization: gather, craft, wall up, and survive until your school can fight back.",
        h1="Jujutsu Civilization Beginner Guide: Survive Your First Life",
        sections=[
            ("Open with a school", "<p>Either found your own school or join one already standing. Founders spend the first minutes on Town Hall placement and naming; born-in players can jump straight into gathering.</p>"),
            ("The four-step opening", "<ol><li>Chop wood as the advertised first gather.</li><li>Mine stone so crafting is not starved.</li><li>Craft your first tools to speed every later loop.</li><li>Get walls up before rival schools pressure the gate.</li></ol>"),
            ("What to ignore early", "<p>Skip vanity builds and late combat trees until food, tools, and a closed perimeter exist. A flashy technique does not save an open village.</p>"),
            ("After the walls stand", "<p>Take a job, learn where ore piles sit, and start training the cursed technique shown on your Me tab. Use codes for rerolls only when you are ready to start a new life.</p>"),
        ],
        related_links=[
            ("/survival/jujutsu-civilization-gathering-and-crafting/", "Gathering &amp; crafting"),
            ("/schools/jujutsu-civilization-how-to-build-walls/", "How to build walls"),
            ("/codes/", "Codes"),
        ],
    )
    ARTICLES["/survival/jujutsu-civilization-gathering-and-crafting/"] = dict(
        nav="/survival/",
        crumbs=[("/", "Home"), ("/survival/", "Survival"), ("#", "Gathering")],
        title="Jujutsu Civilization Gathering & Crafting Guide",
        description="Where wood, stone, and ore come from in Jujutsu Civilization, and which early projects each material feeds.",
        h1="Gathering and Crafting in Jujutsu Civilization",
        sections=[
            ("Core materials", """<div class="table-wrap"><table><thead><tr><th>Material</th><th>How you get it</th><th>Early use</th></tr></thead><tbody>
<tr><td>Wood</td><td>Chopping — first named task</td><td>Tools and the opening walls loop</td></tr>
<tr><td>Stone / small rock</td><td>Mining ore piles</td><td>Tools, cores, early structures</td></tr>
<tr><td>Iron ore</td><td>Ore piles</td><td>Higher-tier builds such as Prison Realm pieces</td></tr>
<tr><td>Copper ore</td><td>Ore piles</td><td>Soul Work Bench cores and mid-tier projects</td></tr>
</tbody></table></div>"""),
            ("Crafting order that wastes less", "<p>Tools first, walls second, specialty benches third. Stockpiling ore before you can spend it only slows the perimeter that keeps the school alive.</p>"),
            ("Bench destinations", "<p>Soul Work Bench cores and Prison Realm parts are mid-game sinks. Treat them as stretch goals after the village can defend a raid window.</p>"),
        ],
        related_links=[
            ("/survival/jujutsu-civilization-how-to-get-wood/", "How to get wood"),
            ("/survival/jujutsu-civilization-how-to-mine-stone/", "How to mine stone"),
        ],
    )
    ARTICLES["/survival/jujutsu-civilization-how-to-get-wood/"] = dict(
        nav="/survival/",
        crumbs=[("/", "Home"), ("/survival/", "Survival"), ("#", "Wood")],
        title="How to Get Wood in Jujutsu Civilization",
        description="How wood works as the opening gather in Jujutsu Civilization and why the first life should stock it before fancy projects.",
        h1="How to Get Wood in Jujutsu Civilization",
        sections=[
            ("Why wood comes first", "<p>The game pushes chopping as the named opening task. Wood feeds the craft-and-walls loop every new school has to clear before rival pressure shows up.</p>"),
            ("Practical tips", "<ul><li>Stay near the Town Hall until tools exist.</li><li>Bank a surplus before switching fully to ore.</li><li>Pair wood drops with stone so crafting is never half-blocked.</li></ul>"),
        ],
        related_links=[
            ("/survival/jujutsu-civilization-how-to-mine-stone/", "How to mine stone"),
            ("/survival/jujutsu-civilization-beginner-guide/", "Beginner guide"),
        ],
    )
    ARTICLES["/survival/jujutsu-civilization-how-to-mine-stone/"] = dict(
        nav="/survival/",
        crumbs=[("/", "Home"), ("/survival/", "Survival"), ("#", "Stone")],
        title="How to Mine Stone in Jujutsu Civilization",
        description="Mining stone and ore piles in Jujutsu Civilization for tools, walls, and mid-game benches.",
        h1="How to Mine Stone in Jujutsu Civilization",
        sections=[
            ("Stone as the second gather", "<p>Stone pairs with wood for the opening tool set. Ore piles also yield iron, copper, and small rock used later at specialized benches.</p>"),
            ("Route advice", "<p>Clear a short mining circuit close to walls so you are not stranded mid-raid. Upgrade tools when craft unlocks — bare mining is the slowest loop in the early game.</p>"),
        ],
        related_links=[
            ("/survival/jujutsu-civilization-gathering-and-crafting/", "Gathering &amp; crafting"),
            ("/schools/jujutsu-civilization-village-building/", "Village building"),
        ],
    )

    # Schools
    ARTICLES["/schools/jujutsu-civilization-schools/"] = dict(
        nav="/schools/",
        crumbs=[("/", "Home"), ("/schools/", "Schools"), ("#", "Overview")],
        title="Jujutsu Civilization Schools Explained",
        description="How schools work in Jujutsu Civilization: founding versus birth-in, jobs, and why the Town Hall defines the map.",
        h1="Schools in Jujutsu Civilization",
        sections=[
            ("What a school is", "<p>A school is the player settlement that stores buildings, jobs, and the next generation. Characters die; schools can persist.</p>"),
            ("Founded vs born-in", "<p>Founders choose Town Hall placement and the village name. Born-in residents inherit both and can focus on labor and defense instead.</p>"),
            ("Why schools matter in combat", "<p>Rival schools attack settlements, not lone wanderers. Walls, manpower, and trained techniques decide whether the landmark survives.</p>"),
        ],
        related_links=[
            ("/schools/jujutsu-civilization-how-to-start-a-school/", "How to start a school"),
            ("/combat/jujutsu-civilization-school-conflicts/", "School conflicts"),
        ],
    )
    ARTICLES["/schools/jujutsu-civilization-how-to-start-a-school/"] = dict(
        nav="/schools/",
        crumbs=[("/", "Home"), ("/schools/", "Schools"), ("#", "Start")],
        title="How to Start a School in Jujutsu Civilization",
        description="Found a school in Jujutsu Civilization: Town Hall placement, naming, and the first build order after founding.",
        h1="How to Start a School in Jujutsu Civilization",
        sections=[
            ("Founding choices", "<p>When you found instead of joining, two decisions are yours alone: where the Town Hall sits and what the village is called.</p>"),
            ("Placement mindset", "<p>Favor ground you can wall quickly with nearby wood and stone. A scenic cliff that starves resources is a trap.</p>"),
            ("First hour checklist", "<ol><li>Confirm Town Hall is the rally point.</li><li>Run wood and stone.</li><li>Craft tools.</li><li>Close a basic wall ring.</li><li>Assign or take a job.</li></ol>"),
        ],
        related_links=[
            ("/schools/jujutsu-civilization-town-hall-placement/", "Town Hall placement"),
            ("/schools/jujutsu-civilization-how-to-build-walls/", "Build walls"),
        ],
    )
    ARTICLES["/schools/jujutsu-civilization-being-born-into-a-school/"] = dict(
        nav="/schools/",
        crumbs=[("/", "Home"), ("/schools/", "Schools"), ("#", "Born-in")],
        title="Being Born Into a School in Jujutsu Civilization",
        description="What changes when you spawn into an existing school instead of founding one in Jujutsu Civilization.",
        h1="Being Born Into a School",
        sections=[
            ("You skip setup", "<p>Born-in characters inherit the Town Hall location and village name. Time goes into growing, jobs, and technique training instead of placement.</p>"),
            ("Still earn your keep", "<p>Existing walls help, but raids still happen. Fill resource gaps, man defenses, and learn the clan technique you rolled at birth.</p>"),
        ],
        related_links=[
            ("/life/jujutsu-civilization-life-cycle/", "Life cycle"),
            ("/schools/jujutsu-civilization-jobs/", "Jobs"),
        ],
    )
    ARTICLES["/schools/jujutsu-civilization-town-hall-placement/"] = dict(
        nav="/schools/",
        crumbs=[("/", "Home"), ("/schools/", "Schools"), ("#", "Town Hall")],
        title="Town Hall Placement Guide — Jujutsu Civilization",
        description="How to think about Town Hall placement when founding a school in Jujutsu Civilization.",
        h1="Town Hall Placement in Jujutsu Civilization",
        sections=[
            ("The hall is the spine", "<p>Every early path — gather routes, wall lines, job buildings — radiates from the Town Hall. A bad spot taxes every later decision.</p>"),
            ("Checklist", "<ul><li>Resource nodes within a short sprint.</li><li>Space for a continuous wall.</li><li>Approaches you can see and choke.</li><li>Room to expand without trapping yourself.</li></ul>"),
        ],
        related_links=[
            ("/schools/jujutsu-civilization-village-building/", "Village building"),
            ("/schools/jujutsu-civilization-how-to-start-a-school/", "Start a school"),
        ],
    )
    ARTICLES["/schools/jujutsu-civilization-how-to-build-walls/"] = dict(
        nav="/schools/",
        crumbs=[("/", "Home"), ("/schools/", "Schools"), ("#", "Walls")],
        title="How to Build Walls in Jujutsu Civilization",
        description="Why early walls matter in Jujutsu Civilization and how to close a perimeter before rival schools arrive.",
        h1="How to Build Walls in Jujutsu Civilization",
        sections=[
            ("Walls before aesthetics", "<p>Rival schools hit the gate. An unfinished plaza with no perimeter loses faster than a plain ring with tools inside.</p>"),
            ("Build order", "<p>Stock wood and stone, craft tools, then close the shortest defensible loop around the Town Hall. Expand outward only after the ring holds.</p>"),
        ],
        related_links=[
            ("/survival/jujutsu-civilization-beginner-guide/", "Beginner guide"),
            ("/combat/jujutsu-civilization-school-conflicts/", "School conflicts"),
        ],
    )
    ARTICLES["/schools/jujutsu-civilization-jobs/"] = dict(
        nav="/schools/",
        crumbs=[("/", "Home"), ("/schools/", "Schools"), ("#", "Jobs")],
        title="Jobs in Jujutsu Civilization",
        description="How jobs fit into school life in Jujutsu Civilization and why labor roles keep a village supplied.",
        h1="Jobs in Jujutsu Civilization",
        sections=[
            ("Jobs keep the loop fed", "<p>Taking a job ties your life to the school's economy — gathering, crafting support, or defense-adjacent work depending on what the settlement needs.</p>"),
            ("Pick based on shortages", "<p>If walls are late, prioritize resource roles. If the perimeter exists but raids hurt, shift toward combat readiness and technique XP.</p>"),
        ],
        related_links=[
            ("/schools/jujutsu-civilization-village-building/", "Village building"),
            ("/life/jujutsu-civilization-how-to-grow-up/", "How to grow up"),
        ],
    )
    ARTICLES["/schools/jujutsu-civilization-village-building/"] = dict(
        nav="/schools/",
        crumbs=[("/", "Home"), ("/schools/", "Schools"), ("#", "Village")],
        title="Village Building Guide — Jujutsu Civilization",
        description="Grow a Jujutsu Civilization village from Town Hall to walls, jobs, and specialty benches without stalling defense.",
        h1="Village Building in Jujutsu Civilization",
        sections=[
            ("Layers of a healthy village", "<ol><li>Town Hall as hub.</li><li>Resource circuit.</li><li>Tool crafting.</li><li>Closed walls.</li><li>Jobs and specialty benches.</li></ol>"),
            ("Expansion rule", "<p>Never open a new wing that you cannot wall the same session. Half-built districts are raid bait.</p>"),
        ],
        related_links=[
            ("/schools/jujutsu-civilization-how-to-build-walls/", "Build walls"),
            ("/survival/jujutsu-civilization-gathering-and-crafting/", "Gathering &amp; crafting"),
        ],
    )

    # Combat
    ARTICLES["/combat/jujutsu-civilization-combat-guide/"] = dict(
        nav="/combat/",
        crumbs=[("/", "Home"), ("/combat/", "Combat"), ("#", "Combat")],
        title="Jujutsu Civilization Combat Guide",
        description="Read the fight HUD, train your cursed technique, and defend the school when rivals attack in Jujutsu Civilization.",
        h1="Jujutsu Civilization Combat Guide",
        sections=[
            ("Where combat power comes from", "<p>Clan birth locks a cursed technique. Training and XP unlock nodes in the Powers tree, while age 25 opens hotbar abilities.</p>"),
            ("School fights", "<p>Conflicts are settlement-scale. Show up with walls intact, rerolls already spent on a prior life if needed, and a technique you actually trained.</p>"),
            ("HUD basics", "<p>Track cursed energy, health, and available technique slots mid-fight. Overcommitting a big move with an empty meter loses more villages than raw rarity ever saves.</p>"),
        ],
        related_links=[
            ("/combat/jujutsu-civilization-how-to-train-cursed-techniques/", "Train techniques"),
            ("/combat/jujutsu-civilization-tier-list/", "Tier list"),
        ],
    )
    ARTICLES["/combat/jujutsu-civilization-cursed-techniques/"] = dict(
        nav="/combat/",
        crumbs=[("/", "Home"), ("/combat/", "Combat"), ("#", "Techniques")],
        title="Cursed Techniques in Jujutsu Civilization",
        description="How cursed techniques work in Jujutsu Civilization: birth assignment, training tabs, and how they differ from traits.",
        h1="Cursed Techniques Explained",
        sections=[
            ("Technique vs clan vs traits", "<p>Clan is family identity on the Me tab. Traits are personal stat multipliers you can reroll. The cursed technique is the combat kit you train in Powers.</p>"),
            ("Where to view it", "<ul><li>Me tab — clan and trait multipliers.</li><li>Powers tree — Techniques and Special tabs.</li><li>Hotbar from age 25 — unlocked abilities.</li></ul>"),
        ],
        related_links=[
            ("/life/jujutsu-civilization-clans/", "Clans"),
            ("/life/jujutsu-civilization-traits/", "Traits"),
        ],
    )
    ARTICLES["/combat/jujutsu-civilization-how-to-train-cursed-techniques/"] = dict(
        nav="/combat/",
        crumbs=[("/", "Home"), ("/combat/", "Combat"), ("#", "Train")],
        title="How to Train Cursed Techniques — Jujutsu Civilization",
        description="Train cursed techniques in Jujutsu Civilization via the Powers tree, Special movement nodes, and age-gated hotbar unlocks.",
        h1="How to Train Cursed Techniques",
        sections=[
            ("Powers tree first", "<p>Open Techniques to invest in your birth kit. Special → Movement holds utility nodes such as Blitz and Flash Step that change duel spacing.</p>"),
            ("Age gate", "<p>Hotbar abilities unlock from age 25. Plan training so the life is not wasted before the kit comes online.</p>"),
            ("XP without feeding raids", "<p>Train near defended ground. Dying mid-session with unspent progress is how schools lose both a fighter and a gatherer.</p>"),
        ],
        related_links=[
            ("/combat/jujutsu-civilization-combat-guide/", "Combat guide"),
            ("/life/jujutsu-civilization-how-to-grow-up/", "How to grow up"),
        ],
    )
    ARTICLES["/combat/jujutsu-civilization-school-conflicts/"] = dict(
        nav="/combat/",
        crumbs=[("/", "Home"), ("/combat/", "Combat"), ("#", "Conflicts")],
        title="School Conflicts in Jujutsu Civilization",
        description="How rival school attacks work in Jujutsu Civilization and how to prepare the village before the gate breaks.",
        h1="School Conflicts",
        sections=[
            ("Conflicts hit settlements", "<p>Expect pressure on walls and landmarks, not fair 1v1 arenas. Manpower and perimeter quality matter as much as technique rarity.</p>"),
            ("Prep list", "<ul><li>Closed walls.</li><li>Stocked tools and materials.</li><li>At least one trained fighter online.</li><li>Clear rally at the Town Hall.</li></ul>"),
        ],
        related_links=[
            ("/schools/jujutsu-civilization-how-to-build-walls/", "Build walls"),
            ("/combat/jujutsu-civilization-combat-guide/", "Combat guide"),
        ],
    )
    ARTICLES["/combat/jujutsu-civilization-hollow-purple/"] = dict(
        nav="/combat/",
        crumbs=[("/", "Home"), ("/combat/", "Combat"), ("#", "Hollow Purple")],
        title="Hollow Purple in Jujutsu Civilization",
        description="What to know about Hollow Purple as a high-impact cursed technique option in Jujutsu Civilization.",
        h1="Hollow Purple",
        sections=[
            ("Role in fights", "<p>Hollow Purple sits in the high-burst conversation for school defense and duel finishing. Treat it as a meter-sensitive closer, not a spam button.</p>"),
            ("Training focus", "<p>Unlock supporting nodes before you rely on the big hit. Movement Specials help you survive long enough to cast.</p>"),
        ],
        related_links=[
            ("/combat/jujutsu-civilization-tier-list/", "Tier list"),
            ("/combat/jujutsu-civilization-ten-shadows/", "Ten Shadows"),
        ],
    )
    ARTICLES["/combat/jujutsu-civilization-ten-shadows/"] = dict(
        nav="/combat/",
        crumbs=[("/", "Home"), ("/combat/", "Combat"), ("#", "Ten Shadows")],
        title="Ten Shadows in Jujutsu Civilization",
        description="Ten Shadows cursed technique overview for Jujutsu Civilization — summoning kit fantasy and training priorities.",
        h1="Ten Shadows",
        sections=[
            ("Kit fantasy", "<p>Ten Shadows leans on summons and flexible pressure. It rewards players who manage multiple tools instead of one nuke.</p>"),
            ("When to keep the roll", "<p>If you like attrition fights and school defense with helpers on the field, invest. If you want pure burst, compare against Shrine or Hollow Purple on the tier list.</p>"),
        ],
        related_links=[
            ("/combat/jujutsu-civilization-shrine/", "Shrine"),
            ("/codes/", "Codes (10SHADOW)"),
        ],
    )
    ARTICLES["/combat/jujutsu-civilization-shrine/"] = dict(
        nav="/combat/",
        crumbs=[("/", "Home"), ("/combat/", "Combat"), ("#", "Shrine")],
        title="Shrine Technique in Jujutsu Civilization",
        description="Shrine cursed technique notes for Jujutsu Civilization — cutting pressure and when the roll is worth keeping.",
        h1="Shrine",
        sections=[
            ("Play pattern", "<p>Shrine rewards aggressive spacing and decisive cuts in school fights. It is a strong candidate when you want offense that scales with trained nodes.</p>"),
            ("Reroll advice", "<p>Keep Shrine if your trait multipliers already support a fighter life. Reroll only when the rest of the sheet is unplayable.</p>"),
        ],
        related_links=[
            ("/combat/jujutsu-civilization-tier-list/", "Tier list"),
            ("/life/jujutsu-civilization-traits/", "Traits"),
        ],
    )
    ARTICLES["/combat/jujutsu-civilization-tier-list/"] = dict(
        nav="/combat/",
        crumbs=[("/", "Home"), ("/combat/", "Combat"), ("#", "Tier list")],
        title="Jujutsu Civilization Tier List: Best Techniques & Clans",
        description="Working tier list for Jujutsu Civilization cursed techniques and clan priority — use with Gene and Pick Rerolls before a new life.",
        h1="Jujutsu Civilization Tier List: Best Cursed Techniques &amp; Clans",
        sections=[
            ("Quick answer", "<div class=\"quick\"><p style=\"margin:0\"><strong>Prioritize high-impact techniques (S/A)</strong> when spending Gene Rerolls, then fix weak individual traits with Pick Rerolls. Tiers assume a defended school — raw rarity still loses behind broken walls.</p></div>"),
            ("Cursed techniques tier list", """
<div class="tier">
  <div class="tier-row"><div class="tier-label tier-s">S</div><div class="tier-body"><span class="tag">Hollow Purple</span><span class="tag">Shrine</span><span class="tag">Limitless / Gojo-line kits</span></div></div>
  <div class="tier-row"><div class="tier-label tier-a">A</div><div class="tier-body"><span class="tag">Ten Shadows</span><span class="tag">Rika-linked kits</span><span class="tag">Top movement + burst hybrids</span></div></div>
  <div class="tier-row"><div class="tier-label tier-b">B</div><div class="tier-body"><span class="tag">Solid mid-game techniques</span><span class="tag">Defense-leaning clans</span></div></div>
  <div class="tier-row"><div class="tier-label tier-c">C</div><div class="tier-body"><span class="tag">Niche rolls</span><span class="tag">Undertrained birth kits</span></div></div>
</div>
<p style="margin-top:1rem">Lists shift after patches. Recheck after major updates and when new codes drop.</p>
"""),
            ("Clan &amp; reroll priority", "<p>Use Gene Rerolls when the whole sheet is off. Use Pick Rerolls to surgically replace one dead trait. Read every multiplier on the Me tab before you click — rerolls do not undo.</p>"),
            ("Turning a top roll into power", "<ol><li>Secure walls so the life lasts.</li><li>Train Powers tree nodes, especially movement.</li><li>Hit age 25 for hotbar abilities.</li><li>Show up for school conflicts with meter management.</li></ol>"),
        ],
        related_links=[
            ("/codes/", "Codes"),
            ("/life/jujutsu-civilization-clans/", "Clans"),
            ("/combat/jujutsu-civilization-cursed-techniques/", "Cursed techniques"),
        ],
    )

    # Life
    ARTICLES["/life/jujutsu-civilization-life-cycle/"] = dict(
        nav="/life/",
        crumbs=[("/", "Home"), ("/life/", "Life"), ("#", "Life cycle")],
        title="Jujutsu Civilization Life Cycle Explained",
        description="Birth, growth, family, death, and rebirth in Jujutsu Civilization — how one life feeds the next.",
        h1="The Life Cycle in Jujutsu Civilization",
        sections=[
            ("The loop", "<p>Live → grow → optionally start a family → die → birth again with clan and technique. Villages can outlast the characters who raised them.</p>"),
            ("Why rerolls matter here", "<p>Codes feed Gene and Pick Rerolls spent before a life begins. A bad birth is cheaper to fix before you invest hours of XP.</p>"),
        ],
        related_links=[
            ("/life/jujutsu-civilization-what-happens-when-you-die/", "What happens when you die"),
            ("/codes/", "Codes"),
        ],
    )
    ARTICLES["/life/jujutsu-civilization-what-happens-when-you-die/"] = dict(
        nav="/life/",
        crumbs=[("/", "Home"), ("/life/", "Life"), ("#", "Death")],
        title="What Happens When You Die in Jujutsu Civilization",
        description="Death ends a life, not always the village — how rebirth and clan assignment work in Jujutsu Civilization.",
        h1="What Happens When You Die",
        sections=[
            ("Life ends, settlement may remain", "<p>Your character is gone. The school they helped build can continue, and the next birth may place you there — a possibility the game calls out, not a guarantee.</p>"),
            ("New sheet on birth", "<p>Expect a new clan line and cursed technique. Spend stored rerolls before you commit if the roll is weak.</p>"),
        ],
        related_links=[
            ("/life/jujutsu-civilization-life-cycle/", "Life cycle"),
            ("/life/jujutsu-civilization-clans/", "Clans"),
        ],
    )
    ARTICLES["/life/jujutsu-civilization-how-to-grow-up/"] = dict(
        nav="/life/",
        crumbs=[("/", "Home"), ("/life/", "Life"), ("#", "Grow up")],
        title="How to Grow Up in Jujutsu Civilization",
        description="Aging and unlock timing in Jujutsu Civilization, including why age 25 matters for hotbar abilities.",
        h1="How to Grow Up",
        sections=[
            ("Age gates combat tools", "<p>Hotbar abilities come online from age 25. Plan gathering and training so you are not stuck powerless during the vulnerable window.</p>"),
            ("Parallel progress", "<p>While aging, keep feeding the school — wood, stone, walls — so the life contributes even before peak combat.</p>"),
        ],
        related_links=[
            ("/combat/jujutsu-civilization-how-to-train-cursed-techniques/", "Train techniques"),
            ("/life/jujutsu-civilization-how-to-start-a-family/", "Start a family"),
        ],
    )
    ARTICLES["/life/jujutsu-civilization-how-to-start-a-family/"] = dict(
        nav="/life/",
        crumbs=[("/", "Home"), ("/life/", "Life"), ("#", "Family")],
        title="How to Start a Family in Jujutsu Civilization",
        description="Start a family to pass traits forward in Jujutsu Civilization and strengthen the next generation.",
        h1="How to Start a Family",
        sections=[
            ("Why families matter", "<p>Families are how personal traits push into later lives. A strong adult sheet is worth more if the next generation inherits the multipliers.</p>"),
            ("Timing", "<p>Stabilize food, walls, and a job before you focus on family progression — a wiped school erases soft progress faster than a slow family start.</p>"),
        ],
        related_links=[
            ("/life/jujutsu-civilization-traits/", "Traits"),
            ("/life/jujutsu-civilization-life-cycle/", "Life cycle"),
        ],
    )
    ARTICLES["/life/jujutsu-civilization-traits/"] = dict(
        nav="/life/",
        crumbs=[("/", "Home"), ("/life/", "Life"), ("#", "Traits")],
        title="Traits & Rerolls in Jujutsu Civilization",
        description="How traits work on the Me tab in Jujutsu Civilization, plus Gene Reroll vs Pick Reroll before you click.",
        h1="Traits, Gene Rerolls &amp; Pick Rerolls",
        sections=[
            ("Where traits live", "<p>Open the character panel Me tab. Traits show with Strength, Health, and Cursed Energy style multipliers beside the reroll controls.</p>"),
            ("Gene vs Pick", "<ul><li><strong>Gene / Use Reroll</strong> — reshuffles the broad trait set.</li><li><strong>Pick Reroll</strong> — replaces only the trait you select.</li></ul><p>Neither action can be undone. Read the full list first.</p>"),
            ("Codes feed the bank", f"<p>Active codes currently pay Pick or Gene piles — see the <a href=\"/codes/\">codes table</a> before a new life.</p>"),
        ],
        related_links=[
            ("/codes/", "Codes"),
            ("/life/jujutsu-civilization-clans/", "Clans"),
        ],
    )
    ARTICLES["/life/jujutsu-civilization-clans/"] = dict(
        nav="/life/",
        crumbs=[("/", "Home"), ("/life/", "Life"), ("#", "Clans")],
        title="Jujutsu Civilization Clans: Where to See Yours",
        description="Where Jujutsu Civilization shows your clan, how clan differs from traits and techniques, and how it fits the life cycle.",
        h1="Jujutsu Civilization Clans: Where to See Yours and What It Means",
        sections=[
            ("Quick answer", "<div class=\"quick\"><p style=\"margin:0\"><strong>Your clan is family identity</strong> shown on the Me tab and nameplate. It is separate from personal traits and from the cursed technique you train in Powers.</p></div>"),
            ("Where the game shows your clan", "<p>Check the Me tab Clan field and your nameplate in the world. Other players can read the family line from the plate.</p>"),
            ("Clan vs traits", "<p>Traits are personal multipliers with reroll buttons. Clan is the house you were born into — not something the trait buttons rewrite.</p>"),
            ("Clan vs cursed technique", "<p>Clan answers who your family is. Technique answers how you fight. They arrive together at birth but live in different menus afterward.</p>"),
            ("Rerolls on the same tab", "<p>Trait rerolls sit next to the multipliers. Confirm you are editing traits, not assuming the clan line will change.</p>"),
        ],
        related_links=[
            ("/life/jujutsu-civilization-gojo-clan/", "Gojo clan"),
            ("/combat/jujutsu-civilization-tier-list/", "Tier list"),
            ("/life/jujutsu-civilization-traits/", "Traits"),
        ],
    )
    ARTICLES["/life/jujutsu-civilization-gojo-clan/"] = dict(
        nav="/life/",
        crumbs=[("/", "Home"), ("/life/", "Life"), ("#", "Gojo")],
        title="Gojo Clan in Jujutsu Civilization",
        description="Gojo clan overview for Jujutsu Civilization — why the line is prized and how to play a Limitless-leaning birth.",
        h1="Gojo Clan",
        sections=[
            ("Why players chase it", "<p>Gojo-line births pair prestige identity with high-ceiling technique fantasy. On the tier list it usually sits in the keep-or-celebrate bracket.</p>"),
            ("How to play the life", "<p>Do not waste the roll on an undefended school. Wall up, train Powers, and reach hotbar age before you ego-duel rival schools.</p>"),
        ],
        related_links=[
            ("/life/jujutsu-civilization-clans/", "All clans"),
            ("/combat/jujutsu-civilization-hollow-purple/", "Hollow Purple"),
        ],
    )


def community_page() -> str:
    body = f"""
<h1>Jujutsu Civilization Community: Official Links</h1>
<p class="lede">Places to verify codes, patch notes, and group requirements — bookmark these before you trust a random screenshot.</p>
{ad()}
<section class="section">
  <h2>Official Roblox community</h2>
  <p>Join the game's Roblox community group; codes often require membership plus a like on the experience.</p>
  <p><a class="btn btn-primary" href="https://www.roblox.com/communities/652086025/Jujutsu-Civilization" rel="noopener noreferrer" target="_blank">Open Roblox community</a></p>
</section>
<section class="section">
  <h2>Official game page</h2>
  <p>Launch and like the experience from the Roblox game page.</p>
  <p><a class="btn" href="https://www.roblox.com/games/140358251544069/Jujutsu-Civilization" rel="noopener noreferrer" target="_blank">Open on Roblox</a></p>
</section>
<section class="section">
  <h2>Discord &amp; boards</h2>
  <p>Developer Discord and public boards (when linked from the official group) are the fastest path to milestone codes. Prefer announcements channels over random DMs.</p>
</section>
{related([("/codes/", "Codes"), ("/updates/", "Updates")])}
"""
    return page(
        path="/community/",
        title="Jujutsu Civilization Community: Official Links and Channels",
        description="Official Roblox community and game links for Jujutsu Civilization, plus where new codes are usually posted.",
        active_nav="/community/",
        body=body,
        crumbs=[("/", "Home"), ("/community/", "Community")],
    )


def updates_page() -> str:
    body = f"""
<h1>Jujutsu Civilization Updates</h1>
<p class="lede">Newest tracked changes first. Patch timing follows public game records and code drops.</p>
{ad()}
<section class="section">
  <h2>Update timeline</h2>
  <div class="panel">
    <h3>2026-12-13 · Game record &amp; early code wave</h3>
    <p>Roblox game record created for Jujutsu Civilization. Early codes circulating include <span class="code-pill">10SHADOW</span>, <span class="code-pill">1KLIKES</span>, and <span class="code-pill">700CCU</span>, with <span class="code-pill">RIKA</span> also reported active.</p>
  </div>
  <div class="panel" style="margin-top:.75rem">
    <h3>2026-12-21 · Code cross-check</h3>
    <p>Public guides still list the four codes above as working. No expired archive entries yet.</p>
  </div>
</section>
<section class="section">
  <h2>How this timeline is ordered</h2>
  <p>Entries are newest-first and focus on player-facing changes: codes, systems called out in guides, and major feature mentions. Always confirm in-game after a patch.</p>
</section>
{related([("/codes/", "Codes"), ("/combat/jujutsu-civilization-tier-list/", "Tier list")])}
"""
    return page(
        path="/updates/",
        title="Jujutsu Civilization Updates Timeline: Newest Changes First",
        description="Jujutsu Civilization update timeline with code drops and player-facing changes, newest first.",
        active_nav="/updates/",
        body=body,
        crumbs=[("/", "Home"), ("/updates/", "Updates")],
    )


def legal(kind: str) -> str:
    if kind == "privacy":
        body = f"""
<h1>Privacy Policy</h1>
<p>Last updated {UPDATED}</p>
<p>{escape(BRAND)} is a static informational site. We do not require accounts. If advertising partners (such as Google AdSense) are enabled later, they may set cookies and collect usage data per their own policies. We do not knowingly collect personal information from children.</p>
<p>Contact: use the domain admin email once the site is live.</p>
"""
        return page(path="/privacy-policy/", title="Privacy Policy", description="Privacy policy for the unofficial Jujutsu Civilization hub.", active_nav=None, body=body, crumbs=[("/", "Home"), ("/privacy-policy/", "Privacy")])
    body = f"""
<h1>Terms of Service</h1>
<p>Last updated {UPDATED}</p>
<p>{escape(BRAND)} is an unofficial fan site. Roblox and Jujutsu Civilization are property of their respective owners. Content is provided as-is without warranty; game systems and codes can change without notice. Do not use this site for unlawful activity.</p>
"""
    return page(path="/terms-of-service/", title="Terms of Service", description="Terms of service for the unofficial Jujutsu Civilization hub.", active_nav=None, body=body, crumbs=[("/", "Home"), ("/terms-of-service/", "Terms")])


def write(path: str, html: str):
    if path == "/":
        out = ROOT / "index.html"
    else:
        rel = path.strip("/")
        out = ROOT / rel / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("wrote", out.relative_to(ROOT))


def sitemap(urls: list[str]):
    items = []
    for u in urls:
        loc = abs_url(u) if u != "/" else SITE + "/"
        items.append(f"<url><loc>{loc}</loc><lastmod>{UPDATED}</lastmod><changefreq>weekly</changefreq></url>")
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(items)
        + "\n</urlset>\n",
        encoding="utf-8",
    )


def main():
    register_articles()
    urls: list[str] = ["/"]

    write("/", home())
    write("/codes/", codes_page())
    urls.append("/codes/")

    hubs = [
        (
            "survival",
            "Survival",
            "Gather wood and stone, craft tools, and keep a new school alive through the opening hours.",
            [
                ("/survival/jujutsu-civilization-beginner-guide/", "Beginner guide", "First-life route from gather to walls."),
                ("/survival/jujutsu-civilization-gathering-and-crafting/", "Gathering & crafting", "Materials and what they build."),
                ("/survival/jujutsu-civilization-how-to-get-wood/", "How to get wood", "Opening chop loop."),
                ("/survival/jujutsu-civilization-how-to-mine-stone/", "How to mine stone", "Ore piles and stone for tools."),
            ],
            "/survival/",
        ),
        (
            "schools",
            "Schools",
            "Found or join a school, place the Town Hall, take jobs, and grow the village.",
            [
                ("/schools/jujutsu-civilization-schools/", "Schools overview", "What schools are and why they persist."),
                ("/schools/jujutsu-civilization-how-to-start-a-school/", "How to start a school", "Founding steps."),
                ("/schools/jujutsu-civilization-being-born-into-a-school/", "Born into a school", "Skip setup, contribute fast."),
                ("/schools/jujutsu-civilization-town-hall-placement/", "Town Hall placement", "Pick ground that can be walled."),
                ("/schools/jujutsu-civilization-how-to-build-walls/", "How to build walls", "Close the perimeter early."),
                ("/schools/jujutsu-civilization-jobs/", "Jobs", "Labor roles that feed the school."),
                ("/schools/jujutsu-civilization-village-building/", "Village building", "Layered growth without raid bait."),
            ],
            "/schools/",
        ),
        (
            "combat",
            "Combat",
            "Train cursed techniques, win school conflicts, and check the live tier list before you reroll.",
            [
                ("/combat/jujutsu-civilization-combat-guide/", "Combat guide", "HUD, training, school fights."),
                ("/combat/jujutsu-civilization-cursed-techniques/", "Cursed techniques", "Birth kits vs traits."),
                ("/combat/jujutsu-civilization-how-to-train-cursed-techniques/", "How to train", "Powers tree and age 25."),
                ("/combat/jujutsu-civilization-school-conflicts/", "School conflicts", "Defend the gate."),
                ("/combat/jujutsu-civilization-tier-list/", "Tier list", "Best techniques & clans."),
                ("/combat/jujutsu-civilization-hollow-purple/", "Hollow Purple", "High-burst closer notes."),
                ("/combat/jujutsu-civilization-ten-shadows/", "Ten Shadows", "Summon-leaning kit."),
                ("/combat/jujutsu-civilization-shrine/", "Shrine", "Aggressive cutting kit."),
            ],
            "/combat/",
        ),
        (
            "life",
            "Life",
            "Clans, traits, growing up, families, and what rebirth looks like after death.",
            [
                ("/life/jujutsu-civilization-life-cycle/", "Life cycle", "Birth to rebirth loop."),
                ("/life/jujutsu-civilization-what-happens-when-you-die/", "What happens when you die", "End of life, next sheet."),
                ("/life/jujutsu-civilization-how-to-grow-up/", "How to grow up", "Age gates and hotbar."),
                ("/life/jujutsu-civilization-how-to-start-a-family/", "Start a family", "Pass traits forward."),
                ("/life/jujutsu-civilization-traits/", "Traits & rerolls", "Gene vs Pick."),
                ("/life/jujutsu-civilization-clans/", "Clans", "Where clan shows and what it means."),
                ("/life/jujutsu-civilization-gojo-clan/", "Gojo clan", "High-ceiling family line."),
            ],
            "/life/",
        ),
    ]

    for slug, title, blurb, articles, nav in hubs:
        write(f"/{slug}/", hub(slug, title, blurb, articles, nav))
        urls.append(f"/{slug}/")

    for path, meta in ARTICLES.items():
        crumbs = [(a, b) if a != "#" else (path, b) for a, b in meta["crumbs"]]
        write(
            path,
            article(
                path=path,
                nav=meta["nav"],
                crumbs=crumbs,
                title=meta["title"],
                description=meta["description"],
                h1=meta["h1"],
                sections=meta["sections"],
                related_links=meta["related_links"],
            ),
        )
        urls.append(path)

    write("/community/", community_page())
    urls.append("/community/")
    write("/updates/", updates_page())
    urls.append("/updates/")
    write("/privacy-policy/", legal("privacy"))
    urls.append("/privacy-policy/")
    write("/terms-of-service/", legal("terms"))
    urls.append("/terms-of-service/")

    (ROOT / "robots.txt").write_text(
        f"User-Agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n",
        encoding="utf-8",
    )
    sitemap(urls)
    (ROOT / "vercel.json").write_text(
        '{\n  "cleanUrls": true,\n  "trailingSlash": true\n}\n',
        encoding="utf-8",
    )
    print(f"done · {len(urls)} urls · site={SITE}")


if __name__ == "__main__":
    main()

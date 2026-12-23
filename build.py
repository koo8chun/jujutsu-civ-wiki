#!/usr/bin/env python3
"""Generate static Jujutsu Civilization wiki pages (original copy, mirrored IA)."""

from __future__ import annotations

from html import escape
from pathlib import Path

from articles_data import HUB_INTROS, articles as load_articles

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
      <a href="/about/">About</a>
      <a href="/privacy-policy/">Privacy Policy</a>
      <a href="/terms-of-service/">Terms of Service</a>
      <a href="/copyright/">Copyright</a>
    </nav>
    <p class="disclaimer">{escape(BRAND)} is an unofficial fan resource for the Roblox experience Jujutsu Civilization. Not affiliated with Roblox Corporation or the game developers. Game details change; always verify codes and mechanics in-game.</p>
    <p>© 2026 {escape(BRAND)}. See <a href="/copyright/">Copyright</a>.</p>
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
  <p>Roblox survival RPG with a curse-technique coat of paint. You build (or join) a school, gather, wall up, take a job, fight with whatever kit your birth handed you. Characters die. Schools are supposed to outlast them — that's the whole joke/tragedy of the loop.</p>
  <div class="grid grid-3" style="margin-top:1rem">
    <div class="panel"><h3>Platform</h3><p>Roblox</p></div>
    <div class="panel"><h3>Loop</h3><p>Gather → wall → train → die → new sheet</p></div>
    <div class="panel"><h3>Landmark</h3><p>Town Hall is the spine</p></div>
  </div>
</section>
<section class="section">
  <h2>First life, short version</h2>
  <div class="steps">
    <div class="step"><div><h3>Chop wood</h3><p>You'll burn through it for tools and the first wall bits.</p></div></div>
    <div class="step"><div><h3>Mine stone</h3><p>Without it, crafts stall halfway. Annoying.</p></div></div>
    <div class="step"><div><h3>Craft tools</h3><p>Bare hands feel like a second job.</p></div></div>
    <div class="step"><div><h3>Close walls</h3><p>Decorate after the gate exists. Not before.</p></div></div>
  </div>
</section>
<section class="section">
  <h2>When you die</h2>
  <div class="steps">
    <div class="step"><div><h3>Life ends</h3><p>That character is done. The village might still be standing.</p></div></div>
    <div class="step"><div><h3>New birth</h3><p>Fresh sheet. Don't expect the same face.</p></div></div>
    <div class="step"><div><h3>Clan + technique</h3><p>Come with birth. Check Me tab before you celebrate.</p></div></div>
    <div class="step"><div><h3>Grow / family</h3><p>Age up, maybe pass traits on, repeat the mess.</p></div></div>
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
  <h2>FAQ</h2>
  <details open>
    <summary>How do I redeem codes?</summary>
    <p>Join the group, like the game, Main Menu → Code on the left, paste. Full list is on the <a href="/codes/">codes page</a>.</p>
  </details>
  <details>
    <summary>What should I do first?</summary>
    <p>Wood, stone, tools, walls. In that order. Cosmetics can wait. <a href="/survival/jujutsu-civilization-beginner-guide/">Beginner guide</a></p>
  </details>
  <details>
    <summary>How do I start a school?</summary>
    <p>Founders place the Town Hall and name it. Born-in players skip both. <a href="/schools/jujutsu-civilization-how-to-start-a-school/">Starting a school</a></p>
  </details>
  <details>
    <summary>What happens when you die?</summary>
    <p>That life ends. New birth, new sheet. The village might still be there — not guaranteed. <a href="/life/jujutsu-civilization-what-happens-when-you-die/">Death notes</a></p>
  </details>
</section>
<div class="cta-band">
  <div>
    <h2>About to reroll?</h2>
    <p>Skim the tier list first so you know what you're stopping for.</p>
  </div>
  <a class="btn btn-primary" href="/combat/jujutsu-civilization-tier-list/">Tier list</a>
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
  <h2>What these codes give you</h2>
  <p>They're mostly Gene Rerolls and Pick Rerolls. You spend those before locking a new life — Gene shakes the whole trait set, Pick fixes one row. Neither has an undo, so maybe don't mash buttons while you're mid-conversation in Discord.</p>
  <p>Right now we're tracking <strong>{len(CODES)} working codes</strong> (last cross-check 2026-12-21). Nothing in the expired pile yet.</p>
</section>
<section class="section">
  <h2>Working codes</h2>
  {code_cards()}
  <div style="margin-top:1rem">{code_table()}</div>
</section>
<section class="section">
  <h2>Expired codes</h2>
  <div class="panel"><p style="margin:0">Empty for now. When something stops redeeming in-game, it gets parked here instead of quietly disappearing so people aren't hunting screenshots from last week.</p></div>
</section>
<section class="section" id="redeem">
  <h2>How to redeem</h2>
  <p>Two prerequisites first: join the game's Roblox community and like the experience. Skip those and the code UI just wastes your time.</p>
  <ol>
    <li>Launch Jujutsu Civilization.</li>
    <li>Open the Main Menu.</li>
    <li>Hit the Code button on the left.</li>
    <li>Paste a code from the table above.</li>
  </ol>
  <p>If it fails, re-check join/like, then assume the code died and wait for the table update.</p>
</section>
<section class="section">
  <h2>Where new ones show up</h2>
  <p>Milestone posts on Discord and the Roblox community page are the usual source. Random “trust me bro” images in chat are how people type expired codes for ten minutes. Official links are on the <a href="/community/">community page</a>.</p>
</section>
<section class="section faq">
  <h2>Common questions</h2>
  <details open>
    <summary>Do codes expire?</summary>
    <p>Yeah. Sometimes fast. If a code in the table suddenly fails, it's probably dead — tell us / check again after the next cross-check.</p>
  </details>
  <details>
    <summary>When should I spend rerolls?</summary>
    <p>Right before you start a life you care about. Mid-life panic rerolls are how you burn Pick stacks on a sheet you're about to throw anyway.</p>
  </details>
  <details>
    <summary>Gene or Pick first?</summary>
    <p>Whole sheet looks wrong → Gene. One trait is the problem → Pick. Read the multipliers before either.</p>
  </details>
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
    intro = HUB_INTROS.get(slug, f"<p>{escape(blurb)}</p>")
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
  <h2>Before you click around</h2>
  {intro}
</section>
<section class="section">
  <h2>Guides in this section</h2>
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


ARTICLES: dict = {}


def register_articles():
    global ARTICLES
    ARTICLES = load_articles()


def community_page() -> str:
    body = f"""
<h1>Community links</h1>
<p class="lede">Official places only. If a code screenshot isn't coming from one of these, treat it like spam until it redeems in-game.</p>
{ad()}
<section class="section">
  <h2>Roblox community group</h2>
  <p>You usually need to be in the group (and have liked the experience) before codes work. Do that once and stop wondering why the UI rejects everything.</p>
  <p><a class="btn btn-primary" href="https://www.roblox.com/communities/652086025/Jujutsu-Civilization" rel="noopener noreferrer" target="_blank">Open Roblox community</a></p>
</section>
<section class="section">
  <h2>Game page</h2>
  <p>Launch / like from here. Also the boring-but-correct place to confirm you're on the real experience and not a clone with a similar name.</p>
  <p><a class="btn" href="https://www.roblox.com/games/140358251544069/Jujutsu-Civilization" rel="noopener noreferrer" target="_blank">Open on Roblox</a></p>
</section>
<section class="section">
  <h2>Discord</h2>
  <p>Milestone codes show up in announcement-style channels when the game hits CCU / likes / update beats. DMs from strangers offering “private codes” are almost never real.</p>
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
<h1>Updates</h1>
<p class="lede">Newest stuff first. This isn't a full patch dump — just what players actually feel: codes and big system notes.</p>
{ad()}
<section class="section">
  <h2>Timeline</h2>
  <div class="panel">
    <h3>2026-12-13 · Game goes live on record</h3>
    <p>Roblox game record shows up for Jujutsu Civilization. Early code chatter includes <span class="code-pill">10SHADOW</span>, <span class="code-pill">1KLIKES</span>, <span class="code-pill">700CCU</span>, and <span class="code-pill">RIKA</span>.</p>
  </div>
  <div class="panel" style="margin-top:.75rem">
    <h3>2026-12-21 · Code re-check</h3>
    <p>Those four still redeem according to public lists. Expired archive still empty. If one dies tomorrow, it'll move — codes don't get loyalty points.</p>
  </div>
</section>
<section class="section">
  <h2>Note</h2>
  <p>After a real patch, re-test in-game. Guides lag. Your client doesn't.</p>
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
<p>{escape(BRAND)} is a static informational site. We do not ask you to create an account and we do not run a member database.</p>
<p>If advertising partners (for example Google AdSense) are enabled, those partners may use cookies or similar tech to show ads and measure traffic under their own policies. You can usually control ad cookies through your browser or the partner’s opt-out tools.</p>
<p>Server or CDN logs may keep basic request data (IP, user agent, timestamps) for security and debugging. We do not knowingly collect personal information from children.</p>
<p>Questions: contact the site operator via the email listed on the domain WHOIS / hosting account once the domain is live.</p>
"""
        return page(
            path="/privacy-policy/",
            title="Privacy Policy",
            description="Privacy Policy for Jujutsu Civ Hub — how this unofficial fan site handles cookies, ads, and logs.",
            active_nav=None,
            body=body,
            crumbs=[("/", "Home"), ("/privacy-policy/", "Privacy Policy")],
        )

    if kind == "terms":
        body = f"""
<h1>Terms of Service</h1>
<p>Last updated {UPDATED}</p>
<p>By using {escape(BRAND)}, you agree to these terms.</p>
<p>This is an unofficial fan site about the Roblox experience Jujutsu Civilization. It is not affiliated with, endorsed by, or sponsored by Roblox Corporation or the game’s developers.</p>
<p>Guides, code lists, and tier notes are provided as-is. Game systems change. Codes expire. Always confirm in-game before you rely on anything written here.</p>
<p>Do not use the site for scams, phishing, account theft, or anything illegal. We may update these terms by posting a new version on this page.</p>
"""
        return page(
            path="/terms-of-service/",
            title="Terms of Service",
            description="Terms of Service for Jujutsu Civ Hub, an unofficial Jujutsu Civilization fan site.",
            active_nav=None,
            body=body,
            crumbs=[("/", "Home"), ("/terms-of-service/", "Terms of Service")],
        )

    if kind == "copyright":
        body = f"""
<h1>Copyright</h1>
<p>Last updated {UPDATED}</p>
<p><strong>Roblox</strong>, the Roblox logo, and related marks belong to Roblox Corporation. <strong>Jujutsu Civilization</strong> and its in-game assets belong to their respective developers and rights holders. <strong>Jujutsu Kaisen</strong> and related characters/names belong to their respective copyright owners. This site is not affiliated with any of them.</p>
<p>Original text on {escape(BRAND)} (guides, layout copy, our own wording) is produced for this fan resource. Official game thumbnails or icons used for identification remain the property of their owners and are used here for reference only.</p>
<p>If you believe something on this site infringes your copyright, email the site operator with the URL, a description of the work, and proof you own the rights. We will review and remove or replace material where appropriate.</p>
"""
        return page(
            path="/copyright/",
            title="Copyright",
            description="Copyright and trademark notice for Jujutsu Civ Hub, including Roblox and game IP disclaimers.",
            active_nav=None,
            body=body,
            crumbs=[("/", "Home"), ("/copyright/", "Copyright")],
        )

    # about
    body = f"""
<h1>About</h1>
<p>{escape(BRAND)} is a small unofficial hub for the Roblox game Jujutsu Civilization — codes, clans, tier notes, and the early-game loops people usually mess up (wood, stone, walls).</p>
<p>It is not an official wiki and not connected to the developers or Roblox. We keep pages short enough to update when codes change, and we link out to the official Roblox community when you need join/like requirements.</p>
<p>If a guide is wrong after a patch, assume the game won. Fix in-game first, then check back here after the next update pass.</p>
<p>Related: <a href="/privacy-policy/">Privacy Policy</a> · <a href="/terms-of-service/">Terms of Service</a> · <a href="/copyright/">Copyright</a></p>
"""
    return page(
        path="/about/",
        title="About",
        description="About Jujutsu Civ Hub — an unofficial fan site for Jujutsu Civilization on Roblox.",
        active_nav=None,
        body=body,
        crumbs=[("/", "Home"), ("/about/", "About")],
    )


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
    write("/about/", legal("about"))
    urls.append("/about/")
    write("/privacy-policy/", legal("privacy"))
    urls.append("/privacy-policy/")
    write("/terms-of-service/", legal("terms"))
    urls.append("/terms-of-service/")
    write("/copyright/", legal("copyright"))
    urls.append("/copyright/")

    (ROOT / "robots.txt").write_text(
        "\n".join(
            [
                "User-agent: *",
                "Allow: /",
                "",
                "# AI search / answer crawlers (explicit allow)",
                "User-agent: OAI-SearchBot",
                "Allow: /",
                "",
                "User-agent: GPTBot",
                "Allow: /",
                "",
                "User-agent: ChatGPT-User",
                "Allow: /",
                "",
                "User-agent: PerplexityBot",
                "Allow: /",
                "",
                "User-agent: ClaudeBot",
                "Allow: /",
                "",
                "User-agent: anthropic-ai",
                "Allow: /",
                "",
                "User-agent: Google-Extended",
                "Allow: /",
                "",
                "User-agent: Bingbot",
                "Allow: /",
                "",
                "User-agent: Googlebot",
                "Allow: /",
                "",
                f"Sitemap: {SITE}/sitemap.xml",
                "",
            ]
        ),
        encoding="utf-8",
    )
    (ROOT / "llms.txt").write_text(
        "\n".join(
            [
                "# Jujutsu Civ Hub",
                "",
                "> Unofficial Roblox fan hub for Jujutsu Civilization: working codes, survival routes, schools, combat tier list, and life-cycle guides.",
                "",
                "Jujutsu Civilization is a Roblox survival RPG with clan and cursed-technique systems. This site is not affiliated with Roblox or the game developers.",
                "",
                "## Core pages",
                f"- [Home / Codes]({SITE}/): Active Jujutsu Civilization codes",
                f"- [Codes]({SITE}/codes/): Gene and Pick Reroll codes with redeem steps",
                f"- [Survival]({SITE}/survival/): Wood, stone, crafting, beginner route",
                f"- [Schools]({SITE}/schools/): Town Hall, walls, jobs, village building",
                f"- [Combat]({SITE}/combat/): Techniques, school conflicts, tier list",
                f"- [Life]({SITE}/life/): Clans, traits, family, death and rebirth",
                "",
                "## Popular guides",
                f"- [Beginner guide]({SITE}/survival/jujutsu-civilization-beginner-guide/): First-life route",
                f"- [Tier list]({SITE}/combat/jujutsu-civilization-tier-list/): Techniques and clans",
                f"- [How to start a school]({SITE}/schools/jujutsu-civilization-how-to-start-a-school/)",
                f"- [What happens when you die]({SITE}/life/jujutsu-civilization-what-happens-when-you-die/)",
                f"- [Traits & rerolls]({SITE}/life/jujutsu-civilization-traits/)",
                "",
                "## Community",
                f"- [Community links]({SITE}/community/): Official Roblox group and game page",
                f"- [Updates]({SITE}/updates/): Code drops and timeline",
                "",
                "## Optional",
                f"- [Sitemap]({SITE}/sitemap.xml)",
                f"- [About]({SITE}/about/)",
                f"- [Privacy]({SITE}/privacy-policy/)",
                "",
            ]
        ),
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

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gen_site.py — Generate the GameHub static site from data/games.json (zero third-party deps).

Usage:
    python tools/gen_site.py

Output (written to repo root, which is the GitHub Pages publish root):
    index.html         Home: hero + category sections + game cards
    games/<slug>.html  One page per game (Article + FAQPage schema / iframe / original content / related games)
    sitemap.xml        All URLs (for Google Search Console)
    robots.txt         Allow all + sitemap pointer

Workflow:
    1. Produce content with the geo-content-optimizer skill -> fill data/games.json
    2. Run this script -> regenerate every page
    3. git push -> GitHub Pages auto-publishes
"""
import datetime
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "games.json")


def esc(value):
    """HTML-escape titles/bodies so quotes and angle brackets never break the page."""
    return html.escape(str(value), quote=True)


def plain(value):
    """Strip ** from feed-sourced snippets, then escape.

    Card blurbs are truncated, so emitting <strong> there could cut a tag in
    half. Plain text is the safe form for previews.
    """
    return esc(str(value).replace("**", ""))


def inline(text):
    """Escape inline text, then render **bold** as <strong>.

    Escaping happens first so a literal '<' can never reach the page, then the
    only surviving markup is the one we emit ourselves.
    """
    e = esc(text)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", e)


def render_body(text):
    """Lightweight body renderer for section text.

    Supports `- ` unordered lists and `|` pipe tables (first row = header,
    a `---` separator row is skipped). Every other line stays a plain <p>.
    Inline HTML inside the source is escaped, never executed.
    """
    raw = str(text).strip().splitlines()
    out = []
    i = 0
    while i < len(raw):
        line = raw[i].strip()
        if not line:
            i += 1
            continue
        # Unordered list block
        if line.startswith("- "):
            items = []
            while i < len(raw) and raw[i].strip().startswith("- "):
                items.append(raw[i].strip()[2:])
                i += 1
            out.append("<ul>" + "".join(f"<li>{inline(it)}</li>" for it in items) + "</ul>")
            continue
        # Pipe table block: at least 2 consecutive lines containing '|'
        if "|" in line:
            rows = []
            while i < len(raw) and "|" in raw[i].strip():
                rows.append([c.strip() for c in raw[i].strip().strip("|").split("|")])
                i += 1
            if len(rows) >= 2:
                # Skip a separator row made only of dashes/colons
                if all(set(r) <= set("-: ") for r in rows[1]):
                    rows.pop(1)
                if rows:
                    thead = "".join(f"<th>{inline(c)}</th>" for c in rows[0])
                    trs = "".join(
                        "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>"
                        for r in rows[1:]
                    )
                    out.append(
                        f'<table class="cmp-table"><thead><tr>{thead}</tr></thead>'
                        f"<tbody>{trs}</tbody></table>"
                    )
                    continue
        out.append(f"<p>{inline(line)}</p>")
        i += 1
    return "\n".join(out)


def load():
    with open(DATA, "r", encoding="utf-8-sig") as f:
        return json.load(f)


def slugify(title_en):
    """Turn an English title into a URL slug."""
    s = re.sub(r"[^a-z0-9]+", "-", title_en.lower()).strip("-")
    return s or "game"


# ---------- Schema ----------

def schema_article(game, site):
    url = f"{site['domain']}/games/{game['slug']}.html"
    date = game.get("date", datetime.date.today().isoformat())
    return {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": f"{game['title']} — Play Online Free",
        "description": game.get("description", game.get("summary", "")),
        "url": url,
        "datePublished": date,
        "dateModified": date,
        "inLanguage": "en-US",
    }


def schema_faq(game):
    faqs = game.get("faq", [])
    if not faqs:
        return None
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": f["q"],
             "acceptedAnswer": {"@type": "Answer", "text": f["a"]}}
            for f in faqs
        ],
    }


def schema_breadcrumb(game, site, cat):
    """Home > category hub > game.

    The breadcrumb is also the main internal link *into* each hub page: 62 game
    pages pointing up beats 6 links from the homepage, which is what the hubs
    had before and why Google took so long to pick them up.
    """
    items = [{"@type": "ListItem", "position": 1, "name": "Home",
              "item": f"{site['domain']}/"}]
    if cat:
        items.append({"@type": "ListItem", "position": 2, "name": cat.get("name", cat["slug"]),
                      "item": f"{site['domain']}/{cat['slug']}.html"})
    items.append({"@type": "ListItem", "position": len(items) + 1, "name": game["title"],
                  "item": f"{site['domain']}/games/{game['slug']}.html"})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": items}


# ---------- Page rendering ----------

def related_games(game, all_games, n=3):
    """Prefer same category, then fill with others; never include self."""
    same = [g for g in all_games if g["category"] == game["category"] and g["slug"] != game["slug"]]
    others = [g for g in all_games if g["category"] != game["category"] and g["slug"] != game["slug"]]
    return (same + others)[:n]


def render_game_page(game, site, all_games, all_cats=None):
    title = f"{game['title']} — Play Online Free"
    canon = f"{site['domain']}/games/{game['slug']}.html"
    hub = cat_for_game(game, all_cats)
    blocks = [schema_article(game, site)]
    faq_schema = schema_faq(game)
    if faq_schema:
        blocks.append(faq_schema)
    if hub:
        blocks.append(schema_breadcrumb(game, site, hub))
    jsonld = "\n".join(
        f'<script type="application/ld+json">{json.dumps(b, ensure_ascii=False)}</script>'
        for b in blocks
    )

    sections = "\n".join(
        f'<section class="content-block">\n<h2>{esc(s["h2"])}</h2>\n{render_body(s["body"])}</section>'
        for s in game.get("sections", [])
    )

    faq_html = ""
    if game.get("faq"):
        items = "\n".join(
            f"<li class=\"faq-item\"><h3>{esc(f['q'])}</h3><p>{esc(f['a'])}</p></li>"
            for f in game["faq"]
        )
        faq_html = (
            "<section class=\"content-block\">\n"
            "<h2>Frequently Asked Questions</h2>\n"
            f"<ul class=\"faq-list\">{items}</ul>\n</section>"
        )

    rel = related_games(game, all_games)
    rel_html = ""
    if rel:
        cards = "\n".join(
            f'<a class="card" href="../games/{g["slug"]}.html">'
            + (f'<img class="card-thumb" src="{esc(g["thumbnail"])}" alt="{esc(g["title"])}" loading="lazy">'
               if g.get("thumbnail") else "")
            + f'<div class="card-body">'
            f'<span class="card-tag tag-{esc(g["category"])}">{esc(g["category"])}</span>'
            f'<strong>{esc(g["title"])}</strong>'
            f'<em>{plain(g.get("summary", ""))[:90]}</em>'
            f'<span class="card-arrow">Play now →</span></div></a>'
            for g in rel
        )
        rel_html = (
            "<section class=\"related\">\n"
            "<h2>More Games You'll Love</h2>\n"
            f"<div class=\"card-grid\">{cards}</div>\n</section>"
        )

    if hub:
        crumbs = (
            f'<nav class="crumbs"><a href="../index.html">Home</a>'
            f'<span class="sep">/</span>'
            f'<a href="../{esc(hub["slug"])}.html">{esc(hub.get("name", hub["slug"]))}</a>'
            f'<span class="sep">/</span><span>{esc(game["title"])}</span></nav>'
        )
        hub_cta = (
            f'<p class="tip"><a href="../{esc(hub["slug"])}.html">← See all '
            f'{len(category_games(hub, all_games))} free games in this category</a></p>'
        )
    else:
        crumbs = (f'<nav class="crumbs"><a href="../index.html">Home</a>'
                  f'<span class="sep">/</span><span>{esc(game["category"])}</span></nav>')
        hub_cta = ""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(game.get('description', game.get('summary', '')))}">
<meta name="keywords" content="{esc(', '.join(game.get('keywords', [])))}">
<link rel="canonical" href="{esc(canon)}">
<link rel="stylesheet" href="../assets/style.css">
{jsonld}
</head>
<body>
<header class="site-header">
  <a class="brand" href="../index.html"><span class="logo">G</span>GameHub</a>
  <a class="header-link" href="../index.html">← All Games</a>
</header>
<main class="wrap">
  <article class="game-page">
    {crumbs}
    <h1>Play {esc(game['title'])} Online</h1>
    <p class="lead">{plain(game.get('summary', ''))}</p>

    <div class="game-card">
      <div class="game-frame">
        <iframe src="{esc(game['embed_url'])}"
                title="{esc(game['title'])} — play online"
                loading="lazy" allowfullscreen></iframe>
      </div>
    </div>
    <p class="tip">Game provided by a third-party platform. If it fails to load, refresh the page.</p>

    <div class="content">
{sections}
{faq_html}
    </div>
{hub_cta}
  </article>
{rel_html}
</main>
<footer class="site-footer">
  <p>© {datetime.date.today().year} {esc(site['name'])} · Free online games for fun · Game content © their respective platforms</p>
</footer>
</body>
</html>
"""


def category_games(cat, all_games):
    """Games belonging to a landing page (may aggregate several raw categories)."""
    return [g for g in all_games if g["category"] in cat["include"]]


def cat_for_game(game, all_cats):
    """The landing page a game belongs to (include lists may cover several raw cats)."""
    for c in all_cats or []:
        if game["category"] in c["include"]:
            return c
    return None


def render_category_page(cat, site, all_games, all_cats):
    """A category landing page: editorial copy + every game in that family.

    One page can rank for a whole family of queries, which 62 thin game pages
    cannot. Cards link down to the individual game pages, so this page also acts
    as an internal linking hub.
    """
    games = category_games(cat, all_games)
    canon = f"{site['domain']}/{cat['slug']}.html"
    date = cat.get("date", datetime.date.today().isoformat())

    blocks = [{
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": cat["h1"],
        "description": cat["description"],
        "url": canon,
        "datePublished": date,
        "dateModified": date,
        "inLanguage": "en-US",
    }]
    if cat.get("faq"):
        blocks.append({
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": f["q"],
                 "acceptedAnswer": {"@type": "Answer", "text": f["a"]}}
                for f in cat["faq"]
            ],
        })
    jsonld = "\n".join(
        f'<script type="application/ld+json">{json.dumps(b, ensure_ascii=False)}</script>'
        for b in blocks
    )

    sections = "\n".join(
        f'<section class="content-block">\n<h2>{esc(s["h2"])}</h2>\n{render_body(s["body"])}</section>'
        for s in cat.get("sections", [])
    )

    cards = "\n".join(
        f'<a class="card" href="games/{esc(g["slug"])}.html">'
        + (f'<img class="card-thumb" src="{esc(g["thumbnail"])}" alt="{esc(g["title"])}" loading="lazy">'
           if g.get("thumbnail") else "")
        + f'<div class="card-body">'
        f'<span class="card-tag tag-{esc(g["category"])}">{esc(g["category"])}</span>'
        f'<strong>{esc(g["title"])}</strong>'
        f'<em>{plain(g.get("summary", ""))[:110]}</em>'
        f'<span class="card-arrow">Play now →</span></div></a>'
        for g in games
    )

    faq_html = ""
    if cat.get("faq"):
        items = "\n".join(
            f"<li class=\"faq-item\"><h3>{esc(f['q'])}</h3><p>{esc(f['a'])}</p></li>"
            for f in cat["faq"]
        )
        faq_html = (
            "<section class=\"content-block\">\n"
            "<h2>Frequently Asked Questions</h2>\n"
            f"<ul class=\"faq-list\">{items}</ul>\n</section>"
        )

    others = [c for c in all_cats if c["slug"] != cat["slug"]]
    other_html = ""
    if others:
        links = "".join(
            f'<a class="pill" href="{esc(c["slug"])}.html">{esc(c["name"])}'
            f'<span class="pill-count">{len(category_games(c, all_games))}</span></a>'
            for c in others
        )
        other_html = (
            '<section class="picks">\n'
            "<h2>Browse Other Categories</h2>\n"
            f'<div class="hero-pills">{links}</div>\n</section>'
        )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(cat['title'])}</title>
<meta name="description" content="{esc(cat['description'])}">
<link rel="canonical" href="{esc(canon)}">
<link rel="stylesheet" href="assets/style.css">
{jsonld}
</head>
<body>
<header class="site-header">
  <a class="brand" href="index.html"><span class="logo">G</span>GameHub</a>
  <a class="header-link" href="index.html">← All Games</a>
</header>
<main class="wrap">
  <article class="game-page">
    <nav class="crumbs"><a href="index.html">Home</a><span class="sep">/</span><span>{esc(cat['name'])}</span></nav>
    <h1>{esc(cat['h1'])}</h1>
    <p class="lead">{esc(cat['lead'])}</p>

    <section class="cat-section">
      <div class="section-head"><h2>All {len(games)} {esc(cat['name'])}</h2><span class="count">{len(games)}</span></div>
      <div class="card-grid">{cards}</div>
    </section>

    <div class="content">
{sections}
{faq_html}
    </div>
  </article>
{other_html}
</main>
<footer class="site-footer">
  <p>© {datetime.date.today().year} {esc(site['name'])} · Free online games for fun · Game content © their respective platforms</p>
</footer>
</body>
</html>
"""


def render_index(site, all_games, all_cats=None):
    all_cats = all_cats or []
    categories = {}
    for g in all_games:
        categories.setdefault(g["category"], []).append(g)

    hero_pills = "".join(
        f'<a class="pill" href="#cat-{esc(cat)}">{esc(cat)}<span class="pill-count">{len(games)}</span></a>'
        for cat, games in categories.items()
    )

    # ---- Editor's Picks block ----
    by_slug = {g["slug"]: g for g in all_games}
    picks_html = ""
    picks = site.get("picks", [])
    if picks:
        cards = []
        for p in picks:
            g = by_slug.get(p["slug"])
            if not g:
                continue
            mins = p.get("mins", "")
            cards.append(
                f'<a class="card" href="games/{esc(g["slug"])}.html">'
                + (f'<img class="card-thumb" src="{esc(g["thumbnail"])}" alt="{esc(g["title"])}" loading="lazy">'
                   if g.get("thumbnail") else "")
                + f'<div class="card-body">'
                f'<span class="card-tag tag-{esc(g["category"])}">{esc(g["category"])}</span>'
                f'<strong>{esc(g["title"])}</strong>'
                f'<em>{esc(p["reason"])}</em>'
                + (f'<span class="picks-mins">⏱ {esc(mins)}</span>' if mins else "")
                + f'<span class="card-arrow">Play now →</span></div></a>'
            )
        if cards:
            picks_html = (
                '<section class="picks">\n'
                "<h2>Editor's Picks: 5 Games to Play Right Now</h2>\n"
                '<p class="picks-sub">Short on time? Start here — every pick is free, runs instantly in your browser, '
                'and is worth a quick session.</p>\n'
                f'<div class="card-grid">{"".join(cards)}</div>\n</section>'
            )

    # ---- Category landing pages ----
    landings_html = ""
    if all_cats:
        pills = "".join(
            f'<a class="pill" href="{esc(c["slug"])}.html">{esc(c.get("name", c["slug"]))}'
            f'<span class="pill-count">{len(category_games(c, all_games))}</span></a>'
            for c in all_cats
        )
        landings_html = (
            '<section class="picks">\n'
            "<h2>Browse by Category</h2>\n"
            '<p class="picks-sub">One page per family — the full list plus a guide to picking the '
            'right title.</p>\n'
            f'<div class="hero-pills">{pills}</div>\n</section>'
        )

    blocks = []
    for cat, games in categories.items():
        cards = "\n".join(
            f'<a class="card" href="games/{esc(g["slug"])}.html">'
            + (f'<img class="card-thumb" src="{esc(g["thumbnail"])}" alt="{esc(g["title"])}" loading="lazy">'
               if g.get("thumbnail") else "")
            + f'<div class="card-body">'
            f'<span class="card-tag tag-{esc(g["category"])}">{esc(g["category"])}</span>'
            f'<strong>{esc(g["title"])}</strong>'
            f'<em>{plain(g.get("summary", ""))[:100]}</em>'
            f'<span class="card-arrow">Play now →</span></div></a>'
            for g in games
        )
        blocks.append(
            f'<section class="cat-section" id="cat-{esc(cat)}">\n'
            f'<div class="section-head"><h2>{esc(cat.capitalize())} Games</h2><span class="count">{len(games)}</span></div>\n'
            f'<div class="card-grid">{cards}</div>\n</section>'
        )

    # ---- Site FAQ block + FAQPage schema ----
    faq_html = ""
    faq_schema = ""
    site_faqs = site.get("faq", [])
    if site_faqs:
        items = "\n".join(
            f'<li class="faq-item"><h3>{esc(f["q"])}</h3><p>{esc(f["a"])}</p></li>'
            for f in site_faqs
        )
        faq_html = (
            '<section class="picks">\n'
            "<h2>Frequently Asked Questions</h2>\n"
            f'<ul class="faq-list">{items}</ul>\n</section>'
        )
        faq_schema = (
            '<script type="application/ld+json">'
            + json.dumps({
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": f["q"],
                     "acceptedAnswer": {"@type": "Answer", "text": f["a"]}}
                    for f in site_faqs
                ],
            }, ensure_ascii=False)
            + "</script>"
        )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(site['name'])} — Free Online Games, Play Instantly</title>
<meta name="description" content="{esc(site['description'])}">
<meta name="keywords" content="{esc(site['keywords'])}">
<link rel="canonical" href="{esc(site['domain'])}/">
<link rel="stylesheet" href="assets/style.css">
{faq_schema}
</head>
<body>
<header class="site-header">
  <span class="brand"><span class="logo">G</span>{esc(site['name'])}</span>
</header>
<section class="hero">
  <h1>Play Free Online Games Instantly</h1>
  <p class="hero-sub">{esc(site['description'])}</p>
  <div class="hero-pills">{hero_pills}</div>
</section>
<main class="wrap">
  <p class="lead">{len(all_games)} games and counting — new titles added regularly.</p>
{picks_html}
{landings_html}
{''.join(blocks)}
{faq_html}
</main>
<footer class="site-footer">
  <p>© {datetime.date.today().year} {esc(site['name'])} · Free online games for fun · Game content © their respective platforms</p>
</footer>
</body>
</html>
"""


def render_sitemap(site, all_games, today, all_cats=None):
    """lastmod must reflect the real modification date of each page.

    Stamping `today` on every URL makes Google treat the whole site as changed
    on every build, which dilutes recrawl budget and weakens the signal for the
    handful of pages that actually changed. Each game carries its own `date`
    (bumped only when its content is edited); the homepage uses the newest one.
    """
    all_cats = all_cats or []
    entries = []
    # The homepage must carry its own date: it only really changes when the card
    # list changes (games added/removed, names or picks edited). Folding a game's
    # date or `today` in here would restamp the homepage on every build and
    # reintroduce the "whole site changed" signal we are avoiding.
    home_lastmod = site.get("date") or max(g.get("date", today) for g in all_games)
    entries.append((f"{site['domain']}/", home_lastmod, "1.0"))
    entries += [
        (f"{site['domain']}/{c['slug']}.html", c.get("date", today), "0.9")
        for c in all_cats
    ]
    entries += [
        (f"{site['domain']}/games/{g['slug']}.html", g.get("date", today), "0.8")
        for g in all_games
    ]
    items = "\n".join(
        f"  <url><loc>{u}</loc><lastmod>{d}</lastmod><changefreq>weekly</changefreq><priority>{p}</priority></url>"
        for u, d, p in entries
    )
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{items}
</urlset>
"""


def main():
    data = load()
    site = data["site"]
    games = data["games"]
    cats = data.get("categories", [])

    today = datetime.date.today().isoformat()
    for g in games:
        g.setdefault("slug", slugify(g.get("title_en", g["title"])))
        g.setdefault("date", today)

    games_dir = os.path.join(ROOT, "games")
    os.makedirs(games_dir, exist_ok=True)

    for g in games:
        path = os.path.join(games_dir, f"{g['slug']}.html")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(render_game_page(g, site, games, cats))
        print(f"[gen] {path}")

    for c in cats:
        path = os.path.join(ROOT, f"{c['slug']}.html")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(render_category_page(c, site, games, cats))
        print(f"[gen] {path}")

    index_path = os.path.join(ROOT, "index.html")
    with open(index_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(render_index(site, games, cats))
    print(f"[gen] {index_path}")

    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
        f.write(render_sitemap(site, games, today, cats))
    print(f"[gen] {os.path.join(ROOT, 'sitemap.xml')}")

    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("User-agent: *\nAllow: /\n\nSitemap: " + site["domain"] + "/sitemap.xml\n")
    print(f"[gen] {os.path.join(ROOT, 'robots.txt')}")

    print(f"[gen] Done: {len(games)} games, {len(cats)} category pages, {len(games) + len(cats) + 3} files generated")


if __name__ == "__main__":
    sys.exit(main())

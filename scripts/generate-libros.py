#!/usr/bin/env python3
"""Generate static /libros/ pages for GitHub Pages.

Reads libros/data/catalog.json and each book's JSON, then writes:
  libros/index.html
  libros/<slug>/index.html
  libros/<slug>/<nn>/index.html

Run from the repo root:
  python3 scripts/generate-libros.py
"""
from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIBROS = ROOT / "libros"
CATALOG_PATH = LIBROS / "data" / "catalog.json"
SITE = "https://rookieworks.github.io"


def e(value: object) -> str:
    return html.escape(str(value), quote=True)


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def chrome(title: str, description: str, canonical: str, og_image: str | None = None) -> str:
    image = og_image or f"{SITE}/og.png"
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{e(canonical)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Rookie Works">
<meta property="og:locale" content="es_ES">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{e(canonical)}">
<meta property="og:image" content="{e(image)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(description)}">
<meta name="twitter:image" content="{e(image)}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#F5F3EE" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0E0E0C" media="(prefers-color-scheme: dark)">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,600;1,9..144,600&family=Inter:wght@400;500&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/libros/libros.css">
<script>
(function(){{
  try {{
    var q=new URLSearchParams(location.search).get('lang');
    var lang=(q==='en'||q==='es')?q:(localStorage.getItem('rw-lang')==='en'?'en':'es');
    document.documentElement.lang=lang;
    var theme=localStorage.getItem('rw-theme');
    if(theme) document.documentElement.setAttribute('data-theme', theme);
  }} catch (err) {{}}
}})();
</script>
</head>
"""


def header(current: str) -> str:
    books_current = ' aria-current="page"'
    plate_attr = f' data-plate-page="{current}"' if current not in ("books", "catalog", "home") and len(current) == 2 else ""
    return f"""<body{plate_attr}>
<a class="skip" href="#main" data-i18n="skip">Saltar al contenido</a>
<header>
  <div class="wrap bar">
    <a class="mark" href="/" data-lang-href="/">Rookie Works<span class="dot" aria-hidden="true"></span></a>
    <div class="navlinks">
      <a class="nlink keep" href="/libros/" data-lang-href="/libros/"{books_current} data-i18n="nav_books">libros</a>
      <div class="tools">
        <div class="langpick" role="group" aria-label="Idioma / Language">
          <button type="button" data-set-lang="es" aria-pressed="true">ES</button>
          <button type="button" data-set-lang="en" aria-pressed="false">EN</button>
        </div>
        <button class="iconbtn" id="theme" aria-label="Cambiar tema"></button>
      </div>
    </div>
  </div>
</header>
"""


def footer() -> str:
    return """<footer>
  <div class="wrap foot">
    <span>© <span id="year">2026</span> Rookie Works</span>
    <a href="/" data-lang-href="/" data-i18n="foot_home">Inicio</a>
    <a href="/libros/" data-lang-href="/libros/" data-i18n="nav_books">libros</a>
    <span class="made"><i>◆</i> <span data-i18n="foot_made">Hecho en Venezuela</span></span>
  </div>
</footer>
<script src="/libros/libros.js"></script>
</body>
</html>
"""


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def generate_catalog(catalog: dict) -> None:
    series = catalog["series"]
    cards = []
    for book in catalog.get("books", []):
        if book.get("status") != "available":
            continue
        cw = book.get("cover_width", 1000)
        ch = book.get("cover_height", 1000)
        cards.append(f"""    <a class="card" href="/libros/{e(book['slug'])}/" data-lang-href="/libros/{e(book['slug'])}/" data-book-card="{e(book['slug'])}">
      <div class="covers">
        <img src="{e(book['cover_es'])}" alt="{e(book['title_es'])}" width="{e(cw)}" height="{e(ch)}" loading="lazy">
        <img src="{e(book['cover_en'])}" alt="{e(book['title_en'])}" width="{e(cw)}" height="{e(ch)}" loading="lazy">
      </div>
      <p class="chip" data-i18n="available">Disponible</p>
      <h3 data-book-title>{e(book['title_es'])}</h3>
      <p data-book-blurb>{e(book['blurb_es'])}</p>
      <div class="card-foot"><span class="playbtn" data-i18n="open_gallery">Ver las fotos →</span></div>
    </a>""")
    for item in catalog.get("upcoming", []):
        cards.append(f"""    <article class="card ghost" data-upcoming="{e(item['slug'])}">
      <span class="plus">+</span>
      <p class="chip" data-book-note>{e(item.get('note_es', 'Próximamente'))}</p>
      <h3 data-book-title>{e(item['title_es'])}</h3>
    </article>""")

    page = (
        chrome(
            f"{series['title_es']} — R. Fermín",
            series["intro_es"],
            f"{SITE}/libros/",
        )
        + header("catalog").replace("<body>", '<body data-catalog-src="/libros/data/catalog.json">')
        + f"""<main id="main">
<section class="hero wrap">
  <p class="eyebrow">&gt; <b>r. fermín</b> — <span data-i18n="catalog_eyebrow">serie de viaje</span></p>
  <h1 data-series="title">{e(series['title_es'])}</h1>
  <p class="sub" data-series="intro">{e(series['intro_es'])}</p>
  <p class="meta" data-i18n="catalog_meta">{e(series['author'])} · paisajes reales</p>
</section>
<section class="section wrap">
  <div class="cards">
{chr(10).join(cards)}
  </div>
</section>
</main>
"""
        + footer()
    )
    write(LIBROS / "index.html", page)


def generate_book(book: dict) -> None:
    slug = book["slug"]
    plates = book["plates"]
    total = f"{len(plates):02d}"
    figures = []
    for plate in plates:
        portrait = " portrait" if plate.get("height", 0) > plate.get("width", 1) else ""
        figures.append(f"""    <a class="plate{portrait}" href="/libros/{e(slug)}/{e(plate['slug'])}/" data-lang-href="/libros/{e(slug)}/{e(plate['slug'])}/" data-plate="{e(plate['slug'])}">
      <img src="/libros/{e(slug)}/{e(plate['image'])}" alt="{e(plate['title_es'])}" width="{e(plate.get('width', 1440))}" height="{e(plate.get('height', 960))}" loading="lazy">
      <div class="cap">
        <p class="num">{e(plate['slug'])} / {total}</p>
        <p class="ttl" data-plate-title>{e(plate['title_es'])}</p>
      </div>
    </a>""")

    isbn_bits = []
    if book.get("isbn_es"):
        isbn_bits.append(f"ISBN ES {e(book['isbn_es'])}")
    if book.get("isbn_en"):
        isbn_bits.append(f"ISBN EN {e(book['isbn_en'])}")
    isbn_html = " · ".join(isbn_bits)
    cover_w = book.get("cover_width", 1000)
    cover_h = book.get("cover_height", 1000)

    page = (
        chrome(
            f"{book['title_es']} — R. Fermín",
            book.get("description_es") or book["subtitle_es"],
            f"{SITE}/libros/{slug}/",
            og_image=f"{SITE}/libros/{slug}/cover-es.jpg",
        )
        + header("books").replace(
            "<body>",
            f'<body data-book-src="/libros/{e(slug)}/{e(book.get("_json", "gran_sabana.json"))}">',
        )
        + f"""<main id="main">
<section class="book-hero wrap">
  <div class="cover-pair">
    <figure>
      <img src="/libros/{e(slug)}/cover-es.jpg" alt="{e(book['title_es'])}" width="{e(cover_w)}" height="{e(cover_h)}">
      <figcaption data-i18n="covers_es">Edición en español</figcaption>
    </figure>
    <figure>
      <img src="/libros/{e(slug)}/cover-en.jpg" alt="{e(book['title_en'])}" width="{e(cover_w)}" height="{e(cover_h)}">
      <figcaption data-i18n="covers_en">Edición en inglés</figcaption>
    </figure>
  </div>
  <div>
    <p class="eyebrow">&gt; <b>{e(book['author'])}</b> — <span data-i18n="catalog_eyebrow">serie de viaje</span></p>
    <h1 data-book="title">{e(book['title_es'])}</h1>
    <p class="subtitle" data-book="subtitle">{e(book['subtitle_es'])}</p>
    <p class="desc" data-book="description">{e(book.get('description_es') or book['subtitle_es'])}</p>
    <p class="facts"><span>{total} <span data-i18n="plates_count">láminas</span></span>{(' · <span>' + isbn_html + '</span>') if isbn_html else ''}</p>
    <div class="kdp" id="kdp" data-kdp-es="{e(book.get('kdp_es') or '')}" data-kdp-en="{e(book.get('kdp_en') or '')}">
      <span data-i18n="kdp_pending">Los enlaces de Amazon KDP se publicarán aquí cuando estén disponibles.</span>
    </div>
  </div>
</section>
<section class="section wrap">
  <p class="eyebrow">// <span data-gallery-count>{len(plates)}</span> <span data-i18n="gallery_title">fotos originales</span></p>
  <h2><span data-gallery-count>{len(plates)}</span> <span data-i18n="gallery_title">fotos originales</span></h2>
  <p class="desc" data-i18n="gallery_lead" style="margin:-12px 0 28px;color:var(--ink-soft);max-width:52ch">Toca una lámina para ver la foto a color, pensada para usarse junto al libro impreso.</p>
  <div class="gallery">
{chr(10).join(figures)}
  </div>
</section>
</main>
"""
        + footer()
    )
    write(LIBROS / slug / "index.html", page)

    for i, plate in enumerate(plates):
        generate_plate(book, plate, plates[i - 1] if i else None, plates[i + 1] if i + 1 < len(plates) else None)


def generate_plate(book: dict, plate: dict, prev_plate: dict | None, next_plate: dict | None) -> None:
    slug = book["slug"]
    total = f"{len(book['plates']):02d}"
    note = plate.get("note_es") or plate.get("desc_es") or "Foto original a color de esta lámina."
    short_title = (book.get("title_es") or "").split(":")[0]
    prev_html = (
        f'<a href="/libros/{e(slug)}/{e(prev_plate["slug"])}/" data-lang-href="/libros/{e(slug)}/{e(prev_plate["slug"])}/" data-i18n="prev">← Anterior</a>'
        if prev_plate
        else '<span data-i18n="prev">← Anterior</span>'
    )
    next_html = (
        f'<a href="/libros/{e(slug)}/{e(next_plate["slug"])}/" data-lang-href="/libros/{e(slug)}/{e(next_plate["slug"])}/" data-i18n="next">Siguiente →</a>'
        if next_plate
        else '<span data-i18n="next">Siguiente →</span>'
    )
    page = (
        chrome(
            f"{plate['slug']} · {plate['title_es']} — {book['title_es']}",
            f"{plate['title_es']}. {note}",
            f"{SITE}/libros/{slug}/{plate['slug']}/",
            og_image=f"{SITE}/libros/{slug}/{plate['image']}",
        )
        + header(plate["slug"]).replace(
            f'<body data-plate-page="{plate["slug"]}">',
            f'<body data-plate-page="{e(plate["slug"])}" data-book-src="/libros/{e(slug)}/{e(book.get("_json", "gran_sabana.json"))}">',
        )
        + f"""<main id="main" class="wrap plate-page" data-plate-page="{e(plate['slug'])}">
  <p class="plate-kicker">{e(plate['slug'])} / {total}</p>
  <h1 data-plate-title>{e(plate['title_es'])}</h1>
  <p class="plate-note" data-plate-note>{e(note)}</p>
  <figure class="photo-frame">
    <img class="photo" src="/libros/{e(slug)}/{e(plate['image'])}" alt="{e(plate['title_es'])}" width="{e(plate.get('width', 1440))}" height="{e(plate.get('height', 960))}">
  </figure>
  <div class="photo-actions">
    <button class="btn" type="button" id="enlarge" data-i18n="enlarge">Ampliar foto</button>
    <a class="btn-ghost" href="/libros/{e(slug)}/{e(plate['image'])}" target="_blank" rel="noopener" data-i18n="full_photo">Ver completa</a>
  </div>
  <nav class="pager" aria-label="Láminas">
    {prev_html}
    {next_html}
  </nav>
  <div class="backlinks">
    <a href="/libros/{e(slug)}/" data-lang-href="/libros/{e(slug)}/" data-see-all>Ver las {len(book['plates'])} fotos de {e(short_title)}</a>
    <a href="/libros/" data-lang-href="/libros/" data-i18n="see_catalog">Catálogo de libros</a>
  </div>
</main>
<div class="lightbox" id="lightbox" aria-hidden="true">
  <button class="close" type="button" id="lightbox-close" data-i18n="close">Cerrar</button>
  <img src="/libros/{e(slug)}/{e(plate['image'])}" alt="{e(plate['title_es'])}">
</div>
"""
        + footer()
    )
    write(LIBROS / slug / plate["slug"] / "index.html", page)


def book_json_path(entry: dict) -> Path:
    data = entry.get("data", "")
    if data.startswith("/"):
        return ROOT / data.lstrip("/")
    return LIBROS / entry["slug"] / "gran_sabana.json"


def main() -> None:
    catalog = load_json(CATALOG_PATH)
    generate_catalog(catalog)
    for entry in catalog.get("books", []):
        if entry.get("status") != "available":
            continue
        book = load_json(book_json_path(entry))
        book["_json"] = entry.get("json") or Path(entry.get("data", "gran_sabana.json")).name
        book["cover_width"] = entry.get("cover_width", book.get("cover_width", 1000))
        book["cover_height"] = entry.get("cover_height", book.get("cover_height", 1000))
        generate_book(book)
    write_sitemap(catalog)
    print("Generated catalog, book indexes, plate pages, and sitemap entries.")


def write_sitemap(catalog: dict) -> None:
    path = ROOT / "sitemap.xml"
    text = path.read_text(encoding="utf-8")
    marker = "https://rookieworks.github.io/libros/"
    if marker in text:
        head, rest = text.split("  <url>\n    <loc>https://rookieworks.github.io/libros/</loc>", 1)
        # Keep the pre-libros portion; drop the previous libros block through </urlset>.
        prefix = head.rstrip() + "\n"
    else:
        prefix = text.split("</urlset>")[0].rstrip() + "\n"

    urls = [
        (f"{SITE}/libros/", "0.8"),
    ]
    for entry in catalog.get("books", []):
        if entry.get("status") != "available":
            continue
        slug = entry["slug"]
        urls.append((f"{SITE}/libros/{slug}/", "0.8"))
        book = load_json(book_json_path(entry))
        for plate in book.get("plates", []):
            urls.append((f"{SITE}/libros/{slug}/{plate['slug']}/", "0.6"))

    blocks = []
    for loc, pri in urls:
        blocks.append(
            "  <url>\n"
            f"    <loc>{loc}</loc>\n"
            "    <lastmod>2026-12-25</lastmod>\n"
            "    <changefreq>monthly</changefreq>\n"
            f"    <priority>{pri}</priority>\n"
            "  </url>"
        )
    path.write_text(prefix + "\n".join(blocks) + "\n</urlset>\n", encoding="utf-8")


if __name__ == "__main__":
    main()

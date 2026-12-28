"""Build the Not By Sight site from data/catalog.csv.

Standard library only. Screen reader first: one h1 per page, headings in
order, a skip link, real tables with captions and scoped headers, no
images, no scripts, nothing conveyed by colour alone.

    python src/build_site.py        -> writes site/
"""
from __future__ import annotations

import csv
import html
import re
import shutil
import sys
from collections import Counter, OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
DATA = ROOT / "data" / "catalog.csv"
OUT = ROOT / "site"

SITE_NAME = "Not By Sight"
TAGLINE = "Studies on blindness in the Bible"
# The custom domain for GitHub Pages. Pages takes the domain from a CNAME file
# in the published artifact, and site/ is generated (and gitignored), so it has
# to be written on every build or the domain is dropped on the next deploy.
DOMAIN = "blindnessinthebible.com"

KIND_ORDER = ["physical", "legal", "promise", "figurative", "other"]
KIND_TITLES = {
    "physical": "Physical blindness",
    "legal": "The law",
    "promise": "Promises that the blind will see",
    "figurative": "Blindness as a picture",
    "other": "The word appears, but the verse is not about blindness",
}
KIND_INTRO = {
    "physical": "Blind people in the story of Scripture: sight lost in old age, sight taken, sight given back, "
                "and the blind named among those God gathers and Jesus welcomes.",
    "legal": "What God commands about blind people, about blinding someone, about priests, and about blind animals "
             "brought for sacrifice.",
    "promise": "Promises that God will open the eyes of the blind or lead them. These may be meant physically, "
               "figuratively, or both, and are kept apart for that reason.",
    "figurative": "Blindness used as a picture: of leaders who cannot guide, of unbelief, of what a bribe does, "
                  "of grief. This group is listed now and studied later.",
    "other": "Three verses use the word for a blindfold.",
}
SUB_TITLES = {
    "person": "A blind person", "group": "Blind people as a group", "healing": "Sight given or restored",
    "struck": "Sight taken", "age": "Sight lost in old age", "god_makes": "God as maker of sighted and blind",
    "care": "Care and welcome", "protection": "Protection", "injury": "Blinding someone",
    "priesthood": "Priests", "sacrifice": "Blind animals in sacrifice", "restoration": "The blind will see",
    "leaders": "Blind guides and leaders", "people_of_god": "God's people called blind",
    "unbelief": "Unbelief", "bribe": "A bribe blinds", "simile": "Like the blind",
    "curse": "Curse or judgment", "grief": "Eyes failing from grief", "threat": "A threat to blind",
    "blindfold": "Blindfold", "possible": "Possibly poor sight; uncertain",
}
FOUND = {"word": "Uses the word", "described": "Described without the word"}
CONF = {"high": "Clear", "medium": "Open to another reading", "low": "Uncertain"}

import display  # noqa: E402  (colour sets, the reading-settings panel and its script)
import whats_new  # noqa: E402

CSS = display.theme_css() + """
* { box-sizing: border-box; }
body { margin:0; background:var(--bg); color:var(--fg); font: 1.125rem/1.6 Georgia, "Times New Roman", serif; }
.wrap { max-width: 60rem; margin: 0 auto; padding: 0 1rem; }
a { color: var(--link); text-decoration: underline; text-decoration-thickness: .08em; text-underline-offset: .15em; }
a:hover { text-decoration-thickness: .16em; }
:focus-visible { outline: 3px solid var(--link); outline-offset: 2px; }
.skip { position:absolute; left:-999px; }
.skip:focus { position:static; display:inline-block; padding:.5rem; font-weight:bold; }
main p, main li, main blockquote, main dd { max-width: 44rem; }
img { max-width: 100%; height: auto; }
figure.pic { margin: 1.5rem 0; max-width: 44rem; }
figure.pic.banner { max-width: none; margin-top: 1rem; }
figure.pic.portrait { max-width: 22rem; }
section.episode img { display: block; width: 100%; max-width: 26rem; border: 1px solid var(--rule); border-radius: .25rem; margin: .75rem 0; }
ul.cards { list-style: none; padding: 0; }
ol.changes { list-style: none; padding: 0; }
ol.changes li { margin: 0 0 1.25rem; padding-left: 1rem; border-left: 4px solid var(--rule); }
ol.changes time { color: var(--muted); font-size: 1rem; display: block; }
ol.changes .new-mark { font-weight: bold; }
ol.changes li.is-new { border-left-color: var(--link); }
dl.shelf dt { font-weight: bold; margin-top: 1.5rem; }
dl.shelf dd { margin: .25rem 0 0 0; }
dl.shelf dd.source { color: var(--muted); font-size: 1rem; }
ul.cards li { display: flex; flex-wrap: wrap; align-items: center; gap: .5rem 1rem; margin: 0 0 1rem; max-width: none; }
ul.cards img { width: 11rem; flex: none; border: 1px solid var(--rule); border-radius: .25rem; display: block; }
ul.cards li > div { flex: 1 1 16rem; max-width: 44rem; }
header.site .brand { display: flex; align-items: center; gap: .75rem; }
header.site img.emblem { width: 3rem; height: 3rem; flex: none; }
figure.pic img { display: block; width: 100%; border: 1px solid var(--rule); border-radius: .25rem; }
figure.pic figcaption { color: var(--muted); font-size: 1rem; margin-top: .4rem; max-width: 44rem; }
header.site { border-bottom: 2px solid var(--rule); padding: 1rem 0; }
header.site p.name { font-size: 1.5rem; font-weight: bold; margin: 0; }
header.site p.tag { margin: 0; color: var(--muted); }
nav ul { list-style: none; padding: 0; margin: .5rem 0 0; display: flex; flex-wrap: wrap; gap: .25rem 1rem; }
nav a { display: inline-block; padding: .2rem 0; }
nav a[aria-current="page"] { font-weight: bold; text-decoration-thickness: .16em; }
h1 { font-size: 2rem; line-height: 1.25; }
h2 { font-size: 1.5rem; margin-top: 2.5rem; border-top: 1px solid var(--rule); padding-top: 1rem; }
h3 { font-size: 1.2rem; }
.lede { font-size: 1.25rem; }
p.verse { margin: .5rem 0; }
p.slot { border: 1px dashed var(--rule); padding: .75rem; color: var(--muted); }
p.source { color: var(--muted); font-size: 1rem; margin: -.5rem 0 1.25rem 1rem; }
audio { display:block; width:100%; max-width: 40rem; margin: .5rem 0 1rem; }
.video { position:relative; width:100%; max-width: 48rem; aspect-ratio: 16 / 9; margin: .5rem 0 1rem; }
.video iframe { position:absolute; inset:0; width:100%; height:100%; border:0; }
blockquote { margin: 1rem 0; padding: .25rem 1rem; border-left: 4px solid var(--rule); }
code { font-family: ui-monospace, Consolas, "Courier New", monospace; font-size: .95em; background: var(--head); padding: .1rem .3rem; }
pre { background: var(--head); border: 1px solid var(--rule); padding: .75rem; overflow-x: auto; font-size: 1rem; }
pre code { background: none; padding: 0; }
.table-scroll { overflow-x: auto; }
@media (forced-colors: active) { details.display summary, thead th { border: 2px solid CanvasText; } }
table { border-collapse: collapse; width: 100%; margin: 1rem 0; }
caption { text-align: left; font-weight: bold; padding: .5rem 0; }
th, td { border: 1px solid var(--rule); padding: .5rem; text-align: left; vertical-align: top; }
thead th { background: var(--head); }
footer { border-top: 2px solid var(--rule); margin-top: 3rem; padding: 1rem 0 2rem; color: var(--muted); font-size: 1rem; }
""" + display.CSS


def e(s) -> str:
    return html.escape(str(s), quote=True)



# The audio maps come whole from C:\nbs\AudioMaps (node tools/make_website.js there, then its website folder is copied
# into maps/ here; see that folder's HANDOVER.md). The page stands alone, with its own style and scripts, and is not
# edited in this project. It is linked from the navigation, right above What's new (Brian, 27 December 2026).
MAPS = ROOT / "maps"
MAPS_PAGE = "maps/bible.html"
MAPS_LABEL = "Bible lands by sound (under construction)"

def page(title: str, body: str, current: str, root: str = "", share: dict | None = None,
         banner: dict | None = None) -> str:
    """share: the picture shown when a link to this page is pasted into a message or a post, as
    {"file": path under media/, "alt": its description}. Without one, the site's own share card is used."""
    if banner:                       # under the heading and its opening lines, as on a story page
        import images
        body, n = re.subn(r'(<h1>.*?</h1>(?:\s*<p class="lede">.*?</p>)*)',
                          lambda m: m.group(1) + "\n" + figure_html(banner, root), body, count=1, flags=re.S)
        assert n == 1, title
        share = share or {"file": f"images/{banner['name']}-{images.widths(banner)[-1]}.jpg", "alt": banner["alt"]}
    share = share or {"file": "share-card.jpg",
                      "alt": "A painting of two men on the shore of the Sea of Galilee, one lifting his hands toward "
                             "the water, with the words Not By Sight, studies on blindness in the Bible."}
    nav = [("index.html", "Home"), ("what-blind-means.html", "What blind means"), ("stories/index.html", "The stories"), ("episodes.html", "Episodes"), ("law/index.html", "The law"),
           ("life/index.html", "Living blind, then"), ("picture/index.html", "Blindness as a picture"),
           ("spiritual/index.html", "Spiritual blindness"),
           ("walk-by-faith.html", "Walk by faith"),
           ("catalog.html", "The catalog"), ("how-it-was-made.html", "How it was made"),
           ("words.html", "The words"), ("brian-asks.html", "Brian asks"), ("check-our-work.html", "Check our work"), ("bookshelf.html", "The bookshelf"),
           (MAPS_PAGE, MAPS_LABEL),
           ("whats-new.html", "What's new"), ("accessibility.html", "Accessibility"), ("about.html", "About")]
    links = "".join(
        f'<li><a href="{root}{href}"{" aria-current=\"page\"" if href == current else ""}'
        f'{" id=\"nav-whats-new\" data-latest=\"" + whats_new.ENTRIES[0][0] + "\"" if href == "whats-new.html" else ""}>{e(label)}</a></li>'
        for href, label in nav)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} | {SITE_NAME}</title>
<meta name="description" content="{e(TAGLINE)}. For we walk by faith, not by sight.">
<link rel="icon" href="{root}media/favicon.ico" sizes="any">
<link rel="icon" href="{root}media/emblem.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{root}media/apple-touch-icon.png">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)} | {SITE_NAME}">
<meta property="og:description" content="{e(TAGLINE)}. For we walk by faith, not by sight.">
<meta property="og:image" content="https://{DOMAIN}/media/{e(share["file"])}">
<meta property="og:image:alt" content="{e(share["alt"])}">
<meta name="twitter:card" content="summary_large_image">
<link rel="alternate" type="application/rss+xml" title="{SITE_NAME}: what's new" href="{root}feed.xml">
<link rel="stylesheet" href="{root}static/style.css">
<script src="{root}static/display.js"></script>
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<header class="site"><div class="wrap">
<div class="brand"><img class="emblem" src="{root}media/emblem.svg" alt="" width="48" height="48">
<div><p class="name">{SITE_NAME}</p>
<p class="tag">{e(TAGLINE)}</p></div></div>
<nav aria-label="Site"><ul>{links}</ul></nav>
{display.panel_html(root)}
</div></header>
<main id="main"><div class="wrap">
{body}
</div></main>
<footer><div class="wrap">
<p>Scripture quotations are from the Holy Bible, Berean Standard Bible, BSB, which has been dedicated to the public
domain. The text is used exactly as published at <a href="https://berean.bible">berean.bible</a>.</p>
<p>This site is Brian Clark's work, and he counts it a gift from God through him. So it is given on: free to copy,
quote and share, under a <a href="https://creativecommons.org/licenses/by/4.0/">Creative Commons Attribution licence</a>.
The rest is on <a href="{root}check-our-work.html">Check our work</a>.</p>
</div></footer>
</body>
</html>
"""


def load() -> list[dict]:
    return list(csv.DictReader(open(DATA, encoding="utf-8")))


def load_bible() -> dict:
    """(book, chapter, verse) -> text, from the official Berean file."""
    import re
    out = {}
    src = ROOT / "data" / "raw" / "berean" / "bsb.txt"
    for line in src.read_text(encoding="utf-8-sig").split("\n"):
        m = re.match(r"^((?:[1-3] )?[A-Za-z ]+?) (\d+):(\d+)\t(.*)$", line.rstrip("\r"))
        if m:
            out[(m.group(1), int(m.group(2)), int(m.group(3)))] = m.group(4).strip()
    return out


def passage_label(p) -> str:
    book, ch, a, z = p
    return f"{book} {ch}:{a}-{z}" if z > a else f"{book} {ch}:{a}"


def story_for_verses() -> dict:
    """reference -> story, for every verse inside a story's passages."""
    import stories as st
    out = {}
    for story in st.STORIES:
        for book, ch, a, z in story["passages"]:
            for v in range(a, z + 1):
                out.setdefault(f"{book} {ch}:{v}", story)
    return out


def table(rows: list[dict], caption: str) -> str:
    in_story = story_for_verses()
    head = "".join(f'<th scope="col">{h}</th>' for h in ("Reference", "Text", "Who", "Story", "How found", "How sure", "Note"))

    def story_cell(r):
        st_ = in_story.get(r["reference"])
        return f'<a href="stories/{st_["slug"]}.html">{e(st_["title"])}</a>' if st_ else ""
    body = "".join(
        f'<tr><th scope="row">{e(r["reference"])}</th><td>{e(r["text"])}</td><td>{e(r["who"])}</td>'
        f'<td>{story_cell(r)}</td>'
        f'<td>{e(FOUND[r["found_by"]])}</td><td>{e(CONF[r["confidence"]])}</td><td>{e(r["note"])}</td></tr>'
        for r in rows)
    return (f'<div class="table-scroll" role="region" tabindex="0" aria-label="{e(caption)}, table">'
            f'<table><caption>{e(caption)}</caption>'
            f"<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>")


def catalog_page(rows: list[dict]) -> str:
    counts = Counter(r["kind"] for r in rows)
    n_word = sum(r["found_by"] == "word" for r in rows)
    n_desc = len(rows) - n_word
    parts = [
        "<h1>The catalog</h1>",
        f'<p class="lede">Every passage found so far that speaks of blindness: {len(rows)} verses. '
        f"{n_word} use the word blind in some form. {n_desc} more describe blindness or lost sight without the word.</p>",
        "<p>The sorting below is a reader's judgment, not a fact about the text. The column headed How sure marks "
        "the calls most open to another reading. This is a first draft for review.</p>",
        "<h2>Jump to a group</h2><ul>",
    ]
    for k in KIND_ORDER:
        parts.append(f'<li><a href="#{k}">{e(KIND_TITLES[k])}</a>: {counts[k]} verses</li>')
    parts.append("</ul>")
    for k in KIND_ORDER:
        group = [r for r in rows if r["kind"] == k]
        parts.append(f'<h2 id="{k}">{e(KIND_TITLES[k])}</h2><p>{e(KIND_INTRO[k])}</p>')
        subs = OrderedDict()
        for r in group:
            subs.setdefault(r["sub"], []).append(r)
        for sub, items in sorted(subs.items(), key=lambda kv: -len(kv[1])):
            title = SUB_TITLES[sub]
            parts.append(f"<h3>{e(title)}</h3>")
            parts.append(table(items, f"{KIND_TITLES[k]}: {title} ({len(items)} verses)"))
    parts.append('<h2>Download</h2><p><a href="data/catalog.csv">The whole catalog as a spreadsheet file (CSV)</a>.</p>')
    return "\n".join(parts)


def stories_index() -> str:
    import images
    import stories as st
    parts = ["<h1>The stories</h1>",
             f'<p class="lede">The verses in the catalog are not scattered sayings. Most belong to a story: a person, '
             f"a place, something that led up to the moment and something that came after. Here are "
             f"{len(st.STORIES)} of them, each with the full passage.</p>",
             "<p>Every story has three parts besides the passage itself: what led up to it, what happens, and what "
             "the text lets us notice from the blind person's side. That last part is an invitation to stand where "
             "they stood.</p>"]
    for key, title, intro in st.GROUPS:
        group = [x for x in st.STORIES if x["group"] == key]
        parts.append(f'<h2>{e(title)}</h2><p>{e(intro)}</p><ul class="cards">')
        for x in group:
            refs = "; ".join(passage_label(p) for p in x["passages"])
            pic = images.STORY_PICTURES.get(x["slug"])
            # the small picture is decoration beside a link that already says where it goes, so it has no description
            thumb = (f'<img src="../media/images/{e(pic[0]["name"])}-{images.THUMB_WIDTH}.jpg" alt="" '
                     f'width="{images.THUMB_WIDTH}" height="{round(images.THUMB_WIDTH * 1536 / 2752)}" loading="lazy">'
                     if pic else "")
            parts.append(f'<li>{thumb}<div><a href="{x["slug"]}.html">{e(x["title"])}</a>. {e(refs)}. '
                         f'{e(st.OUTCOMES[x["outcome"]])}.</div></li>')
        parts.append("</ul>")
    import threads as th
    parts.append("<h2>Threads</h2><p>Pages that follow one idea through several of the stories.</p><ul>" + "".join(
        f'<li><a href="{t["slug"]}.html">{e(t["title"])}</a></li>' for t in th.THREADS) + "</ul>")
    return "\n".join(parts)


def thread_page(t: dict, bible: dict) -> str:
    parts = ['<p><a href="index.html">All the stories</a></p>', f"<h1>{e(t['title'])}</h1>",
             f'<p class="lede">{e(t["lede"])}</p>']
    parts.extend(f"<p>{e(p)}</p>" for p in t["intro"])
    parts.append("<h2>On this page</h2><ul>" + "".join(
        f'<li><a href="#{slugify(s["heading"])}">{e(s["heading"])}</a></li>' for s in t["sections"]) + "</ul>")
    for s in t["sections"]:
        parts.append(f'<h2 id="{slugify(s["heading"])}">{e(s["heading"])}</h2>')
        for p in s["passages"]:
            book, ch, a, z = p
            parts.append(f"<h3>{e(passage_label(p))}</h3>")
            for v in range(a, z + 1):
                text = bible.get((book, ch, v))
                if text:
                    parts.append(f'<p class="verse"><b>{v}</b> {e(text)}</p>')
        parts.append(f"<p>{e(s['note'])}</p>")
        if s.get("see"):
            parts.append(f'<p>The story page: <a href="{s["see"][0]}">{e(s["see"][1])}</a>.</p>')
    parts.append("<h2>Set side by side</h2>")
    parts.extend(f"<p>{e(p)}</p>" for p in t["close"])
    parts.append("<h2>From Brian</h2>")
    if t.get("brian"):
        parts.extend(f"<p>{e(p)}</p>" for p in t["brian"])
    else:
        parts.append("<p>Brian has not written on this thread yet. His thoughts will go here when he has.</p>")
    parts.append('<p><a href="index.html">All the stories</a></p>')
    return "\n".join(parts)


def figure_html(pic: dict, root: str) -> str:
    """One picture: the description for screen readers, the caption for everyone, two sizes so a phone does not
    fetch the large file. The banner is fetched at once; the rest wait until the reader scrolls near them."""
    import images
    small, large = images.widths(pic)
    base = f"{root}media/images/{e(pic['name'])}"
    height = images.size(pic)[1]
    banner = pic["slot"] == "banner"
    wide = banner or pic["slot"] == "map"          # a map needs the full width for its lettering to be read
    kind = " banner" if wide else (" portrait" if pic["slot"] == "portrait" else "")
    return (f'<figure class="pic{kind}">'
            f'<img src="{base}-{large}.jpg" srcset="{base}-{small}.jpg {small}w, {base}-{large}.jpg {large}w" '
            f'sizes="(max-width: 60rem) 100vw, {"60rem" if wide else "44rem"}" width="{large}" height="{height}" '
            f'alt="{e(pic["alt"])}"{"" if banner else " loading=\"lazy\""}>'
            f'<figcaption>{e(pic["caption"])}</figcaption></figure>')


def trailer_html(root: str, video: bool) -> str:
    """The trailer: the audio file first, then (on the home page) the YouTube video, then the way to the episodes."""
    import episode_list as ep
    t = ep.TRAILER
    mp3 = f"{root}media/{e(t['mp3'])}"
    yt = e(t["youtube"])
    out = (f'<audio controls preload="none" src="{mp3}">Your browser cannot play this audio here. '
           f'<a href="{mp3}">Download the trailer as an MP3</a>.</audio>')
    if video:
        out += (f'<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{yt}" '
                f'title="{e(t["title"])}, on YouTube" loading="lazy" allowfullscreen '
                f'referrerpolicy="strict-origin-when-cross-origin"></iframe></div>')
    return out


def episodes_page() -> str:
    """Every episode, newest last: what it is about, the audio, the MP3, YouTube, and the story pages it covers."""
    import episode_list as ep
    import images
    import stories as st
    import pages as pg
    by_slug = {x["slug"]: x for x in st.STORIES}
    # a Law or other study page is named by its path, such as law/stumbling-block
    by_slug.update({f'{p["section"]}/{p["slug"]}': p for p in pg.PAGES})
    parts = [f"<h1>{e(ep.TITLE)}</h1>", f'<p class="lede">{e(ep.INTRO[0])}</p>'] + [f"<p>{e(x)}</p>" for x in ep.INTRO[1:]]
    parts.append(
        f'<section class="episode"><h2>Start here: the trailer</h2>'
        f"<p>About {ep.TRAILER['minutes']} minutes. The opening of the first episode, an imagined walk down to the Pool "
        f"of Siloam, and Brian on why he began this study and what he hopes you will find in it.</p>"
        + trailer_html("", video=False) +
        f'<ul><li><a href="media/{e(ep.TRAILER["mp3"])}">Download the trailer as an MP3</a></li>'
        f'<li><a href="https://www.youtube.com/watch?v={e(ep.TRAILER["youtube"])}">Watch the trailer on YouTube</a>, '
        f"with pictures and captions</li>"
        f'<li><a href="{e(ep.PLAYLIST)}">Watch everything in order as a YouTube playlist</a>: the trailer, then each episode</li>'
        f"</ul></section>")
    for number, title, passage, slugs, about in ep.EPISODES:
        first = by_slug[slugs[0]]
        listen = first["listen"]
        mp3 = f"media/{e(listen['mp3'])}"
        pic = (images.PAGE_PICTURES[slugs[0]] if "/" in slugs[0] else images.STORY_PICTURES[slugs[0]])[0]
        pages_ = " and ".join(f'<a href="{x if "/" in x else "stories/" + x}.html">{e(by_slug[x]["title"])}</a>'
                              for x in slugs)
        # the picture is decoration here: the heading and the paragraph beside it already say what the episode is
        parts.append(
            f'<section class="episode"><h2>Episode {number}: {e(title)}</h2>'
            f'<img src="media/images/{e(pic["name"])}-800.jpg" alt="" width="800" height="{round(800 * 1536 / 2752)}" loading="lazy">'
            f"<p>{e(about)}</p>"
            f"<p>{e(passage)}. About {listen['minutes']} minutes.</p>"
            f'<audio controls preload="none" src="{mp3}">Your browser cannot play this audio here. '
            f'<a href="{mp3}">Download the MP3 of episode {number}</a>.</audio>'
            f'<ul><li><a href="{mp3}">Download the MP3 of episode {number}</a></li>'
            f'<li><a href="https://www.youtube.com/watch?v={e(listen["youtube"])}">Watch episode {number} on YouTube</a>, '
            f"with pictures and captions</li>"
            f"<li>Read the study: {pages_}</li></ul></section>")
    return "\n".join(parts)


def questions_page() -> str:
    import questions as qs
    parts = [f"<h1>{e(qs.TITLE)}</h1>", f'<p class="lede">{e(qs.INTRO[0])}</p>'] + [f"<p>{e(x)}</p>" for x in qs.INTRO[1:]]
    parts.append("<h2>On this page</h2><ul>" + "".join(
        f'<li><a href="#{slugify(h)}">{e(h)}</a>: {len(es)} question{"s" if len(es) != 1 else ""}</li>' for h, _, es in qs.GROUPS)
        + f'<li><a href="#open">Open</a>: {len(qs.OPEN)} still waiting</li></ul>')
    for heading, lead, entries in qs.GROUPS:
        parts.append(f'<h2 id="{slugify(heading)}">{e(heading)}</h2><p>{e(lead)}</p>')
        for q in entries:
            parts.append(f"<h3>{e(q['q'])}</h3><p>{e(q['a'])}</p>")
            parts.append("<p>In full: " + "; ".join(f'<a href="{e(h)}">{e(t)}</a>' for h, t in q["links"]) + ".</p>")
    parts.append('<h2 id="open">Open</h2><p>Asked, and not yet answered on the site. Each will move up into its group '
                 'when a page answers it.</p><ul>')
    for q in qs.OPEN:
        parts.append(f'<li>{e(q["q"])} <a href="{e(q["where"])}">Where the answer will go</a>.</li>')
    parts.append("</ul>")
    return "\n".join(parts)


def brian_story_page() -> str:
    """Brian's own account, as he wrote it: a note in the site's voice, a contents list, then his sections."""
    import brian_story as bst
    secs = bst.sections()
    parts = [f"<h1>{e(bst.TITLE)}</h1>", f'<p class="lede">{e(bst.NOTE)}</p>']
    parts.extend(f"<p>{e(p)}</p>" for p in secs[0][1])
    parts.append("<h2>On this page</h2><ul>" + "".join(
        f'<li><a href="#{slugify(h)}">{e(h)}</a></li>' for h, _ in secs[1:]) + "</ul>")
    for heading, paras in secs[1:]:
        parts.append(f'<h2 id="{slugify(heading)}">{e(heading)}</h2>')
        parts.extend(f"<p>{e(p)}</p>" for p in paras)
    return "\n".join(parts)


def words_page(bible: dict) -> str:
    import lexicon as lx
    parts = [f"<h1>{e(lx.TITLE)}</h1>", f'<p class="lede">{e(lx.INTRO[0])}</p>'] + [f"<p>{e(x)}</p>" for x in lx.INTRO[1:]]
    parts.append("<h2>On this page</h2><ul>" + "".join(
        f'<li><a href="#{slugify(h)}">{e(h)}</a>: ' + ", ".join(e(w["spelling"]) for w in ws) + "</li>" for h, _, ws in lx.GROUPS) + "</ul>")
    for heading, lead, entries in lx.GROUPS:
        parts.append(f'<h2 id="{slugify(heading)}">{e(heading)}</h2><p>{e(lead)}</p>')
        for w in entries:
            lx.check(w)
            n, nv, verses = lx.count_and_verses(w)
            lang = "Greek" if lx.is_greek(w) else "Hebrew"
            parts.append(f'<h3 id="{e(w["spelling"])}">{e(w["spelling"])}, said {e(w["say"])}</h3>')
            parts.append(f"<p><b>{lang}.</b> Strong's: {e(lx.gloss(w))}. It occurs {n} time{'s' if n != 1 else ''} in "
                         f"{nv} verse{'s' if nv != 1 else ''}" + (f", of which the first is {e(passage_label(verses[0] + (verses[0][2],)))} and the last {e(passage_label(verses[-1] + (verses[-1][2],)))}" if nv > len(w["samples"]) else "") + ".</p>")
            parts.extend(f"<p>{e(t)}</p>" for t in w["text"])
            parts.append("<ul>" + "".join(f'<li><b>{e(passage_label((b, c, v, v)))}</b> {e(bible[(b, c, v)])}</li>' for b, c, v in w["samples"]) + "</ul>")
            used = lx.pages_using(w)
            if used:
                parts.append("<p>Followed on: " + "; ".join(f'<a href="{e(h)}">{e(t)}</a>' for h, t in used) + ".</p>")
    parts.append("<p class=\"source\">Sources: Strong's Hebrew dictionary (1894) and Strong's Greek dictionary (1894), Open "
                 "Scriptures editions; the Open Scriptures Hebrew Bible, every word tagged with its Strong's number; MorphGNT, "
                 "the SBL Greek New Testament with every word tagged with its lemma. The counts are read from those texts at "
                 "each build. The figurative uses of blind, the blind guides and the eyes that cannot see, have their own pages "
                 "under <a href=\"picture/index.html\">blindness as a picture</a>.</p>")
    return "\n".join(parts)


def slugify(s: str) -> str:
    import re as _re
    return _re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def bookshelf_page() -> str:
    import bookshelf as bs
    parts = [f"<h1>{e(bs.TITLE)}</h1>", f'<p class="lede">{e(bs.INTRO[0])}</p>'] + [f"<p>{e(x)}</p>" for x in bs.INTRO[1:]]
    parts.append("<h2>The books</h2><dl class=\"shelf\">")
    for w in bs.works():
        parts.append(f"<dt>{e(w['title'])}</dt>")
        parts.append(f"<dd><b>Used for:</b> {e(w['used_for'])}</dd>")
        parts.append(f"<dd><b>How to read it:</b> {e(w['read_as'])}</dd>")
        first = w["entries"][0]
        lic = first.get("licence_basis", "")
        parts.append(f"<dd><b>Terms:</b> {e(lic)}</dd>")
        urls = sorted({d.get("source_url", "") for d in w["entries"] if d.get("source_url")})
        got = sorted({d.get("retrieved", "").split(",")[0] for d in w["entries"] if d.get("retrieved")})
        links = ", ".join(f'<a href="{e(u)}">{e(u.split("/")[2])}</a>' for u in urls[:3])
        parts.append(f'<dd class="source">Fetched {e(" and ".join(got))} from {links}. '
                     f'{len(w["entries"])} file{"s" if len(w["entries"]) != 1 else ""} on the shelf.</dd>')
        if w["pages"]:
            cites = ", ".join(f'<a href="{e(h)}">{e(t)}</a>' for h, t in w["pages"])
            parts.append(f"<dd><b>Cited on {len(w['pages'])} page{'s' if len(w['pages']) != 1 else ''}:</b> {cites}</dd>")
        else:
            parts.append("<dd>Not yet cited on a page; on the shelf for the work ahead.</dd>")
    parts.append("</dl>")
    wiki = bs.wikipedia()
    parts.append(f"<h2>Wikipedia articles</h2><p>{len(wiki)} articles, used for archaeology and modern scholarship, "
                 "under the Creative Commons Attribution-ShareAlike 4.0 licence. Each is cited by the revision the site "
                 "read, so the words can be checked even if the article changes.</p><ul>")
    for a in wiki:
        cites = "; ".join(f'<a href="{e(h)}">{e(t)}</a>' for h, t in a["pages"])
        parts.append(f'<li><a href="{e(a["url"])}">{e(a["name"])}</a>, revision of {e(a["revision"])}.'
                     + (f" Cited on: {cites}." if cites else " Read for background; not cited on a page.") + "</li>")
    parts.append("</ul>")
    parts.append('<h2>The full record</h2><p>Every file on the shelf has an entry in the repository, with its exact '
                 'address, the date it was fetched, its size and its licence: see <a href="check-our-work.html">Check our '
                 'work</a> for where to find it and how the quotations are tested.</p>')
    return "\n".join(parts)


def whats_new_page() -> str:
    import whats_new as wn
    parts = [f"<h1>{e(wn.TITLE)}</h1>", f'<p class="lede">{e(wn.INTRO[0])}</p>'] + [f"<p>{e(x)}</p>" for x in wn.INTRO[1:]]
    parts.append('<p id="whats-new-status" role="status"></p>')
    parts.append('<p><button type="button" id="whats-new-mark" hidden>Mark everything as read</button> '
                 f'<a href="{wn.FEED}">Follow this page as an RSS feed</a>.</p>')
    parts.append('<ol class="changes" id="changes">')
    for date, title, text, href in wn.ENTRIES:
        pretty = __import__("datetime").date.fromisoformat(date).strftime("%d %B %Y").lstrip("0")
        parts.append(f'<li data-date="{date}"><time datetime="{date}">{e(pretty)}</time>'
                     f'<b>{e(title)}.</b> {e(text)} <a href="{e(href)}">Go to the page</a>.</li>')
    parts.append("</ol>")
    return "\n".join(parts)


def feed_xml() -> str:
    import datetime
    import whats_new as wn
    items = []
    for date, title, text, href in wn.ENTRIES:
        d = datetime.datetime.fromisoformat(date).replace(tzinfo=datetime.timezone.utc)
        items.append(f"<item><title>{e(title)}</title><link>{wn.SITE}{e(href)}</link>"
                     f"<guid isPermaLink=\"false\">{date}-{e(href)}</guid>"
                     f"<pubDate>{d.strftime('%a, %d %b %Y 00:00:00 +0000')}</pubDate>"
                     f"<description>{e(text)}</description></item>")
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>{SITE_NAME}: what\'s new</title>'
            f"<link>{wn.SITE}{wn.SLUG}</link><description>{e(TAGLINE)}. Changes to the site, newest first.</description>"
            f"<language>en</language>{''.join(items)}</channel></rss>\n")


def story_share(story: dict) -> dict | None:
    """A story with a banner is shared with that banner."""
    import images
    pics = images.STORY_PICTURES.get(story["slug"])
    if not pics:
        return None
    return {"file": f"images/{pics[0]['name']}-{images.widths(pics[0])[-1]}.jpg", "alt": pics[0]["alt"]}


def listen_html(listen: dict | None, root: str, law: bool = False) -> str:
    """The episode player: a plain audio file first, then the YouTube video. Nothing on the page depends on it."""
    if not listen:
        return ""
    yt = e(listen["youtube"])
    what = ("study" if law else "story")
    inside = listen.get("inside") or ("the law read word for word in its chapter, the Hebrew word followed through the Bible, the old books "
              "in their own voices, and Brian's own thoughts, with music. There are no imagined scenes in the Law episodes"
              if law else
              "the passage read word for word, the place and the time, two imagined scenes, and Brian's own thoughts, "
              "with music")
    return (f"<h2>Listen to this {what}</h2>"
            f"<p>This {what} is also an episode of about {listen['minutes']} minutes: {inside}. "
            f"The audio file plays here, or <a href=\"{root}media/{e(listen['mp3'])}\">download the MP3</a>. "
            f"The same episode is on YouTube with pictures and captions.</p>"
            f"<audio controls preload=\"none\" src=\"{root}media/{e(listen['mp3'])}\">"
            f"Your browser cannot play this audio here. <a href=\"{root}media/{e(listen['mp3'])}\">Download the MP3</a>.</audio>"
            f"<div class=\"video\"><iframe src=\"https://www.youtube-nocookie.com/embed/{yt}\" "
            f"title=\"{e(listen['title'])}, on YouTube\" loading=\"lazy\" allowfullscreen "
            f"referrerpolicy=\"strict-origin-when-cross-origin\"></iframe></div>"
            f"<p>Or watch it <a href=\"https://www.youtube.com/watch?v={yt}\">on YouTube</a>. The pictures in the video "
            f"are described in its YouTube description, so nothing is said only in a picture. "
            f"<a href=\"{root}episodes.html\">All the episodes</a> are on one page.</p>")


def story_page(story: dict, bible: dict, order: list[dict]) -> str:
    import stories as st
    i = order.index(story)
    prev_, next_ = (order[i - 1] if i > 0 else None), (order[i + 1] if i + 1 < len(order) else None)
    group_title = next(t for k, t, _ in st.GROUPS if k == story["group"])
    import images
    pics = {x["slot"]: figure_html(x, "../") for x in images.STORY_PICTURES.get(story["slug"], [])}
    parts = ['<p><a href="index.html">All the stories</a></p>',
             f"<h1>{e(story['title'])}</h1>",
             f'<p class="lede">{e(group_title)}. {e(st.OUTCOMES[story["outcome"]])}. '
             f'{e("; ".join(passage_label(p) for p in story["passages"]))}.</p>',
             pics.get("banner", ""),
             listen_html(story.get("listen"), "../"),
             (f"<h2>Where this falls in his life</h2><p>{e(story['life'])}</p>" if story.get("life") else ""),
             f"<h2>What led up to it</h2><p>{e(story['around'])}</p>" + pics.get("around", ""),
             f"<h2>What happens</h2><p>{e(story['happens'])}</p>" + pics.get("happens", ""),
             (f"<h2>Before and after</h2><p>{e(story['before_after'])}</p>" if story.get("before_after") else ""),
             (f"<h2>What came of it</h2><p>{e(story['came_of_it'])}</p>" if story.get("came_of_it") else ""),
             ("<p>This story is part of a thread that runs through several: " + ", ".join(
                 f'<a href="{h}">{e(t)}</a>' for h, t in story["threads"]) + ".</p>" if story.get("threads") else ""),
             f"<h2>In their shoes</h2><p>{e(story['shoes'])}</p>" + pics.get("shoes", "")]
    if story.get("senses"):
        parts.append(f"<h2>What the other senses told him</h2><p>{e(story['senses'])}</p>")
    if story.get("sight"):
        sight = e(story["sight"]).replace("See what blind means here.",
                                          'See <a href="../what-blind-means.html">what blind means here</a>.')
        parts.append(f"<h2>How much could he see?</h2><p>{sight}</p>")
    parts.append(word_html(story, bible, "../"))
    if story.get("brian"):
        parts.append("<h2>From Brian</h2>")
        parts.extend(f"<p>{e(para)}</p>" for para in story["brian"])
    if story.get("place_and_time"):
        parts.append("<h2>The place and the time</h2>")
        parts.append("<p>What the old books and the archaeologists can add. Each paragraph names its source.</p>")
        parts.append(pics.get("place", ""))
        for item in story["place_and_time"]:
            parts.append(f"<p>{e(item['text'])}</p><p class=\"source\">Source: {e(item['source'])}</p>")
        parts.append(pics.get("map", ""))
    parts.append("<h2>The passage</h2>")
    for p in story["passages"]:
        book, ch, a, z = p
        parts.append(f"<h3>{e(passage_label(p))}</h3>")
        for v in range(a, z + 1):
            text = bible.get((book, ch, v))
            if text:
                parts.append(f'<p class="verse"><b>{v}</b> {e(text)}</p>')
    nav = []
    if prev_:
        nav.append(f'Previous: <a href="{prev_["slug"]}.html">{e(prev_["title"])}</a>')
    if next_:
        nav.append(f'Next: <a href="{next_["slug"]}.html">{e(next_["title"])}</a>')
    parts.append("<h2>More stories</h2><ul>" + "".join(f"<li>{n}</li>" for n in nav) +
                 '<li><a href="index.html">All the stories</a></li></ul>')
    return "\n".join(parts)


def slot_html(page: dict) -> str:
    """Brian's words and other voices, or the open slots where they will go."""
    parts = ["<h2>From Brian</h2>"]
    if page.get("brian"):
        parts.extend(f"<p>{e(p)}</p>" for p in page["brian"])
    else:
        q = page.get("question") or "What this passage says to someone who lives without sight."
        parts.append(f'<p class="slot">Open for Brian: {e(q)}</p>')
    if page.get("section") == "life":
        parts.append("<h2>How I would do it now</h2>")
        if page.get("how_now"):
            for p in page["how_now"]:
                parts.append(f'<p class="slot">{e(p)}</p>' if p.startswith("Open for Brian") else f"<p>{e(p)}</p>")
        else:
            parts.append('<p class="slot">Open for Brian: take the duties and daily tasks a blind person held in this '
                         'setting, and say how you would approach each one today, having once done such things with '
                         'sight and now without it.</p>')
    parts.append("<h2>Other voices</h2>")
    if page.get("voices"):
        for v in page["voices"]:
            parts.append(f"<p>{e(v['text'])}</p><p class=\"source\">{e(v['who'])}</p>")
    else:
        parts.append('<p class="slot">Open: other blind people and their families will be asked the same question, '
                     'and their answers will appear here with their permission.</p>')
    return "\n".join(parts)


def word_html(page: dict, bible: dict, root: str) -> str:
    """The Hebrew word a law turns on, with the verses that share it, in the Berean text."""
    import words as wd
    entries = wd.WORDS.get(page["slug"])
    if not entries:
        return ""
    parts = ["<h2>The word</h2>",
             f"<p>The Hebrew word this {'law' if page.get('section') == 'law' else 'passage'} turns on, and where else the Bible uses it. The spelling is a plain one for "
             "saying aloud; the meaning is from Strong's dictionary of 1894, and every verse listed really uses the "
             "word, which the build checks against the tagged Hebrew text.</p>"]
    for w in entries:
        parts.append(f'<h3>{e(w["spelling"])}, said {e(w["say"])}: {e(w["gloss"])}</h3>')
        parts.extend(f"<p>{e(t)}</p>" for t in w["text"])
        parts.append("<p>Where the word is used:</p><ul>")
        for book, ch, v in w["verses"]:
            parts.append(f'<li><b>{e(passage_label((book, ch, v, v)))}</b> {e(bible[(book, ch, v)])}</li>')
        parts.append("</ul>")
        parts.append(f'<p class="source">Source: Strong\'s Hebrew dictionary (1894), entry {e(w["number"])}; the Open '
                     f'Scriptures Hebrew Bible, which tags every word of the Hebrew text with its dictionary number.</p>')
    return "\n".join(parts)


DRAFT_NOTE = "This page is a first draft. It has been put up so that Brian can read it, and it will change."


def context_page(page: dict, bible: dict, root: str, back: tuple[str, str]) -> str:
    import images
    pics = {x["slot"]: figure_html(x, root) for x in images.PAGE_PICTURES.get(f"{page.get('section')}/{page['slug']}", [])
            if x["slot"] != "banner"}
    parts = [f'<p><a href="{back[0]}">{e(back[1])}</a></p>', f"<h1>{e(page['title'])}</h1>"]
    if page.get("question"):
        parts.append(f'<p class="lede">{e(page["question"])}</p>')
    parts.append(f'<p class="lede">{e("; ".join(passage_label(p) for p in page["passages"]))}.</p>')
    if page.get("draft"):            # up for Brian to read before it is finished (22 December 2026)
        more = "" if page.get("brian") else " His own thoughts are still to be added."
        parts.append(f'<p class="slot" role="note"><b>Under construction.</b> {e(DRAFT_NOTE + more)}</p>')
    parts.append(listen_html(page.get("listen"), root, law=True))

    def ps(x) -> str:                # a part of the page is one paragraph, or a list of short ones
        return "".join(f"<p>{e(t)}</p>" for t in ([x] if isinstance(x, str) else x))

    parts.append(f"<h2>What leads up to it</h2>{ps(page['around'])}" + pics.get("around", ""))
    parts.append(f"<h2>What it says</h2>{ps(page['says'])}" + pics.get("says", ""))
    if page.get("plain"):            # a hard passage taken one picture at a time, in everyday words
        parts.append(f"<h2>{e(page['plain']['title'])}</h2>")
        parts.extend(f"<h3>{e(head)}</h3><p>{e(text)}</p>" for head, text in page["plain"]["items"])
    if page.get("notice"):
        parts.append(f"<h2>What it may tell us</h2>{ps(page['notice'])}")
    if page.get("assumes"):
        parts.append(f"<h2>What the picture assumes about the blind</h2>{ps(page['assumes'])}")
    if page.get("who"):
        parts.append(f"<h2>Who is called blind</h2>{ps(page['who'])}")
    parts.append(word_html(page, bible, root) + pics.get("word", ""))
    parts.append(slot_html(page))
    if page.get("place_and_time"):
        parts.append("<h2>The place and the time</h2>")
        parts.append("<p>What the old books and the archaeologists can add. Each paragraph names its source.</p>")
        parts.append(pics.get("place", "") + pics.get("map", ""))
        for item in page["place_and_time"]:
            parts.append(f"<p>{e(item['text'])}</p><p class=\"source\">Source: {e(item['source'])}</p>")
    if page.get("see_also"):         # other pages on the site that read the same verses or tell the same story
        parts.append("<h2>More on this site</h2><ul>")
        parts.extend(f'<li><a href="{root}{href}">{e(label)}</a></li>' for href, label in page["see_also"])
        parts.append("</ul>")
    parts.append("<h2>The passage</h2>")
    for p in page["passages"]:
        book, ch, a, z = p
        parts.append(f"<h3>{e(passage_label(p))}</h3>")
        for v in range(a, z + 1):
            text = bible.get((book, ch, v))
            if text:
                parts.append(f'<p class="verse"><b>{v}</b> {e(text)}</p>')
    if page.get("brian_after"):
        parts.append("<h2>Brian, after the study</h2>")
        parts.extend(f"<p>{e(p)}</p>" for p in page["brian_after"])
    parts.append(f'<p><a href="{back[0]}">{e(back[1])}</a></p>')
    return "\n".join(parts)


def section_index(section: str) -> str:
    import pages as pg
    title, intro = pg.SECTIONS[section]
    parts = [f"<h1>{e(title)}</h1>", f'<p class="lede">{e(intro)}</p>', "<ul>"]
    for p in pg.by_section(section):
        refs = "; ".join(passage_label(x) for x in p["passages"])
        stop = "" if p["title"].endswith(("?", "!", ".")) else "."        # no full stop after a title that is a question
        line = f'<li><a href="{p["slug"]}.html">{e(p["title"])}</a>{stop} {e(refs)}.'
        if p.get("question"):
            line += f" {e(p['question'])}"
        if p.get("draft"):
            line += " <b>Under construction.</b>"
        parts.append(line + "</li>")
    parts.append("</ul>")
    if section == "life":
        parts.append("<p>Each page ends with two open spaces: one for Brian's answer to the question at the top, and "
                     "one for other people who live without sight. The point of these pages is to be filled in by "
                     "people who know.</p>")
    return "\n".join(parts)


def index_page(rows: list[dict]) -> str:
    counts = Counter(r["kind"] for r in rows)
    n_word = sum(r["found_by"] == "word" for r in rows)
    people = sorted({r["who"] for r in rows if r["kind"] == "physical" and r["who"]})
    return f"""<h1>Not By Sight</h1>
<blockquote><p>For we walk by faith, not by sight.</p><p>2 Corinthians 5:7</p></blockquote>
<p class="lede">A series of studies on blindness in the Bible, written by a blind Christian for blind believers,
their families, and the church.</p>
<p>One thing first. Most people read the word blind as total blindness, and so, as far as we can tell, did the
Bible. But blindness is a spectrum, and only a small share of blind people see nothing at all. Before the
studies, read <a href="what-blind-means.html">what blind means here</a>.</p>

<h2>Listen to the stories</h2>
<p>The stories of sight given by Jesus, and now the laws about the blind, are also episodes of about twenty
minutes each, made for listening. This
trailer, about four minutes long, gives a taste: the opening of the first episode, an imagined walk down to the
Pool of Siloam, and Brian on why he began. It plays here as audio, or below it as a video with pictures and captions.</p>
{trailer_html("", video=True)}
<p><a href="episodes.html">All the episodes</a> are on one page, to play or download.</p>

<h2>Where this stands</h2>
<p>The site is being built in the open, and most of what was planned is now here. The <a href="stories/index.html">stories</a> gather the verses into the
passages they belong to, with what led up to each, what it was like to be there, and what the old books and the
archaeologists can add. <a href="law/index.html">The law</a> reads what God commanded about the blind as evidence of
how they were treated. <a href="life/index.html">Living blind, then</a> asks what daily life was like for a blind
person in each kind of place Scripture shows, and leaves room for the people who know to answer.
<a href="picture/index.html">Blindness as a picture</a> reads the verses where blindness stands for something else,
plainly, and asks who is actually called blind. <a href="walk-by-faith.html">Walk by faith</a> is the verse this whole
site is named for. The
<a href="catalog.html">catalog</a> lists every verse that speaks of blindness.</p>
<ul>
<li>{n_word} verses in the Berean Standard Bible use the word blind in some form.</li>
<li>{len(rows) - n_word} more describe blindness or lost sight without using the word.</li>
<li>{counts['physical']} of the {len(rows)} are about physical blindness, which is where the studies begin.</li>
<li>{counts['legal']} are commands in the law, {counts['promise']} are promises that the blind will see, and
{counts['figurative']} use blindness as a picture of something else.</li>
</ul>

<h2>What is here</h2>
<ol>
<li><a href="what-blind-means.html">What blind means here</a>: blindness is a spectrum, and the Bible's word for it means
the deep end. Read this first.</li>
<li><a href="stories/index.html">The stories</a>: twenty-four passages about blind people, each with what led up to it,
what happens, what it was like to be there, and the place and the time from the old books.</li>
<li><a href="episodes.html">Episodes</a>: the stories of sight given by Jesus and the laws about the blind, made for listening, with the
passage read word for word, music, and Brian's own thoughts.</li>
<li><a href="law/index.html">The law</a>: four pages reading what God commanded about the blind as evidence of how they
were treated, set beside the older law codes of the region.</li>
<li><a href="words.html">The words</a>: every Hebrew and Greek word the site follows, side by side, with how often
each occurs and where.</li>
<li><a href="brian-asks.html">Brian asks</a>: the questions Brian has put to the text while reading, each with a short
answer and the page that answers it in full, and the ones still open.</li>
<li><a href="life/index.html">Living blind, then</a>: six pages on daily life without sight in the herding camp, the
village, the walled town, Jerusalem, with and without a guide, and through the centuries since.</li>
<li><a href="picture/index.html">Blindness as a picture</a>: seven pages reading the verses where blindness stands for
something else, plainly, and asking who is actually called blind.</li>
<li><a href="spiritual/index.html">Spiritual blindness</a>: the series on the people the Bible calls blind, who
could all see. Its first page is the Christmas study, A great light.</li>
<li><a href="walk-by-faith.html">Walk by faith</a>: the verse the site is named for.</li>
<li><a href="catalog.html">The catalog</a>: every verse, sorted and open to review.</li>
<li><a href="how-it-was-made.html">How it was made</a>: the method, and why the quotations can be trusted.</li>
</ol>
<p>Still to come: more of Brian's own answers in the open slots on each page, other voices alongside his, and the
wider themes of sight, light and darkness.</p>

<h2>People and groups found so far</h2>
<p>{len(people)} people and groups appear in the passages about physical blindness.</p>
<ul>
{''.join(f'<li>{e(p)}</li>' for p in people)}
</ul>
"""


ABOUT = """<h1>About</h1>
<p class="lede">Why this exists, and how it is being made.</p>

<h2>The verse</h2>
<p>Walking by faith took time to learn. The same is true for anyone moving to life without sight: it takes time to
trust new methods and new tools, like a white cane or a screen reader. That is why 2 Corinthians 5:7 has slowly
become my verse.</p>
<p>Brian Clark</p>
BRIAN_PORTRAIT
<h2>Brian's story</h2>
<p>Brian has been blind since 2014. He teaches blind people to use technology, and he lives in Indianapolis with his
wife Barb and their friend Jimmy. In October 2026 he wrote down how one car was lost and another was given, and how
this site came to take up his spare hours in between: <a href="a-blind-mans-car.html">A blind man's car</a>, in his
own words.</p>

<h2>How the work is done</h2>
<ul>
<li>Every study starts from the text. The catalog lists each passage so that any reader can check it.</li>
<li>Sorting passages into groups is a judgment. Where a passage could be read another way, the catalog says so.</li>
<li>Physical blindness came first, then the law, daily life, and the verses where blindness is a picture. The wider
themes of sight, light and darkness come later.</li>
<li>Blindness is a spectrum. The Bible's word for it means total blindness, and so do most pages here; the page on
<a href="what-blind-means.html">what blind means</a> says so up front.</li>
<li>The site is built for screen readers first: plain headings, real tables, and a written description for every
picture. Nothing is said only in a picture. The <a href="accessibility.html">accessibility page</a> has the rest.</li>
</ul>

<h2>The text</h2>
<p>Scripture is quoted from the Holy Bible, Berean Standard Bible, BSB, produced in cooperation with Bible Hub,
Discovery Bible, OpenBible.com, and the Berean Bible Translation Committee. It was dedicated to the public domain on
April 30, 2023. The official text is used word for word, as published at
<a href="https://berean.bible">berean.bible</a>.</p>

<h2>The reference shelf</h2>
<p>For the place and the time behind each story, the site draws on works that are in the public domain or freely
licensed, and names the source beside every statement taken from them. <a href="bookshelf.html">The bookshelf</a>
lists every one: what it is, what it is used for, how to read it, and which pages cite it. The old books carry the
assumptions of their time, and some speak of the Jewish people and teachers of Jesus's day in ways we would not. They
are used for facts about places, customs and daily life, read with that in mind.</p>

<h2>Made with help</h2>
<p>The research and the site are built by Brian Clark working with Claude, an AI model made by Anthropic. Brian
decides what the studies conclude. The method is described on <a href="how-it-was-made.html">how it was made</a>.</p>
"""


def render_all(out: Path = OUT) -> None:
    rows = load()
    out.mkdir(parents=True, exist_ok=True)
    (out / "CNAME").write_text(DOMAIN + "\n", encoding="utf-8", newline="\n")
    for sub in ("static", "data"):
        (out / sub).mkdir(exist_ok=True)
    media = ROOT / "media"
    if media.is_dir():
        (out / "media").mkdir(exist_ok=True)
        for f in media.iterdir():
            if f.is_file():
                shutil.copy(f, out / "media" / f.name)
        if (media / "images").is_dir():
            shutil.copytree(media / "images", out / "media" / "images", dirs_exist_ok=True)
    if MAPS.is_dir():                # the audio maps: a page of its own, made by the AudioMaps project, copied as it is
        shutil.copytree(MAPS, out / "maps", dirs_exist_ok=True)
    (out / "static" / "style.css").write_text(CSS, encoding="utf-8")
    (out / "static" / "display.js").write_text(display.script(), encoding="utf-8", newline="\n")
    (out / display.SLUG).write_text(page(display.TITLE, display.BODY, display.SLUG), encoding="utf-8")
    shutil.copy(DATA, out / "data" / "catalog.csv")
    import images

    def banner(key):
        return (images.PAGE_PICTURES.get(key) or [None])[0]
    (out / "index.html").write_text(page("Home", index_page(rows), "index.html", banner=banner("index")), encoding="utf-8")
    (out / "catalog.html").write_text(page("The catalog", catalog_page(rows), "catalog.html"), encoding="utf-8")
    (out / "episodes.html").write_text(page("Episodes", episodes_page(), "episodes.html"), encoding="utf-8")
    import bookshelf as bs
    (out / bs.SLUG).write_text(page(bs.TITLE, bookshelf_page(), bs.SLUG), encoding="utf-8")
    (out / whats_new.SLUG).write_text(page(whats_new.TITLE, whats_new_page(), whats_new.SLUG), encoding="utf-8")
    (out / whats_new.FEED).write_text(feed_xml(), encoding="utf-8", newline="\n")
    about = ABOUT.replace("BRIAN_PORTRAIT", figure_html(images.PAGE_PICTURES["about"][0], ""))
    (out / "about.html").write_text(page("About", about, "about.html"), encoding="utf-8")
    import stories as st
    import spectrum
    import how_made
    import check_our_work
    bible = load_bible()
    (out / how_made.SLUG).write_text(page(how_made.TITLE, how_made.BODY, how_made.SLUG), encoding="utf-8")
    (out / check_our_work.SLUG).write_text(
        page(check_our_work.TITLE, check_our_work.BODY, check_our_work.SLUG), encoding="utf-8")
    (out / spectrum.SLUG).write_text(page(spectrum.TITLE, spectrum.render(bible), spectrum.SLUG), encoding="utf-8")
    import lexicon as lx
    (out / lx.SLUG).write_text(page(lx.TITLE, words_page(bible), lx.SLUG), encoding="utf-8")
    import questions as qs
    (out / qs.SLUG).write_text(page(qs.TITLE, questions_page(), qs.SLUG), encoding="utf-8")
    import brian_story as bst
    html_story = page(bst.TITLE, brian_story_page(), "about.html")   # it belongs under About in the navigation
    if not bst.LINKED:   # before Brian had the permissions he asked for: reachable, but not for search engines
        html_story = html_story.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">', 1)
    (out / bst.SLUG).write_text(html_story, encoding="utf-8")
    (out / "stories").mkdir(exist_ok=True)
    (out / "stories" / "index.html").write_text(
        page("The stories", stories_index(), "stories/index.html", root="../", banner=banner("stories/index")),
        encoding="utf-8")
    import threads as th
    for t in th.THREADS:
        (out / "stories" / f"{t['slug']}.html").write_text(
            page(t["title"], thread_page(t, bible), "stories/index.html", root="../"), encoding="utf-8")
    import pages as pg
    for section in ("law", "life", "spiritual"):
        (out / section).mkdir(exist_ok=True)
        (out / section / "index.html").write_text(
            page(pg.SECTIONS[section][0], section_index(section), f"{section}/index.html", root="../",
                 banner=banner(f"{section}/index")), encoding="utf-8")
        for p_ in pg.by_section(section):
            html_ = page(p_["title"], context_page(p_, bible, "../", ("index.html", pg.SECTIONS[section][0])),
                         f"{section}/index.html", root="../", banner=banner(f"{section}/{p_['slug']}"))
            if p_.get("draft"):      # a draft is reachable by its link, but search engines are asked to leave it
                html_ = html_.replace('<meta charset="utf-8">',
                                      '<meta charset="utf-8">\n<meta name="robots" content="noindex">', 1)
            (out / section / f"{p_['slug']}.html").write_text(html_, encoding="utf-8")
    import picture as pic
    (out / "picture").mkdir(exist_ok=True)
    idx = [f"<h1>{e(pic.OPENING['title'])}</h1>"] + [f'<p class="lede">{e(pic.OPENING["intro"][0])}</p>'] + \
          [f"<p>{e(p)}</p>" for p in pic.OPENING["intro"][1:]] + ["<h2>The pages</h2><ul>"]
    for p_ in pic.PICTURE_PAGES:
        refs = "; ".join(passage_label(x) for x in p_["passages"])
        idx.append(f'<li><a href="{p_["slug"]}.html">{e(p_["title"])}</a>. {e(refs)}.</li>')
    idx.append("</ul>")
    (out / "picture" / "index.html").write_text(
        page(pic.OPENING["title"], "\n".join(idx), "picture/index.html", root="../", banner=banner("picture/index")),
        encoding="utf-8")
    for p_ in pic.PICTURE_PAGES:
        (out / "picture" / f"{p_['slug']}.html").write_text(
            page(p_["title"], context_page(p_, bible, "../", ("index.html", pic.SECTION[0])),
                 "picture/index.html", root="../", banner=banner(f"picture/{p_['slug']}")), encoding="utf-8")
    (out / "walk-by-faith.html").write_text(
        page(pg.FAITH_PAGE["title"], context_page(pg.FAITH_PAGE, bible, "", ("index.html", "Home")),
             "walk-by-faith.html", root="", banner=banner("walk-by-faith")), encoding="utf-8")
    order = [x for key, _, _ in st.GROUPS for x in st.STORIES if x["group"] == key]
    for story in st.STORIES:
        (out / "stories" / f"{story['slug']}.html").write_text(
            page(story["title"], story_page(story, bible, order), "stories/index.html", root="../",
                 share=story_share(story)), encoding="utf-8")


if __name__ == "__main__":
    render_all()
    print(f"Site written to {OUT}")

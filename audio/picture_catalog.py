"""One catalog of every picture the videos and the site use, built from the shot lists.

Run from audio/:
    python picture_catalog.py build              writes shots/catalog.json and shots/catalog.md
    python picture_catalog.py find lake boat     lists pictures that hold every word (description, prompt, tags, name)
    python picture_catalog.py find --unused cane the same, but only pictures no video has used yet

Why: each episode reuses pictures from earlier ones, and the descriptions were spread over one shot list per video.
The catalog is derived, never edited by hand: the shot lists (shots/*.json) stay the source, so after a new shot
list is written or new pictures arrive, run build again. catalog.md is the same list as plain headed text, for
reading with a screen reader.
"""
from __future__ import annotations

import json
import re
import sys
from collections import OrderedDict
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
SHOTS = ROOT / "shots"
IMAGES = SHOTS / "images"
EXTS = (".jpg", ".jpeg", ".png")

# A tag is added when any of its words is found in the picture's description or prompt.
TAGS = OrderedDict([
    ("lake", "lake, sea of galilee, shore, boat, boats, nets, fishermen, fisherman"),
    ("road", "road, path, footpath, track, roadside, wayside"),
    ("temple", "temple, altar, sanctuary, colonnade"),
    ("jerusalem", "jerusalem, city wall, city walls, city gate, zion"),
    ("house", "house, room, doorway, courtyard, rooftop, upper room"),
    ("synagogue", "synagogue"),
    ("hills", "hill, hills, hillside, mountain, valley, ridge"),
    ("fields", "field, fields, harvest, barley, wheat, vineyard, olive, olives, orchard"),
    ("desert", "desert, wilderness, dunes, barren"),
    ("night", "night, stars, starry, moon, moonlight, lamp, lamps, candle, candles, torch, torches"),
    ("sunrise or sunset", "sunrise, dawn, sunset, dusk, evening"),
    ("crowd", "crowd, crowds, multitude, pilgrims"),
    ("blind man", "blind, beggar, cane, led by the hand, by the arm, guiding, feeling his way, feel their way"),
    ("teachers", "pharisee, pharisees, scribe, scribes, teachers, elders, priests, priest, rabbi"),
    ("disciples", "disciple, disciples, followers"),
    ("hands", "hand, hands, fingers"),
    ("child", "child, children, boy, boys, girl, baby, infant"),
    ("woman", "woman, women, mother, wife, widow"),
    ("old man", "old man, elderly, aged man, white-haired"),
    ("king or soldiers", "king, throne, palace, soldier, soldiers, army, guard, guards"),
    ("animals", "sheep, lamb, goat, goats, donkey, camel, ox, oxen, horse, birds, dog"),
    ("scroll", "scroll, scrolls, book, books"),
    ("water", "well, pool, river, jordan, spring, water jar, pouring"),
    ("food", "bread, fish, meal, loaves, wine, grain"),
    ("church", "church, pew, pews, chapel, congregation"),
    ("present day", "present-day, modern, white cane, restaurant, corridor, hospital, car, phone"),
    ("egypt or other lands", "egypt, nile, babylon, syria, damascus, philistine, gaza"),
])


def _label(folder: str) -> str:
    m = re.match(r"ep(\d+)(a?)_(.+?)(_v\d+)?$", folder)
    if m:
        words = m.group(3).replace("_", " ")
        extra = ", short version" if m.group(2) else ""
        return f"Episode {int(m.group(1))}{extra}: {words[0].upper()}{words[1:]}"
    m = re.match(r"site_batch(\d+)$", folder)
    if m:
        return f"Site pictures, group {m.group(1)}"
    return {"maps": "Maps", "trailer": "Trailer"}.get(folder, folder)


def _video(stem: str) -> str:
    if stem.startswith("man_born_blind"):
        return "ep01"
    if stem.startswith("trailer"):
        return "trailer"
    m = re.match(r"(ep\d+a?)_", stem)
    return m.group(1) if m else stem


def _kind(rel: str) -> str:
    name = rel.split("/")[-1].lower()
    if "card" in name:
        return "card"
    if name.startswith("bg_") or re.search(r"(^|_)(title|close)(_bg)?\.", name) or name.endswith(("_bg.jpg", "_bg.png")):
        return "background"
    if rel.startswith("maps/"):
        return "map"
    if re.match(r"image\d+\.", name):
        return "raw download"                       # a download not yet renamed, or left behind after renaming
    if "spare" in rel.lower():
        return "spare"
    return "painting"


def _on_disk() -> dict[str, Path]:
    out = {}
    for p in sorted(IMAGES.rglob("*")):
        if p.suffix.lower() in EXTS and p.parent != IMAGES:      # loose files at the top are not catalogued
            out[p.relative_to(IMAGES).as_posix()] = p
    return out


def _tags(text: str) -> list[str]:
    low = " " + " ".join(re.findall(r"[a-z0-9\-]+", text.lower())) + " "
    return [tag for tag, words in TAGS.items() if any(f" {w.strip()} " in low for w in words.split(","))]


def build() -> list[dict]:
    disk = _on_disk()
    by_stem = {}                                   # folder/name without extension -> real path, for the site lists
    for rel in disk:
        by_stem.setdefault(rel.rsplit(".", 1)[0], rel)
    entries: "OrderedDict[str, dict]" = OrderedDict()

    def entry(rel: str) -> dict:
        if rel not in entries:
            entries[rel] = {"image": rel, "folder": rel.split("/")[0], "descriptions": [], "prompt": "",
                            "used_in": OrderedDict(), "site_page": ""}
        return entries[rel]

    for f in sorted(SHOTS.glob("*.json")):
        if f.name == "catalog.json":
            continue
        d = json.loads(f.read_text(encoding="utf-8"))
        if "shots" in d:
            video = _video(f.stem)
            for s in d["shots"]:
                rel = (s.get("image") or "").replace("\\", "/")
                if not rel:
                    continue
                e = entry(rel)
                e["used_in"][video] = e["used_in"].get(video, 0) + 1
                if s.get("description"):
                    e["descriptions"].append((video, s["description"]))
                if s.get("prompt") and not e["prompt"]:
                    e["prompt"] = s["prompt"]
        else:                                       # the site's own picture lists
            folder = d.get("folder", f.stem)
            for key in ("pictures", "remakes"):
                for s in d.get(key, []):
                    rel = by_stem.get(f"{folder}/{s['name']}", f"{folder}/{s['name']}.jpg")
                    e = entry(rel)
                    if s.get("alt"):
                        e["descriptions"].insert(0, ("site", s["alt"]))
                    e["prompt"] = e["prompt"] or s.get("prompt", "")
                    e["site_page"] = s.get("page", "") or e["site_page"]
    for rel in disk:                                # files that no list names yet
        entry(rel)

    site_src = (ROOT.parent / "src" / "images.py")
    on_site = set(re.findall(r'"source":\s*"([^"]+)"', site_src.read_text(encoding="utf-8"))) if site_src.exists() else set()

    out = []
    for rel, e in entries.items():
        home = _video(e["folder"]) if e["folder"].startswith("ep") else "site"
        descs = e.pop("descriptions")
        own = [t for v, t in descs if v == home]
        desc = own[0] if own else (max((t for _, t in descs), key=len) if descs else "")
        desc = re.sub(r",? from (episode \d+|the site|the trailer)\.?$", ".", desc).replace("..", ".")
        p = disk.get(rel)
        size = ""
        if p:
            try:
                with Image.open(p) as im:
                    size = f"{im.width}x{im.height}"
            except Exception:
                size = "unreadable"
        kind = _kind(rel)
        if not p and not e["used_in"]:               # listed once but never saved under that name
            continue
        out.append({
            "image": rel, "kind": kind, "made_for": _label(e["folder"]), "description": desc,
            "tags": (["map"] if kind == "map" else _tags(desc + " " + e["prompt"]) if kind == "painting" else []),
            "used_in": [f"{v} x{n}" if n > 1 else v for v, n in sorted(e["used_in"].items(), key=lambda kv: _sort(kv[0]))],
            "videos": len(e["used_in"]), "on_site": rel in on_site or bool(e["site_page"]), "site_page": e["site_page"],
            "on_disk": bool(p), "size": size, "prompt": e["prompt"],
        })
    out.sort(key=lambda x: (_sort(x["image"].split("/")[0]), x["image"]))
    (SHOTS / "catalog.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    _write_md(out)
    return out


def _sort(folder: str) -> tuple:
    m = re.match(r"ep(\d+)(a?)", folder)
    return (0, int(m.group(1)), m.group(2), folder) if m else (1, 0, "", folder)


def _write_md(cat: list[dict]) -> None:
    paintings = [c for c in cat if c["kind"] == "painting"]
    lines = ["# Picture catalog", "",
             "Made by `python picture_catalog.py build` from the shot lists. Do not edit by hand.", "",
             f"- Pictures in all: {len(cat)}",
             f"- Paintings: {len(paintings)}",
             f"- Paintings used in more than one video: {sum(1 for c in paintings if c['videos'] > 1)}",
             f"- Paintings no video has used yet: {sum(1 for c in paintings if c['videos'] == 0)}",
             f"- Pictures with no written description: {sum(1 for c in cat if not c['description'])}", ""]
    folder = None
    for c in cat:
        f = c["image"].split("/")[0]
        if f != folder:
            folder = f
            lines += ["", f"## {c['made_for']}", "", f"Folder: `{f}`", ""]
        name = c["image"].split("/", 1)[1]
        bits = [c["description"] or "No description written."]
        if c["kind"] != "painting":
            bits.append(f"Kind: {c['kind']}.")
        bits.append("Used in: " + (", ".join(c["used_in"]) if c["used_in"] else "no video yet") + ".")
        if c["on_site"]:
            bits.append("On the site" + (f", page {c['site_page']}." if c["site_page"] else "."))
        if c["tags"]:
            bits.append("Tags: " + ", ".join(c["tags"]) + ".")
        if not c["on_disk"]:
            bits.append("File not on disk.")
        lines.append(f"- **{name}**: " + " ".join(bits))
    (SHOTS / "catalog.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def find(words: list[str], unused: bool = False) -> list[dict]:
    path = SHOTS / "catalog.json"
    cat = json.loads(path.read_text(encoding="utf-8")) if path.exists() else build()
    hits = []
    for c in cat:
        hay = " ".join([c["image"], c["description"], c["prompt"], " ".join(c["tags"]), c["made_for"]]).lower()
        if all(w.lower() in hay for w in words) and not (unused and c["videos"]):
            hits.append(c)
    return hits


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["build"]:
        cat = build()
        print(f"{len(cat)} pictures; {sum(1 for c in cat if c['kind'] == 'painting')} paintings; "
              f"{sum(1 for c in cat if not c['description'])} with no description; wrote shots/catalog.json and shots/catalog.md")
    elif args[:1] == ["find"]:
        unused = "--unused" in args
        hits = find([a for a in args[1:] if a != "--unused"], unused)
        for c in hits:
            line = f"{c['image']} | {c['kind']} | used in {', '.join(c['used_in']) or 'no video'} | {c['description']}"
            print(line.encode("ascii", "replace").decode())
        print(f"{len(hits)} found")
    else:
        print(__doc__)

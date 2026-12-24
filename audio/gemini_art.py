"""Make the new pictures of a shot list with the Gemini API, straight into shots/images/ under their final names.

Run from audio/:
    python gemini_art.py shots/ep19_x_v2.json --dry-run      lists what would be made and the cost; spends nothing
    python gemini_art.py shots/ep19_x_v2.json                makes every picture that has a prompt and no file yet
    python gemini_art.py shots/ep19_x_v2.json 03_name 07_name   only those (by file name without the folder)
    option: --refs a/b.jpg c/d.jpg    style pictures, paths under shots/images (default: the list's "style_refs",
                                      else DEFAULT_REFS)

A shot is made when it has a "prompt" and its "image" file is missing. Site lists ("pictures" with "name") work too.
The prompt sent is the list's "style" text, then the shot's prompt, with the style pictures attached.
Pictures already on disk are never remade: delete or rename one to make it again.

The key is Brian's Gemini API key, kept in the Keyboard Commander project (C:/nbs/kc/voice/gemini_key.txt) on his
word, 24 December 2026. It is read from there, never copied here and never printed.
Price: about 5 cents a picture at 2K (gemini-nano-banana-3, $0.0504), so an episode's 18 or so costs about a dollar.
After a run the picture catalog is rebuilt (picture_catalog.py), so the new pictures are in it.
"""
from __future__ import annotations

import base64
import concurrent.futures
import io
import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
IMAGES = ROOT / "shots" / "images"
KEY_FILE = Path("C:/nbs/kc/voice/gemini_key.txt")
MODEL = "gemini-nano-banana-3"
PRICE = 0.0504                                   # dollars for one 2K picture
DEFAULT_REFS = ["ep18_blind_guides/02_visitors_from_jerusalem.jpg", "ep18_blind_guides/05_the_gift_set_aside.jpg"]
STYLE_NOTE = ("The attached pictures show the painting style of this series. Match their brushwork, light and "
              "colours. Do not copy what is in them unless the description asks for it.\n\n")


def wanted(path: Path, only: set[str]) -> tuple[dict, list[dict]]:
    d = json.loads(path.read_text(encoding="utf-8"))
    jobs = []
    if "shots" in d:
        for s in d["shots"]:
            if s.get("prompt") and s.get("image"):
                jobs.append({"image": s["image"].replace("\\", "/"), "prompt": s["prompt"]})
    else:
        for key in ("pictures", "remakes"):
            for s in d.get(key, []):
                if s.get("prompt"):
                    jobs.append({"image": f"{d.get('folder', path.stem)}/{s['name']}.jpg", "prompt": s["prompt"]})
    seen, out = set(), []
    for j in jobs:
        stem = j["image"].split("/")[-1].rsplit(".", 1)[0]
        if j["image"] in seen or (only and stem not in only) or (IMAGES / j["image"]).exists():
            continue
        seen.add(j["image"])
        out.append(j)
    return d, out


def _ref(rel: str) -> dict:
    im = Image.open(IMAGES / rel).convert("RGB")
    im.thumbnail((1280, 1280))                     # a style guide does not need the full-size file
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=88)
    return {"type": "image", "mime_type": "image/jpeg", "data": base64.b64encode(buf.getvalue()).decode()}


def make(job: dict, style: str, refs: list[dict], key: str) -> str:
    path = IMAGES / job["image"]
    path.parent.mkdir(parents=True, exist_ok=True)
    text = (STYLE_NOTE if refs else "") + (style.strip() + "\n\nScene: " if style else "") + job["prompt"]
    body = json.dumps({"model": MODEL, "input": [{"type": "text", "text": text}] + refs,
                       "response_format": {"type": "image", "mime_type": "image/jpeg", "aspect_ratio": "16:9",
                                           "image_size": "2K"}}).encode()
    for attempt in range(3):
        try:
            q = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/interactions", body,
                                       {"x-goog-api-key": key, "Content-Type": "application/json",
                                        "Api-Revision": "2026-05-20"})
            r = json.load(urllib.request.urlopen(q, timeout=180))
            found = []

            def walk(x):
                if isinstance(x, dict):
                    if x.get("type") == "image" and x.get("data"):
                        found.append(x["data"])
                    for v in x.values():
                        walk(v)
                elif isinstance(x, list):
                    for v in x:
                        walk(v)
            walk({k: v for k, v in r.items() if k != "input"})
            if not found:
                return "no picture: " + json.dumps(r)[:300]
            path.write_bytes(base64.b64decode(found[-1]))
            return "made " + json.dumps(r.get("usage", {}))[:200]
        except urllib.error.HTTPError as e:
            msg = e.read().decode("utf-8", "replace").replace(key, "[KEY]")[:300]
            if e.code not in (429, 500, 503) or attempt == 2:
                return f"error {e.code}: {msg}"
            time.sleep(8 * (attempt + 1))
        except Exception as e:                      # may have been charged, so no automatic retry
            return f"failed: {type(e).__name__}"
    return "failed"


def main(argv: list[str]) -> int:
    dry = "--dry-run" in argv
    argv = [a for a in argv if a != "--dry-run"]
    ref_names = None
    if "--refs" in argv:
        i = argv.index("--refs")
        ref_names = argv[i + 1:]
        argv = argv[:i]
    if not argv:
        print(__doc__)
        return 1
    d, jobs = wanted(Path(argv[0]), set(argv[1:]))
    ref_names = ref_names if ref_names is not None else d.get("style_refs", DEFAULT_REFS)
    bad = [j["image"] for j in jobs if not j["image"].lower().endswith((".jpg", ".jpeg"))]
    missing = [r for r in ref_names if not (IMAGES / r).exists()]
    print(f"{len(jobs)} to make; style pictures: {', '.join(ref_names) or 'none'}; "
          f"about ${len(jobs) * PRICE:.2f} at {PRICE * 100:.1f} cents each")
    for n, j in enumerate(jobs, 1):
        print(f"  image {n} of {len(jobs)}: {j['image']}".encode("ascii", "replace").decode())
    if bad or missing:
        print("stopped: names must end in .jpg:", bad, "; style pictures not found:", missing)
        return 1
    if dry or not jobs:
        return 0
    key = KEY_FILE.read_text(encoding="utf-8-sig").strip()
    refs = [_ref(r) for r in ref_names]
    style = d.get("style", "")
    done = 0
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        for j, result in zip(jobs, pool.map(lambda job: make(job, style, refs, key), jobs)):
            done += result.startswith("made")
            print(f"{j['image']} - {result}".encode("ascii", "replace").decode(), flush=True)
    print(f"{done} of {len(jobs)} made; about ${done * PRICE:.2f}. Run again to retry the rest.")
    import picture_catalog
    picture_catalog.build()
    return 0 if done == len(jobs) else 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

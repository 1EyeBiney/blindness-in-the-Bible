"""Build a REAPER project (.RPP) from rendered clips, so the first layout is done before Brian opens REAPER.

  python audio/build_reaper.py mix CLIPS_FOLDER OUT.RPP [--pauses pauses.csv] [--like EARLIER.RPP] [--render-file OUT.wav]
  python audio/build_reaper.py audition FOLDER OUT.RPP [--list files.txt] [--track-name music]

mix:      clips named 001_narrator_take_1.mp3, 002_reader_take_1.mp3 ... (in any sub-folders) go on a "vocal" track
          in number order, with a pause before each one. Empty "music" (-18 dB) and "sound" (-12 dB) tracks follow.
audition: every audio file in the folder goes end to end on one track, for listening and choosing. With --list,
          the files named in that text file (one full path a line, in that order) are used instead of the folder,
          and a marker with the file's name is put at the start of each one. A line beginning "# " in the list
          is a heading: it becomes a marker of its own at the start of the next file.

--pauses  a CSV with no heading row: clip number, seconds of pause before that clip. Example: 014,3.0
--like    an earlier workspace of Brian's. Its master effects (compressor and limiter) and the effects on its
          "vocal" track (the EQ) are copied into the new project, settings and all.
--render-file  where REAPER's render will be saved, so the mix lands where align_mix.py looks for it.
--extras  a CSV with no heading row, for sounds and the hymn: track name, track volume in dB, clip number, seconds
          from the start of that clip (a minus number is before it), file path. Each track named is added after
          "sound". Example: hymn,-18,42,-3.0,C:/music/holy_holy_holy1.mp3

The pauses without a CSV are the ones measured in Brian's workspaces for episodes 10 to 17: half a second when the
Narrator hands over to another voice, one second coming back, a second and a half when the same voice goes on.
The project is 60 beats a minute with a half-second grid, ripple editing per track, as in his own projects.
It never overwrites an existing project. Needs ffprobe (part of ffmpeg).
"""
import argparse
import csv
import re
import subprocess
import sys
from pathlib import Path

AUDIO = {".mp3": "MP3", ".wav": "WAVE", ".flac": "FLAC"}
START = 5.0            # silence before the first clip: Brian fades his music in over these seconds (ep17a)
TO_OTHER_VOICE = 0.5   # the narrator hands over to another voice
BACK = 1.0             # any other voice, then a different voice
SAME_VOICE = 1.5       # the same voice again: a new thought


def seconds(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def item(path, pos, length):
    return (f'    <ITEM\n      POSITION {pos:.6f}\n      LENGTH {length:.6f}\n      LOOP 0\n'
            f'      FADEIN 1 0 0 1 0 0 0\n      FADEOUT 1 0 0 1 0 0 0\n'
            f'      NAME "{path.name}"\n      VOLPAN 1 0 1 -1\n      SOFFS 0\n'
            f'      <SOURCE {AUDIO[path.suffix.lower()]}\n        FILE "{path}"\n      >\n    >\n')


def track(name, volume, items="", fx=""):
    return f'  <TRACK\n    NAME "{name}"\n    VOLPAN {volume:.6f} 0 -1 -1 1\n{fx}{items}  >\n'


def block(lines, start):
    """The lines of the <...> block that opens at lines[start], through its closing '>'."""
    depth, out = 0, []
    for ln in lines[start:]:
        s = ln.strip()
        out.append(ln)
        if s.startswith("<"):
            depth += 1
        elif s == ">":
            depth -= 1
            if depth == 0:
                return out
    sys.exit("stopped: the --like project has a block that never closes")


def effects_from(like):
    """(master effects text, vocal track effects text) copied from an earlier workspace."""
    lines = like.read_text(encoding="utf-8", errors="replace").splitlines()
    master = vocal = ""
    for i, ln in enumerate(lines):
        if ln.strip().startswith("<MASTERFXLIST") and not master:
            master = "  MASTER_FX 1\n" + "\n".join(block(lines, i)) + "\n"
        if ln.strip().startswith("<TRACK") and not vocal:
            tr = block(lines, i)
            if any(re.match(r'\s*NAME "?vocal"?\s*$', t) for t in tr[:4]):
                for j, t in enumerate(tr):
                    if t.strip().startswith("<FXCHAIN"):
                        vocal = "    FX 1\n" + "\n".join(block(tr, j)) + "\n"
                        break
    return master, vocal


def marker(n, pos, name):
    return f'  MARKER {n} {pos:.6f} "{name}" 0 0 1\n'


def project(tracks, master_fx="", render_file="", markers=""):
    return ('<REAPER_PROJECT 0.1 "7.0/win64" 0\n  RIPPLE 1 0\n  GRID 3199 8 0.5 8 1 0 0 0\n  TIMEMODE 0 5 -1 30 0 0 -1 0\n'
            '  SAMPLERATE 44100 0 0\n  TEMPO 60 60 4 0\n'
            f'  RENDER_FILE "{render_file}"\n  RENDER_FMT 0 2 44100\n  <RENDER_CFG\n    ZXZhdxgAAQ==\n  >\n'
            + master_fx + markers + "".join(tracks) + '>\n')


def main():
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=["mix", "audition"])
    p.add_argument("folder", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--narrator", default="narrator")
    p.add_argument("--pauses", type=Path)
    p.add_argument("--like", type=Path)
    p.add_argument("--render-file", default="")
    p.add_argument("--extras", type=Path)
    p.add_argument("--list", type=Path)
    p.add_argument("--track-name", default="audition")
    a = p.parse_args()
    if a.out.exists():
        sys.exit(f"stopped: {a.out} already exists. Choose a new name so no work is lost.")
    if a.mode == "audition" and a.list:
        pos, items, marks, count, heading = 0.0, "", "", 0, []
        for ln in a.list.read_text(encoding="utf-8-sig").splitlines():
            ln = ln.strip()
            if not ln:
                continue
            if ln.startswith("# "):
                heading.append(ln[2:])
                continue
            f = Path(ln)
            if not f.exists() or f.suffix.lower() not in AUDIO:
                sys.exit(f"stopped: not an audio file that exists: {ln}")
            n = seconds(f)
            for h in heading:
                count += 1
                marks += marker(count, pos, h)
            heading = []
            count += 1
            marks += marker(count, pos, f.stem)
            print(f"{pos:8.1f} seconds  {f.name}")
            items += item(f, pos, n)
            pos += n
        a.out.write_text(project([track(a.track_name, 1.0, items)], markers=marks), encoding="utf-8")
        print(f"wrote {a.out}: {count} markers, {pos / 60:.1f} minutes")
        return

    files = sorted(f.resolve() for f in a.folder.rglob("*") if f.suffix.lower() in AUDIO)
    if not files:
        sys.exit("stopped: no audio files found in that folder")

    if a.mode == "audition":
        pos, items = 0.0, ""
        for f in files:
            n = seconds(f)
            print(f"{pos:8.1f} seconds  {f.name}")
            items += item(f, pos, n)
            pos += n
        a.out.write_text(project([track(a.track_name, 1.0, items)]), encoding="utf-8")
        print(f"wrote {a.out}: {len(files)} files, {pos / 60:.1f} minutes")
        return

    clips = []
    for f in files:
        m = re.match(r"(\d{3})_([A-Za-z-]+)", f.name)
        if not m:
            sys.exit(f"stopped: {f.name} does not start with a number and a speaker, like 001_narrator.mp3")
        clips.append((int(m[1]), m[2].lower(), f))
    clips.sort(key=lambda c: c[0])
    numbers = [c[0] for c in clips]
    if numbers != list(range(1, len(clips) + 1)):
        sys.exit(f"stopped: clip numbers must run 1, 2, 3 with none missing or repeated. Found: {numbers}")
    special = {}
    if a.pauses:
        with a.pauses.open(encoding="utf-8-sig", newline="") as fh:
            special = {int(r[0]): float(r[1]) for r in csv.reader(fh) if r}
    master_fx, vocal_fx = effects_from(a.like) if a.like else ("", "")
    pos, items, last, starts = 0.0, "", None, {}
    for number, who, f in clips:
        if number in special:
            gap = special[number]
        elif last is None:
            gap = START
        elif who == last:
            gap = SAME_VOICE
        elif last == a.narrator.lower():
            gap = TO_OTHER_VOICE
        else:
            gap = BACK
        pos += gap
        n = seconds(f)
        print(f"{number:03d} {who}: pause {gap} seconds, starts at {pos:.1f}, {n:.1f} long")
        items += item(f, pos, n)
        starts[number] = pos
        pos += n
        last = who
    extra = {}                                  # track name -> [volume, items text]
    if a.extras:
        with a.extras.open(encoding="utf-8-sig", newline="") as fh:
            for r in csv.reader(fh):
                if not r:
                    continue
                name, db, clip, offset, path = r[0].strip(), float(r[1]), int(r[2]), float(r[3]), Path(r[4].strip())
                if not path.exists():
                    sys.exit(f"stopped: {path} does not exist")
                at = max(0.0, starts[clip] + offset)
                n = seconds(path)
                print(f"{name}: {path.name} at {at:.1f}, {n:.1f} long")
                extra.setdefault(name, [10 ** (db / 20), ""])[1] += item(path, at, n)
    sound_items = extra.pop("sound", [0, ""])[1]
    music_items = extra.pop("music", [0, ""])[1]
    a.out.write_text(project([track("vocal", 1.0, items, vocal_fx), track("music", 10 ** (-18 / 20), music_items),
                              track("sound", 10 ** (-12 / 20), sound_items)]
                             + [track(k, v[0], v[1]) for k, v in extra.items()],
                             master_fx, a.render_file), encoding="utf-8")
    print(f"wrote {a.out}: {len(clips)} clips, {pos / 60:.1f} minutes"
          + (f"; effects copied from {a.like.name}: master {'yes' if master_fx else 'none found'}, "
             f"vocal {'yes' if vocal_fx else 'none found'}" if a.like else ""))


if __name__ == "__main__":
    main()

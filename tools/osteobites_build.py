# Copy of the OsteoBites transcript database builder (kept beside the transcript folder on the owner's computer as
# "Osteobites Database/build_db.py"). It is here so the method is public; the transcript folder itself (YouTube
# captions in .vtt form plus index.json) is not committed. To rebuild the site's data:
#   put this script and corrections.tsv (= data/osteobites_corrections.tsv) in a folder next to
#   "Osteobites Transcripts", run it, and copy web/data.json to docs/data/osteobites.json.
"""
Build the searchable Osteobites transcript database.

Reads  ../Osteobites Transcripts  (index.json + _raw/*.vtt)
Writes osteobites.db            (SQLite with a full-text index, for ad-hoc queries)
       Osteobites Search.html   (stand-alone search page: double-click to open)

Safe to re-run any time. It rebuilds everything from the transcript folder,
so newly added transcripts (for example #42 and #84) get picked up automatically.
Only uses the Python standard library.
"""
import difflib
import html
import json
import re
import shutil
import sqlite3
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parent / "Osteobites Transcripts"
DB_PATH = HERE / "osteobites.db"
HTML_PATH = HERE / "Osteobites Search.html"
TEMPLATE = HERE / "search_template.html"
CORRECTIONS = HERE / "corrections.tsv"
EXCLUDE = HERE / "exclude.tsv"   # passages left out of every output (num, from_second, to_second, reason)

PASSAGE_SECONDS = 30   # target length of one searchable passage
PASSAGE_MAX_WORDS = 110

TIME_RE = re.compile(r"(?:(\d+):)?(\d{1,2}):(\d{2})[.,](\d{3})")
TAG_RE = re.compile(r"<[^>]*>")
CUE_RE = re.compile(r"^\s*(\S+)\s+-->\s+(\S+)")
RAW_NAME_RE = re.compile(r"^(\d{3}) - (.+?)\.[A-Za-z-]+\.vtt$")


def to_seconds(stamp):
    m = TIME_RE.match(stamp)
    if not m:
        return None
    h, mi, s, ms = m.groups()
    return int(h or 0) * 3600 + int(mi) * 60 + int(s) + int(ms) / 1000


def clean(line):
    line = html.unescape(TAG_RE.sub("", line)).replace(" ", " ")
    return re.sub(r"\s+", " ", line).strip()


def parse_vtt(path):
    """Return [(start_seconds, text_line)] with YouTube's rolling duplicates removed."""
    lines_out = []
    last = None
    start = None
    in_cue = False
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        m = CUE_RE.match(raw)
        if m:
            start = to_seconds(m.group(1))
            in_cue = True
            continue
        if raw == "":
            in_cue = False
            continue
        if not in_cue or start is None:
            continue
        text = clean(raw)
        if not text or text == last:
            continue
        # auto-captions repeat the previous line as the first line of the next cue,
        # so a line equal to the last one we kept is skipped
        lines_out.append((start, text))
        last = text
    return lines_out


def load_corrections():
    """Spelling fixes for auto-captions: whole-word pairs plus re: multi-word patterns."""
    words, phrases = {}, []
    if not CORRECTIONS.exists():
        return None
    for line in CORRECTIONS.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or "\t" not in line:
            continue
        wrong, right = line.split("\t", 1)
        if wrong.startswith("re:"):
            phrases.append((re.compile(wrong[3:], re.I), right.strip()))
        else:
            words[wrong.strip().lower()] = right.strip()
    word_re = re.compile(r"\b(" + "|".join(map(re.escape, sorted(words, key=len, reverse=True))) + r")\b", re.I) if words else None

    def keep_case(found, right):
        if right != right.lower():      # names, brands, acronyms keep their own case
            return right
        return right[0].upper() + right[1:] if found[0].isupper() else right

    def fix(text):
        if word_re:
            text = word_re.sub(lambda m: keep_case(m.group(0), words[m.group(0).lower()]), text)
        for rx, right in phrases:
            text = rx.sub(lambda m: keep_case(m.group(0), right), text)
        return text
    return fix


def mark_changes(original, fixed):
    """Text for the search page: each corrected stretch written as {{corrected|caption said}}."""
    a, b = original.split(" "), fixed.split(" ")
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal":
            out += b[j1:j2]
        else:
            out.append("{{" + " ".join(b[j1:j2]) + "|" + " ".join(a[i1:i2]) + "}}")
    return " ".join(out)


def load_exclusions():
    rules = []
    if EXCLUDE.exists():
        for line in EXCLUDE.read_text(encoding="utf-8").splitlines():
            if not line.strip() or line.startswith("#"):
                continue
            parts = line.split("\t")
            num = int(parts[0])
            lo = int(parts[1]) if len(parts) > 1 and parts[1].strip() else 0
            hi = int(parts[2]) if len(parts) > 2 and parts[2].strip() else 10**9
            rules.append((num, lo, hi))
    return lambda num, s: any(n == num and lo <= s < hi for n, lo, hi in rules)


def to_passages(lines):
    passages = []
    cur, cur_start, words = [], None, 0
    for t, txt in lines:
        if cur_start is None:
            cur_start = t
        cur.append(txt)
        words += len(txt.split())
        if t - cur_start >= PASSAGE_SECONDS or words >= PASSAGE_MAX_WORDS:
            passages.append((cur_start, " ".join(cur)))
            cur, cur_start, words = [], None, 0
    if cur:
        passages.append((cur_start, " ".join(cur)))
    return passages


def load_videos():
    index_path = SRC / "index.json"
    entries = json.loads(index_path.read_text(encoding="utf-8-sig")) if index_path.exists() else []
    by_num = {int(e["playlist_number"]): e for e in entries}
    raw_dir = SRC / "_raw"

    # every caption file on disk, keyed by playlist number (picks up late additions
    # even if index.json hasn't been updated yet)
    on_disk = {}
    for f in sorted(raw_dir.glob("*.vtt")):
        m = RAW_NAME_RE.match(f.name)
        if m:
            on_disk.setdefault(int(m.group(1)), (m.group(2), f))

    videos = []
    for num in sorted(set(by_num) | set(on_disk)):
        e = dict(by_num.get(num, {}))
        vtt = None
        if e.get("raw_caption_file"):
            p = SRC / e["raw_caption_file"]
            if p.exists():
                vtt = p
        if vtt is None and num in on_disk:
            vid, vtt = on_disk[num]
            e.setdefault("video_id", vid)
            e["url"] = f"https://www.youtube.com/watch?v={vid}"
            if not e.get("title") or str(e.get("caption_source", "")).startswith("FAILED"):
                txt = next(SRC.glob(f"{num:03d} - *.txt"), None)
                e["title"] = txt.read_text(encoding="utf-8", errors="replace").splitlines()[0] if txt else f"Video {num}"
                e["caption_source"] = "captions (added later)"
        if not e.get("title") and "Private video" in str(e.get("caption_source", "")):
            e["title"] = "Private video"
        e["playlist_number"] = num
        e["vtt"] = vtt
        videos.append(e)
    return videos


def build():
    videos = load_videos()
    # build in the temp folder, then copy over (SQLite dislikes synced/network folders)
    tmp = Path(tempfile.gettempdir()) / "osteobites_build.db"
    if tmp.exists():
        tmp.unlink()
    db = sqlite3.connect(tmp)
    db.executescript(
        """
        CREATE TABLE videos(
            num INTEGER PRIMARY KEY, video_id TEXT, title TEXT, url TEXT,
            upload_date TEXT, duration_seconds INTEGER, caption_source TEXT,
            transcript_file TEXT, passages INTEGER);
        CREATE TABLE passages(
            id INTEGER PRIMARY KEY, num INTEGER REFERENCES videos(num),
            start_seconds INTEGER, text TEXT, link TEXT, original_text TEXT);
        CREATE VIRTUAL TABLE passages_fts USING fts5(
            text, content='passages', content_rowid='id', tokenize='porter unicode61');
        """
    )
    fix = load_corrections() or (lambda t: t)
    n_fixed = 0
    excluded = load_exclusions()
    n_excluded = 0
    page_videos, page_passages = [], []
    missing = []
    for v in videos:
        num = v["playlist_number"]
        vid = v.get("video_id") or ""
        passages = to_passages(parse_vtt(v["vtt"])) if v["vtt"] else []
        if not passages:
            missing.append(f"#{num} {v.get('title') or ''} ({v.get('caption_source', 'no captions')[:60]})")
        date = v.get("upload_date") or ""
        db.execute(
            "INSERT INTO videos VALUES (?,?,?,?,?,?,?,?,?)",
            (num, vid, v.get("title"), v.get("url"), date, v.get("duration_seconds"),
             v.get("caption_source"), v.get("transcript_file"), len(passages)),
        )
        vi = len(page_videos)
        page_videos.append([num, vid, v.get("title") or f"Video {num}", date,
                            int(v.get("duration_seconds") or 0), bool(passages)])
        for start, original in passages:
            s = int(start)
            if excluded(num, s):
                n_excluded += 1
                continue
            text = fix(original)
            n_fixed += text != original
            link = f"https://www.youtube.com/watch?v={vid}&t={s}s"
            db.execute("INSERT INTO passages(num,start_seconds,text,link,original_text) VALUES (?,?,?,?,?)",
                       (num, s, text, link, original))
            page_passages.append([vi, s, mark_changes(original, text) if text != original else text])
    db.execute("INSERT INTO passages_fts(passages_fts) VALUES ('rebuild')")
    db.commit()
    db.close()
    shutil.copyfile(tmp, DB_PATH)
    tmp.unlink()

    # one passage per line, so a rebuild changes only the lines that changed
    dump = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":"))
    data = ('{"note":' + dump("Transcripts of OsteoBites, a webinar series by MIB Agents Osteosarcoma Alliance. "
                               "The talks belong to MIB Agents and the speakers. Machine-made captions with automated "
                               "spelling fixes written as {{fixed|caption said}}. Not covered by any open licence.")
            + ',\n"videos":[\n' + ",\n".join(map(dump, page_videos)) + '\n],\n"passages":[\n'
            + ",\n".join(map(dump, page_passages)) + "\n]}\n")
    data = data.replace("</", "<\\/")
    if TEMPLATE.exists():   # the stand-alone search page (not needed to build the data)
        page = TEMPLATE.read_text(encoding="utf-8").replace("/*__DATA__*/null", data)
        HTML_PATH.write_text(page, encoding="utf-8")
    # web version for hosting online: page + separate data file
    web = HERE / "web"
    web.mkdir(exist_ok=True)
    if TEMPLATE.exists():
        (web / "index.html").write_text(TEMPLATE.read_text(encoding="utf-8"), encoding="utf-8")
    (web / "data.json").write_text(data.replace("<\\/", "</"), encoding="utf-8")

    have = sum(1 for v in page_videos if v[5])
    print(f"Indexed {have} of {len(page_videos)} videos, {len(page_passages):,} passages "
          f"({n_fixed:,} with spelling corrections, {n_excluded} left out by exclude.tsv).")
    print(f"  {DB_PATH}")
    print(f"  {HTML_PATH}")
    if missing:
        print("No transcript yet for:")
        for m in missing:
            print("  ", m)


if __name__ == "__main__":
    build()

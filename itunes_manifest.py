"""Track manifest + preview download for the iTunes audio-embedding run (input CSV of embed_tracks_for_eleonora.py)."""
import json
import sqlite3
import time
import urllib.request
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
AUDIO = HERE / "itunes_previews"


def itunes_records():
    """trackId -> iTunes record, from every cached iTunes response."""
    db = sqlite3.connect(HERE / "enrichment" / "cache.sqlite")
    out = {}
    for (body,) in db.execute("select body from r where k like '%itunes.apple.com%' and status=200"):
        for t in json.loads(body).get("results", []):
            if "trackId" in t:
                out.setdefault(t["trackId"], t)
    return out


def download(url, dest):
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "capstone-research/1.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                data = r.read()
            tmp = dest.with_suffix(".part")
            tmp.write_bytes(data)
            tmp.replace(dest)
            return True
        except Exception as e:
            print(f"  retry {attempt + 1} {dest.name}: {e!r}")
            time.sleep(2 ** attempt)
    return False


def main():
    C = pd.read_csv(HERE / "capstone_corpus_stage2_tracks.csv")
    M = pd.read_csv(HERE / "deezer_tracks_manifest.csv")
    assert len(C) == len(M)
    itr = itunes_records()
    AUDIO.mkdir(exist_ok=True)

    rows, failed = [], 0
    for idx, r in C.iterrows():
        m = M.iloc[idx]
        iid = int(r.itunes_id) if pd.notna(r.itunes_id) else None
        url = (itr.get(iid) or {}).get("previewUrl") if iid else None
        path = ""
        if url:
            dest = AUDIO / f"{m.track_id}.m4a"
            if dest.exists() or download(url, dest):
                path = f"itunes_previews/{dest.name}"
            else:
                failed += 1
        rows.append(dict(track_id=m.track_id, isrc=m.isrc, case=r.case, artist_id=m.artist_id,
                         artist=r.artist, title=r.track, itunes_id=iid or "", preview_url=url or "",
                         path=path, source="itunes"))
        if (idx + 1) % 100 == 0:
            print(f"{idx + 1}/{len(C)}")

    out = pd.DataFrame(rows)
    out.to_csv(HERE / "itunes_tracks_manifest.csv", index=False, encoding="utf-8")
    print(f"previews: {(out.path != '').sum()}/{len(out)}  download failures: {failed}")
    print(out.assign(has=out.path != "").groupby("case").has.sum())


if __name__ == "__main__":
    main()
